use duchy::*;
use serde::Deserialize;
use serde_json::{json, Value};
use sha2::{Digest, Sha256};
use wasm_bindgen::prelude::*;

pub const MAX_REQUEST_BYTES: usize = 4096;
pub const MAX_PACKET_BYTES: usize = 1024 * 1024;
const SOURCES_SHA: &str = "b1417517a8b1679e8512306e28ec62d946deff97689d71209124f7d7c826c2b1";
const FACTS_SHA: &str = "a994d0b3f4c0a1993b90f23e6a8d310b06ce8e3fd7fcd3e41a2b765a5104e6eb";

#[derive(Deserialize)]
#[serde(deny_unknown_fields)]
struct Request {
    dataset: Dataset,
    query: Query,
}
#[derive(Clone, Copy, Deserialize)]
#[serde(rename_all = "snake_case")]
enum Dataset {
    Seed,
    Reviewed,
}
#[derive(Deserialize)]
#[serde(tag = "operation", rename_all = "snake_case", deny_unknown_fields)]
enum Query {
    Inventory {},
    Snapshot {
        year: i32,
    },
    Title {
        title_id: String,
        year: i32,
    },
    Area {
        area_id: String,
        year: i32,
    },
    AreaTransfers {
        area_id: String,
        rank: Rank,
        start: i32,
        end: i32,
    },
    TitleTransfers {
        title_id: String,
        rank: Rank,
        start: i32,
        end: i32,
    },
}
#[derive(Deserialize)]
enum Rank {
    County,
    Duchy,
    Province,
    FreeCity,
    Kingdom,
    Crown,
    TheocraticState,
    Empire,
}
impl Rank {
    fn native(&self) -> TitleRank {
        match self {
            Self::County => TitleRank::County,
            Self::Duchy => TitleRank::Duchy,
            Self::Province => TitleRank::Province,
            Self::FreeCity => TitleRank::FreeCity,
            Self::Kingdom => TitleRank::Kingdom,
            Self::Crown => TitleRank::Crown,
            Self::TheocraticState => TitleRank::TheocraticState,
            Self::Empire => TitleRank::Empire,
        }
    }
}
fn en<T: std::fmt::Debug>(v: T) -> String {
    format!("{v:?}")
}
fn span(v: &YearSpan) -> Value {
    json!({"start":v.start,"end":v.end})
}
fn title(v: &Title) -> Value {
    json!({"id":v.id,"name":v.name,"rank":en(v.rank),"exists":span(&v.exists),"de_jure_parent":v.de_jure_parent})
}
fn event(v: &ContinuityEvent) -> Value {
    json!({"year":v.year,"title_id":v.title_id,"kind":en(&v.kind),"note":v.note})
}
fn parentage(v: &ParentageSpan) -> Value {
    json!({"child_title_id":v.child_title_id,"parent_title_id":v.parent_title_id,"span":span(&v.span),"rank_policy":en(v.rank_policy)})
}
fn relation(v: &RelationSpan) -> Value {
    json!({"subject_title_id":v.subject_title_id,"related_title_id":v.related_title_id,"relation_kind":en(v.relation_kind),"span":span(&v.span)})
}
fn path(v: &TitlePathAnswer) -> Value {
    json!({"subject_id":v.subject_id,"year":v.year,"titles":v.titles.iter().map(|t|json!({"title_id":t.title_id,"name":t.name,"rank":en(t.rank)})).collect::<Vec<_>>(),"events":v.events.iter().map(event).collect::<Vec<_>>()})
}
fn transfer(v: &TransferAnswer) -> Value {
    json!({"subject_id":v.subject_id,"rank":en(v.rank),"start":v.start,"end":v.end,"transfers":v.transfers.iter().map(|t|json!({"year":t.year,"from_title_id":t.from_title_id,"from_name":t.from_name,"to_title_id":t.to_title_id,"to_name":t.to_name,"event_kind":t.event_kind.as_ref().map(en),"note":t.note})).collect::<Vec<_>>()})
}
fn envelope<T>(v: &QueryEnvelope<T>, project: fn(&T) -> Value) -> Value {
    json!({"status":en(v.status),"source_class":en(v.source_class),"trace":v.trace.iter().map(|t|json!({"code":t.code,"detail":t.detail})).collect::<Vec<_>>(),"answer":v.answer.as_ref().map(project)})
}
fn fact(v: &FactRecord) -> Value {
    json!({"fact_id":v.fact_id,"subject_id":v.subject_id,"claim_kind":en(v.claim_kind),"span":v.span.as_ref().map(span),"value":v.value,"source_ids":v.source_ids,"confidence":en(v.confidence),"conflict_group":v.conflict_group,"supersedes_fact_id":v.supersedes_fact_id})
}
fn source(v: &SourceRecord) -> Value {
    json!({"source_id":v.source_id,"source_kind":en(v.source_kind),"source_url":v.source_url,"license":v.license,"retrieved_on":v.retrieved_on,"allowed_use":en(v.allowed_use),"attribution":v.attribution,"notes":v.notes})
}
fn review(v: &SourceReview) -> Value {
    json!({"source_id":v.source_id,"decision":en(v.decision),"reviewer":v.reviewer,"note":v.note})
}
fn report(native: Value, debug: String, evidence: Value) -> String {
    json!({"kind":"report","native":native,"native_debug":debug,"evidence":evidence}).to_string()
}
pub fn refusal(code: &str, message: &str) -> String {
    json!({"kind":"refusal","code":code,"message":message}).to_string()
}
fn diagnostic(stage: &str, errors: Vec<String>) -> String {
    // HashMap-backed native diagnostics can be unordered. Preserve every error;
    // no sorting is applied to paths, events, relations, transfers or traces.
    json!({"kind":"diagnostic","stage":stage,"native_errors":errors}).to_string()
}
fn digest(text: &str) -> String {
    format!("{:x}", Sha256::digest(text.as_bytes()))
}
fn evidence(
    catalog: &SourceCatalog,
    facts: &[FactRecord],
    subject: &str,
    query: &QueryEnvelope<TitlePathAnswer>,
) -> Value {
    let mut ids = vec![subject];
    if let Some(answer) = &query.answer {
        for step in &answer.titles {
            ids.push(&step.title_id);
        }
    }
    let selected = facts
        .iter()
        .filter(|f| ids.contains(&f.subject_id.as_str()))
        .collect::<Vec<_>>();
    let mut source_ids = selected
        .iter()
        .flat_map(|f| f.source_ids.iter())
        .collect::<Vec<_>>();
    source_ids.sort();
    source_ids.dedup();
    json!({"facts":selected.into_iter().map(fact).collect::<Vec<_>>(),"sources":source_ids.iter().filter_map(|id|catalog.record(id)).map(source).collect::<Vec<_>>(),"latest_reviews":source_ids.iter().filter_map(|id|catalog.latest_review(id)).map(review).collect::<Vec<_>>(),"boundary":"Pinned existing fixture assertions, not a fresh source review. Includes facts for queried subject and returned path nodes, not a complete historical dossier."})
}

