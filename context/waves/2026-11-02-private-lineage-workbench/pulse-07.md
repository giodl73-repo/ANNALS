# Pulse 07 — byte-stable frozen controls on Windows checkouts

Post-retirement canonical native56 tests and current-state policy passed, but the
strict frozen-control file guard detected CRLF checkout bytes on this Windows
machine. The original Git blob still exactly matched frozen SHA-256 e1dcb978b4e7f7a4a8c1f35b10e45342f0beea0be5ae37ea5a69d82aa75fd788;
only outer JSON line endings differed. Escaped original CLI stdout/stderr payloads
and all source/artifact inventory comparisons were unchanged. Delivered Git-source
replays passed because extraction uses raw Git LF bytes.

An explicit file-specific text/eol=lf attribute now preserves the original frozen
JSON bytes in fresh Windows checkouts. No guard, native rule, control payload or
expected checksum is relaxed. Force-checkout and hash verification must prove the
fix locally, followed by complete private CI/source/artifact requalification and
a scoped follow-up TRACKER pointer/evidence update before closeout.
