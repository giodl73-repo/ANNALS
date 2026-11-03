//! Text-input boundary for the existing fixture review task. No filesystem IO.
//! Custody documents are supplied records, not authenticated acceptance decisions.
use super::*;

pub enum ReviewTask<'a> {
    Validate,
    Emit(GraphFormat),
    Preview(GraphFormat),
    Summary,
    Inspect,
    SourceStatus,
    Readiness,
    Review,
    Diagnostics,
    Chronicle,
    Word(&'a str),
    Lineage(&'a str),
    Neighborhood(&'a str),
    Path(&'a str, &'a str),
    Explain(&'a str),
}

pub struct ReviewSession {
    fixture: Fixture,
    custody: SourceCustodyIndex,
}
impl ReviewSession {
    pub fn from_yaml(label: &str, text: &str, custody: &[(&str, &str)]) -> Result<Self, String> {
        let fixture =
            serde_yaml::from_str(text).map_err(|err| format!("failed to parse {label}: {err}"))?;
        let mut index = SourceCustodyIndex::default();
        for (name, text) in custody {
            match serde_yaml::from_str::<SourceCustodyRecord>(text) {
                Ok(record) => {
                    if index.records.contains_key(&record.decision_id) {
                        return Err(format!(
                            "ambiguous duplicate custody decision '{}'",
                            record.decision_id
                        ));
                    }
                    index.records.insert(record.decision_id.clone(), record);
                }
                Err(err) => index
                    .load_errors
                    .push(format!("failed to parse {name}: {err}")),
            }
        }
        Ok(Self {
            fixture,
            custody: index,
        })
    }
    /// Additional browser admission, without changing the native fixture or rules.
    pub fn admit_browser(&self) -> Result<(), String> {
        let f = &self.fixture;
        let nodes = f.nodes.all_node_ids();
        if nodes.len() > 512
            || f.relationship_edges.len() > 1024
            || f.source_records.len() + f.deferred_records.len() + f.source_links.len() > 1024
        {
            return Err(
                "Limits: 512 nodes, 1024 edges and 1024 combined source records/links".into(),
            );
        }
        let mut ids = vec![f.fixture_id.as_str()];
        ids.extend(nodes.iter().map(|(id, _)| *id));
        if let Some(scope) = &f.scope {
            ids.push(scope.scope_id.as_str());
        }
        for link in &f.source_links {
            ids.extend([link.id.as_str(), link.source_ref.as_str()]);
        }
        for row in &f.source_records {
            ids.push(row.source_ref.as_str());
        }
        for row in &f.deferred_records {
            ids.push(row.source_ref.as_str());
        }
        for word in &f.nodes.wordforms {
            ids.push(word.language_id.as_str());
        }
        for edge in &f.relationship_edges {
            ids.extend([
                edge.id.as_str(),
                edge.source_id.as_str(),
                edge.target_id.as_str(),
            ]);
            ids.extend(edge.supporting_sources.iter().map(String::as_str));
        }
        for row in &f.nodes.roots {
            ids.extend(row.source_links.iter().map(String::as_str));
        }
        for row in &f.nodes.wordforms {
            ids.extend(row.source_links.iter().map(String::as_str));
        }
        for row in &f.nodes.meaning_senses {
            ids.extend(row.source_links.iter().map(String::as_str));
        }
        for row in &f.nodes.script_forms {
            ids.extend(row.source_links.iter().map(String::as_str));
        }
        if ids.iter().any(|id| id.len() > 256) {
            return Err("Identifiers exceed 256 UTF-8 bytes".into());
        }
        // The derived value is used only to count typed admission resources;
        // validation/rendering continue using the original parsed fixture.
        let value = serde_yaml::to_value(f).map_err(|e| e.to_string())?;
        let mut stack = vec![(&value, 0usize)];
        let mut visits = 0;
        let mut items = 0;
        while let Some((value, depth)) = stack.pop() {
            visits += 1;
            if visits > 32768 || depth > 24 {
                return Err("Typed YAML exceeds 32768 values or depth 24".into());
            }
            match value {
                serde_yaml::Value::String(text) if text.len() > 16384 => {
                    return Err("String exceeds 16 KiB".into())
                }
                serde_yaml::Value::Sequence(values) => {
                    items += values.len();
                    if items > 8192 {
                        return Err("Typed YAML exceeds 8192 sequence items".into());
                    }
                    stack.extend(values.iter().map(|v| (v, depth + 1)));
                }
                serde_yaml::Value::Mapping(values) => {
                    for (k, v) in values {
                        stack.extend([(k, depth + 1), (v, depth + 1)]);
                    }
                }
                serde_yaml::Value::Tagged(value) => stack.push((&value.value, depth + 1)),
                _ => {}
            }
        }
        Ok(())
    }
    pub fn has_errors(&self) -> bool {
        validate_fixture_record(&self.fixture, &self.custody).has_errors()
    }
    pub fn run(&self, task: ReviewTask<'_>) -> Result<String, String> {
        let f = &self.fixture;
        let index = &self.custody;
        let report = validate_fixture_record(f, index);
        let posture = if report.has_errors() {
            "preview_only_not_promoted"
        } else {
            "validated"
        };
        let graph = || build_graph_slice(f, posture, report.diagnostics.len());
        let node_error = |id: &str, kind: &str| {
            format!("{kind} '{id}' was not found in fixture '{}'", f.fixture_id)
        };
        Ok(match task {
            ReviewTask::Validate => report.to_string(),
            ReviewTask::Emit(format) => {
                if report.has_errors() {
                    return Err(format!(
                        "graph emission blocked because fixture '{}' is invalid",
                        f.fixture_id
                    ));
                }
                render_graph(&build_graph_slice(f, "validated", 0), format)?
            }
            ReviewTask::Preview(format) => render_graph(
                &build_graph_slice(f, "preview_only_not_promoted", report.diagnostics.len()),
                format,
            )?,
            ReviewTask::Summary => render_summary(&graph()),
            ReviewTask::Inspect => render_inspection(&graph()),
            ReviewTask::SourceStatus => render_source_status(f, index, report.diagnostics.len()),
            ReviewTask::Readiness => render_fixture_readiness(f, &report),
            ReviewTask::Review => render_fixture_review(f, index, &report, &graph()),
            ReviewTask::Diagnostics => render_diagnostic_explanation(f, &report),
            ReviewTask::Chronicle => render_chronicle_preview(f, &graph()),
            ReviewTask::Word(id) | ReviewTask::Lineage(id) => {
                let word = f
                    .nodes
                    .wordforms
                    .iter()
                    .find(|w| w.id == id)
                    .ok_or_else(|| node_error(id, "wordform"))?;
                if matches!(task, ReviewTask::Word(_)) {
                    render_word_trace(f, word, posture, report.diagnostics.len())
                } else {
                    render_lineage_trace(f, word, posture, report.diagnostics.len())
                }
            }
            ReviewTask::Neighborhood(id) => {
                if graph_label_for_id(f, id).is_none() {
                    return Err(node_error(id, "node or source link"));
                }
                render_neighborhood_trace(f, id, posture, report.diagnostics.len())
            }
            ReviewTask::Path(start, end) => {
                if graph_label_for_id(f, start).is_none() {
                    return Err(node_error(start, "start node"));
                }
                if graph_label_for_id(f, end).is_none() {
                    return Err(node_error(end, "end node"));
                }
                render_graph_path(f, start, end, posture, report.diagnostics.len())
            }
            ReviewTask::Explain(id) => {
                if !f.relationship_edges.iter().any(|e| e.id == id)
                    && graph_label_for_id(f, id).is_none()
                {
                    return Err(node_error(id, "claim"));
                }
                render_claim_explanation(f, index, id, posture, report.diagnostics.len())
            }
        })
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn missing_malformed_and_duplicate_custody_fail_closed() {
        let root = Path::new(env!("CARGO_MANIFEST_DIR")).join("../..");
        let text =
            fs::read_to_string(root.join("fixtures/planned/golden-scribere-slice/fixture.yaml"))
                .unwrap();
        let missing = ReviewSession::from_yaml("supplied", &text, &[]).unwrap();
        assert!(missing.has_errors());
        assert!(missing.run(ReviewTask::Emit(GraphFormat::Json)).is_err());
        let malformed =
            ReviewSession::from_yaml("supplied", &text, &[("broken.yaml", "[")]).unwrap();
        assert!(malformed.has_errors());
        assert!(malformed
            .run(ReviewTask::Validate)
            .unwrap()
            .contains("LEXIS-DIAG-SRC-007"));
        let record = "decision_id: duplicate\nstatus: accepted_for_slice\n";
        assert!(ReviewSession::from_yaml(
            "supplied",
            &text,
            &[("first", record), ("second", record)]
        )
        .err()
        .unwrap()
        .contains("ambiguous duplicate"));
    }
    #[test]
    fn browser_counts_and_identifiers_are_additional_admission() {
        let text = r#"{"fixture_id":"x","status":"draft","source_text_included":false,"source_text_redistribution_posture":"pointer_only"}"#;
        let mut d: serde_json::Value = serde_json::from_str(text).unwrap();
        d["nodes"] = serde_json::json!({"languages":vec![serde_json::json!({"id":"n","label":"x","kind":"test","source_posture":"supplied"});512]});
        let session = ReviewSession::from_yaml("supplied", &d.to_string(), &[]).unwrap();
        assert!(session.admit_browser().is_ok());
        d["nodes"]["languages"].as_array_mut().unwrap().push(
            serde_json::json!({"id":"extra","label":"x","kind":"test","source_posture":"supplied"}),
        );
        assert!(ReviewSession::from_yaml("supplied", &d.to_string(), &[])
            .unwrap()
            .admit_browser()
            .is_err());
        d["nodes"] = serde_json::json!({});
        d["fixture_id"] = serde_json::json!("界".repeat(86));
        assert!(ReviewSession::from_yaml("supplied", &d.to_string(), &[])
            .unwrap()
            .admit_browser()
            .is_err());
    }
    #[test]
    fn all_frozen_cli_review_outputs_match_text_boundary() {
        let root = Path::new(env!("CARGO_MANIFEST_DIR")).join("../..");
        let frozen: serde_json::Value = serde_json::from_str(
            &fs::read_to_string(root.join("browser/lineage-workbench/original-cli-controls.json"))
                .unwrap(),
        )
        .unwrap();
        let mut documents = Vec::new();
        for entry in fs::read_dir(root.join("source-custody/planned")).unwrap() {
            let path = entry.unwrap().path();
            if path.extension().is_some_and(|x| x == "yaml") {
                documents.push((
                    path.to_string_lossy().into_owned(),
                    fs::read_to_string(path).unwrap(),
                ));
            }
        }
        documents.sort();
        let refs: Vec<_> = documents
            .iter()
            .map(|(name, text)| (name.as_str(), text.as_str()))
            .collect();
        let rows = frozen["controls"].as_array().unwrap();
        assert_eq!(rows.len(), 152);
        for row in rows {
            let argv: Vec<_> = row["argv"]
                .as_array()
                .unwrap()
                .iter()
                .map(|v| v.as_str().unwrap())
                .collect();
            let path = if argv[0] == "validate" {
                argv[1]
            } else {
                argv[2]
            };
            let session = ReviewSession::from_yaml(
                path,
                &fs::read_to_string(root.join(path)).unwrap(),
                &refs,
            )
            .unwrap();
            let task = match (argv[0], argv.get(1).copied()) {
                ("validate", _) => ReviewTask::Validate,
                ("graph", Some("emit")) => ReviewTask::Emit(if argv[4] == "json" {
                    GraphFormat::Json
                } else {
                    GraphFormat::Dot
                }),
                ("graph", Some("preview")) => ReviewTask::Preview(if argv[4] == "json" {
                    GraphFormat::Json
                } else {
                    GraphFormat::Dot
                }),
                ("graph", Some("summary")) => ReviewTask::Summary,
                ("graph", Some("inspect")) => ReviewTask::Inspect,
                ("graph", Some("path")) => ReviewTask::Path(argv[3], argv[4]),
                ("graph", Some("explain")) => ReviewTask::Explain(argv[3]),
                ("source", _) => ReviewTask::SourceStatus,
                ("fixture", Some("readiness")) => ReviewTask::Readiness,
                ("fixture", _) => ReviewTask::Review,
                ("diagnostics", _) => ReviewTask::Diagnostics,
                ("chronicle", _) => ReviewTask::Chronicle,
                ("trace", Some("word")) => ReviewTask::Word(argv[3]),
                ("trace", Some("lineage")) => ReviewTask::Lineage(argv[3]),
                ("trace", _) => ReviewTask::Neighborhood(argv[3]),
                _ => panic!("unknown frozen command"),
            };
            match session.run(task) {
                Ok(text) => {
                    assert_eq!(text, row["stdout"].as_str().unwrap(), "{argv:?}");
                    assert_eq!(row["stderr"], "");
                    assert_eq!(
                        row["exit"],
                        if argv[0] == "validate" && session.has_errors() {
                            1
                        } else {
                            0
                        }
                    );
                }
                Err(error) => {
                    assert_eq!(row["stdout"], "");
                    assert_eq!(row["stderr"], format!("error: {error}\n"), "{argv:?}");
                    assert_eq!(row["exit"], 1);
                }
            }
        }
    }
}