/// Source data stays outside the MIT runtime. Only the exact pinned packet is
/// admitted; this function does not authorize imports or grant review decisions.
#[wasm_bindgen]
pub fn evaluate(input: &str, sources: &str, facts_text: &str) -> String {
    if input.len() > MAX_REQUEST_BYTES {
        return refusal("RequestSize", "Request exceeds 4096 UTF-8 bytes");
    }
    if sources.len() > MAX_PACKET_BYTES || facts_text.len() > MAX_PACKET_BYTES {
        return refusal("PacketSize", "Each packet file must be at most 1 MiB");
    }
    let request: Request = match serde_json::from_str(input) {
        Ok(r) => r,
        Err(e) => return refusal("Request", &e.to_string()),
    };
    let id = match &request.query {
        Query::Title { title_id, .. } | Query::TitleTransfers { title_id, .. } => Some(title_id),
        Query::Area { area_id, .. } | Query::AreaTransfers { area_id, .. } => Some(area_id),
        _ => None,
    };
    if id.is_some_and(|id| id.len() > 256) {
        return refusal("Identifier", "Identifier exceeds 256 UTF-8 bytes");
    }
    let mut catalog = None;
    let mut facts = Vec::new();
    let mut inventory = Vec::new();
    let (timeline, class) = match request.dataset {
        Dataset::Seed => {
            if !sources.is_empty() || !facts_text.is_empty() {
                return refusal(
                    "UnexpectedPacket",
                    "Seed requests do not accept a historical packet",
                );
            }
            (seed_timeline(), SourceClass::Seed)
        }
        Dataset::Reviewed => {
            if digest(sources) != SOURCES_SHA || digest(facts_text) != FACTS_SHA {
                return refusal("PinnedPacket","Historical inspection requires the exact pinned source and fact bytes; new imports require native custody review");
            }
            let c = match SourceCatalog::from_metadata_text(sources) {
                Ok(c) => c,
                Err(e) => return diagnostic("source parser", e),
            };
            facts = match fact_records_from_text(facts_text) {
                Ok(f) => f,
                Err(e) => return diagnostic("fact parser", e),
            };
            inventory = match source_backed_titles_from_facts(&c, &facts) {
                Ok(t) => t,
                Err(e) => return diagnostic("title materializer", e),
            };
            let t = match source_backed_timeline_from_facts(&c, &facts) {
                Ok(t) => t,
                Err(e) => return diagnostic("timeline materializer", e),
            };
            catalog = Some(c);
            (t, SourceClass::SourceBacked)
        }
    };
    if let Err(errors) = timeline.validate() {
        return diagnostic("timeline validation", errors);
    }
    match request.query {
        Query::Inventory {} => {
            if matches!(request.dataset, Dataset::Seed) {
                return refusal("Inventory", "Seed inventory is year-scoped; use snapshot");
            }
            report(
                json!(inventory.iter().map(title).collect::<Vec<_>>()),
                format!("{inventory:#?}"),
                Value::Null,
            )
        }
        Query::Snapshot { year } => {
            let value = timeline.titles_in_year(year);
            report(
                json!(value.iter().map(|t| title(t)).collect::<Vec<_>>()),
                format!("{value:#?}"),
                Value::Null,
            )
        }
        Query::Title { title_id, year } => {
            let q = timeline.title_path_query_for_title_in_year(&title_id, year, class);
            let holder = timeline.holder_in_year(&title_id, year);
            let p = timeline.parentage_for_title_in_year(&title_id, year);
            let pt = timeline.parent_title_in_year(&title_id, year);
            let rel = timeline.relations_for_title_in_year(&title_id, year);
            let events = timeline.events_for_title(&title_id);
            let debug = format!("{:#?}", (&q, holder, p, pt, &rel, &events));
            let extra = catalog
                .as_ref()
                .map(|c| evidence(c, &facts, &title_id, &q))
                .unwrap_or(Value::Null);
            report(
                json!({"query":envelope(&q,path),"holder":holder,"parentage":p.map(parentage),"parent_title":pt.map(title),"relations":rel.into_iter().map(relation).collect::<Vec<_>>(),"events":events.into_iter().map(event).collect::<Vec<_>>()}),
                debug,
                extra,
            )
        }
        Query::Area { area_id, year } => {
            let q = timeline.title_path_query_for_area_in_year(&area_id, year);
            report(envelope(&q, path), format!("{q:#?}"), Value::Null)
        }
        Query::AreaTransfers {
            area_id,
            rank,
            start,
            end,
        } => {
            let q = timeline.transfers_query_for_area_between(&area_id, rank.native(), start, end);
            report(envelope(&q, transfer), format!("{q:#?}"), Value::Null)
        }
        Query::TitleTransfers {
            title_id,
            rank,
            start,
            end,
        } => {
            let q = timeline.transfers_for_title_between(&title_id, rank.native(), start, end);
            report(
                q.as_ref().map(transfer).unwrap_or(Value::Null),
                format!("{q:#?}"),
                Value::Null,
            )
        }
    }
}
