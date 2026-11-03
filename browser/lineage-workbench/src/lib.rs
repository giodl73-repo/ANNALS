pub const MAX_REQUEST_BYTES: usize = 1_048_576;
pub fn refusal(message: &str) -> String {
    issue("refused", "admission", message)
}
mod custody;
use lexis_cli::{
    portable::{ReviewSession, ReviewTask},
    GraphFormat,
};
use serde::Deserialize;
use serde_json::{json, Value};
use wasm_bindgen::prelude::*;
const SCOPE:&str="Existing LEXIS fixture-local review over supplied YAML and pinned repository custody. Stored acceptance is not historical truth or caller authority. Candidate/blocked evidence and chronicles remain previews; reachability is not ancestry. No source redistribution, RLINE contract, public publication or consumer adoption follows. Unknown YAML fields retain native ignored semantics; original source remains independent.";
#[derive(Deserialize)]
#[serde(deny_unknown_fields)]
struct Request {
    document: String,
    fixture_label: String,
    operation: String,
    #[serde(default)]
    first: String,
    #[serde(default)]
    second: String,
    #[serde(default)]
    format: String,
}
fn issue(kind: &str, phase: &str, message: impl ToString) -> String {
    json!({"kind":kind,"phase":phase,"message":message.to_string(),"scope":SCOPE}).to_string()
}
fn evaluate_inner(input: &str) -> Result<Value, String> {
    let r: Request = serde_json::from_str(input).map_err(|e| issue("error", "request", e))?;
    if r.document.len() > 262144 {
        return Err(issue("refused", "admission", "Document exceeds 256 KiB"));
    }
    if r.fixture_label.len() > 1024 || r.first.len() > 256 || r.second.len() > 256 {
        return Err(issue(
            "refused",
            "admission",
            "Label exceeds 1024 bytes or selector exceeds 256 UTF-8 bytes",
        ));
    }
    let format = match r.format.as_str() {
        "" | "json" => GraphFormat::Json,
        "dot" => GraphFormat::Dot,
        _ => return Err(issue("error", "request", "Unsupported graph format")),
    };
    let task = match r.operation.as_str() {
        "validate" => ReviewTask::Validate,
        "emit" => ReviewTask::Emit(format),
        "preview" => ReviewTask::Preview(format),
        "summary" => ReviewTask::Summary,
        "inspect" => ReviewTask::Inspect,
        "source_status" => ReviewTask::SourceStatus,
        "readiness" => ReviewTask::Readiness,
        "review" => ReviewTask::Review,
        "diagnostics" => ReviewTask::Diagnostics,
        "chronicle" => ReviewTask::Chronicle,
        "word" => ReviewTask::Word(&r.first),
        "lineage" => ReviewTask::Lineage(&r.first),
        "neighborhood" => ReviewTask::Neighborhood(&r.first),
        "path" => ReviewTask::Path(&r.first, &r.second),
        "explain" => ReviewTask::Explain(&r.first),
        _ => return Err(issue("error", "request", "Unsupported review operation")),
    };
    let session = ReviewSession::from_yaml(&r.fixture_label, &r.document, custody::CUSTODY)
        .map_err(|e| issue("error", "fixture", e))?;
    session
        .admit_browser()
        .map_err(|e| issue("refused", "admission", e))?;
    let has_errors = session.has_errors();
    let (exit, stdout, stderr) = match session.run(task) {
        Ok(out) => (
            i32::from(r.operation == "validate" && has_errors),
            out,
            String::new(),
        ),
        Err(error) => (1, String::new(), format!("error: {error}\n")),
    };
    Ok(
        json!({"kind":"report","native_exit":exit,"stdout":stdout,"stderr":stderr,"has_errors":has_errors,"operation":r.operation,"scope":SCOPE,"custody":"109 pinned repository records; not caller acceptance"}),
    )
}
#[wasm_bindgen]
pub fn evaluate(input: &str) -> String {
    if input.len() > 1048576 {
        return issue("refused", "admission", "Request exceeds 1 MiB");
    }
    let out = match evaluate_inner(input) {
        Ok(v) => v.to_string(),
        Err(e) => e,
    };
    if out.len() > 2097152 {
        issue(
            "refused",
            "admission",
            "Report exceeds 2 MiB; no partial output",
        )
    } else {
        out
    }
}
#[wasm_bindgen]
pub fn engine_info() -> String {
    json!({"scope":SCOPE,"request_bytes":1048576,"document_bytes":262144,"report_bytes":2097152,"nodes":512,"edges":1024,"source_records_links":1024,"sequence_items":8192,"typed_values":32768,"typed_depth":24,"custody_records":custody::CUSTODY.len()}).to_string()
}
