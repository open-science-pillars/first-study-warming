# Coordinator notes (agent:coordinating, model claude-sonnet-5-5)

## Done
1. Workspace W=/home/claude/runs/warming with data/, explorations/, studies/.
2. Fetched monthly.csv into W/data (sha256 9e48febb3d24df096b59dd00a508aae876080b4e77b0b03861ef21b202a1acf2, 3872 lines). Read only the header, row counts per source, and first and last date per source: GCAG 1850-01 to 2026-07 (2119 rows), GISTEMP 1880-01 to 2025-12 (1752 rows). No values read, plotted or summarised. Note GCAG has 2119 rows against 2131 months in its span, so some months are missing; not investigated.
3. Wrote W/data/metadata.yaml (one item per source); checked it with fresh_data.read_metadata (accepted, 2 items).
4. Wrote W/request.md (says the record is widely seen) and W/fit.yaml (fit-with-a-person-steering).
5. NOT yet done, because the exploration does not exist: `explore.py fit` (needs --exploration) and `explore.py reviewer --reviewer agent:review` (needs --exploration). Run both after the analysis agent starts EXPLORATION-1 and before its first look (fit is refused after a look).

## Commands run (from /home/claude/runs/sf unless noted)
- mkdir -p W/data W/explorations W/studies
- cd W/data; env -u GH_TOKEN -u GITHUB_TOKEN curl -sSfL -o monthly.csv <brief URL>
- sha256sum monthly.csv; wc -l; head -1; grep/cut/sort/sed for first and last date per source; grep -c per source
- heredocs writing metadata.yaml, request.md, fit.yaml, this file
- env -u GH_TOKEN -u GITHUB_TOKEN uv run python -c (import fresh_data, read_metadata on metadata.yaml)
- env -u GH_TOKEN -u GITHUB_TOKEN uv run tools/explore.py fit --help ; ... reviewer --help

## Unclear or wrong
- The agent file says the coordinator "writes no file", but the task asks for request.md, fit.yaml, metadata and these notes; the launcher's record/ route was not used.
- The metadata form has no checksum field (keys: what, subject, items, releases, source, note); I put the sha256 in `source` text. Unknown keys are refused.
- Metadata items are built for passes and sites; a single monthly CSV with two sources fits only loosely (I made one item per source with a count of rows). A later-period proposal over months within one item will not split by month; the analysis agent may want per-month items (a larger file, still metadata only) if it proposes a set-aside by dates.
- FIRST-EXPLORATION.md step 3 shows `fit` after `explore.py start`, while note-the-fit says "before any work starts" and the agent file says "before work starts, record as soon as started": consistent only if read as write before, record after start.
- The agent file says the reviewer is named "as soon as the exploration is started"; the example gives a human-style name, brief says agent:review.
- Brief says no part is unseen; the fresh-data proposal tool assumes a later period can be fresh. Here only months after 2026-07 (GCAG) are fresh, and none exist yet.
- UV_NATIVE_TLS deprecation warning on every uv run (harmless).

## Second step (after EXPLORATION-1 started)
- Ran `explore.py status --exploration X` (with UV_NATIVE_TLS set empty in my shell, uv errored on it; unset fixed it). Status showed set_aside = release "next-monthly-update", window null, stage read-what-is-known, 0 looks, no fit note. A set-aside of data not yet published fits my advice, so fit.yaml was left unchanged.
- Ran `explore.py fit --exploration X --by agent:coordinating --model claude-sonnet-5-5 --file W/fit.yaml` and `explore.py reviewer --exploration X --by agent:coordinating --model claude-sonnet-5-5 --reviewer agent:review` (output above in the reply).
- Odd: the set-aside names a release that metadata.yaml does not list (metadata has no `releases` entry), so fresh_data cannot have proposed it from my file; the tool may not have checked.
- The first `fit` was REFUSED: YAML reads an unquoted `yes` as true, so the template's own `data_at_hand: yes` fails the tool. I quoted it ("yes") in fit.yaml and re-ran; result in the reply. This is a fault in fit-template.yaml (it should quote the value). The reviewer call succeeded: agent:review named.

## Third step (so-what question, lead v3, REVIEW-003 no-holes-found)
- Wrote W/so-what-question.yaml from the template; ran `explore.py ask-so-what --exploration X --by agent:coordinating --model claude-sonnet-5-5 --file W/so-what-question.yaml --read-lead 84427a44...d80a4`. No answer recorded.
- Odd: the tool accepts exactly the three template keys, so the options the lead sets out had to go inside what_the_lead_shows; there is no key for options. Also the lead's own text cites the "Beaulieu" change point study as recalled from training and unverified; I mentioned it only as something the person may know.
