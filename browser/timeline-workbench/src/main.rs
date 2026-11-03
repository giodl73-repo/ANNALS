use std::io::{self, Read, Write};
#[derive(serde::Deserialize)]
#[serde(deny_unknown_fields)]
struct Transport {
    request: String,
    sources: String,
    facts: String,
}
fn main() {
    let mut bytes = Vec::new();
    let output = match io::stdin()
        .take((2 * duchy_workbench::MAX_PACKET_BYTES + 65536) as u64 + 1)
        .read_to_end(&mut bytes)
    {
        Ok(_) if bytes.len() <= 2 * duchy_workbench::MAX_PACKET_BYTES + 65536 => {
            match serde_json::from_slice::<Transport>(&bytes) {
                Ok(t) => duchy_workbench::evaluate(&t.request, &t.sources, &t.facts),
                Err(e) => duchy_workbench::refusal("Transport", &e.to_string()),
            }
        }
        _ => duchy_workbench::refusal("Transport", "Expected bounded UTF-8 JSON transport"),
    };
    let code = match serde_json::from_str::<serde_json::Value>(&output) {
        Ok(v) if v["kind"] == "report" => 0,
        Ok(v) if v["kind"] == "refusal" => 2,
        _ => 3,
    };
    if writeln!(io::stdout().lock(), "{output}").is_err() {
        std::process::exit(2);
    }
    std::process::exit(code);
}
