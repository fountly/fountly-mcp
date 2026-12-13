---
name: stream-fill
description: Create, fill or refresh a Fountly research stream with dated claims, suitable headings and direct citations.
---

# Fill a stream

## Before writing

- [ ] Read the scope, limits, headings, sources and current version with `get_facts`. For a new stream, define them first. A clear scope keeps unrelated facts out.
- [ ] Check that each heading has useful primary sources. Missing sources make later checks difficult.
- [ ] Try answering the reader's main question. A full-looking stream can still miss the answer.

## For each fact

- [ ] Put one claim under the heading that describes it. Readers may request only one heading.
- [ ] Use a stable, readable ID. Reuse it for corrections so citations keep working.
- [ ] Give the event date, observation date or reporting period. Readers need to distinguish old evidence from a recent edit.
- [ ] Open the exact evidence page. A related page may describe a different subject. Keep direct links and flag sources outside the heading's declared coverage.
- [ ] Name secondary sources in the statement. Readers should know who made an estimate.
- [ ] For calculations, identify all inputs and their sources. Check units, scale and comparable periods. A table header can change a number by a factor of a million.
- [ ] Keep forecasts, revisions and outcomes separate. Overwriting the original hides what changed.
- [ ] Leave unsupported claims out. A failed search does not establish that something was never disclosed.
- [ ] Exclude personal data, credentials and confidential material, including URL parameters. Citations can reveal what the statement omits.

## Save and verify

- [ ] Write only to an authorized destination. Use `write_facts` with the last read version and a unique request ID. Validate with `dry_run` first. On a version conflict, read again and reconcile. Retry an unchanged write with the same request ID.
- [ ] Read the saved version back and check additions, corrections, removals and heading placement.
- [ ] Sample five random facts across the stream, or all if fewer. Open each source and verify its claim. Run a stream linter if available.
- [ ] Obtain explicit owner approval before first publication or any visibility change. For an existing public stream, follow its approved refresh routine.
