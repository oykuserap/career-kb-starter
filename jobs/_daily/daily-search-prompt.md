# Daily job search (runs unattended)

Nobody is watching this run. Don't ask questions; make sensible choices and note them in the notes file.

1. Read `CLAUDE.md`, `00-overview.md`, `profile.md`, `preferences.md`, `connections.md` and `job-search-guide.md`. Follow every claim rule.
2. Read the newest `jobs/*-search-notes.md` file (not the startup ones) for endpoint tips (which APIs work, which sites need Chrome) and for the date the last run covered. If there is none, search the last 7 days.
3. Search every company in the "Target companies" table of `preferences.md` for postings since the last run. Use the target roles, title keywords, level, locations and filters there. Use curl/APIs from `job-search-guide.md` where they work; use Chrome for sites that block scripts.
4. Open each candidate posting and check it against the filters in `preferences.md` and the work authorization in `profile.md` (e.g. drop "no sponsorship", citizen-only or clearance roles if the owner needs sponsorship). Drop roles above or below the owner's level.
5. Check each match's legitimacy, then score it 0–100, both per `job-search-guide.md` ("Posting legitimacy", "Match score"). Drop Suspicious postings and list them under "Dropped" in the notes file. Write "Why it fits" and "Gaps" from facts in the pack only.
6. Results sheet: the "Sheets" section of `preferences.md` has the Daily Job Matches link; columns and format are in `jobs/sheets.md`. Read its `Matches` and `Runners-up` tabs first. Append the top K new matches (K = "Top matches per run" in `preferences.md`) to `Matches` and the next 10–15 (score ≥ 60) to `Runners-up`, status "New". Skip any Link or Job ID already in either tab. Never edit or delete existing rows. If there is no sheet link, skip this step.
7. Write `jobs/<today YYYY-MM-DD>-search-notes.md`. Start it with a **"Top matches this morning"** (the K new matches) table: Company | Job title | Location | Score | Link. Then: what the search learned, what was dropped and why, endpoint notes for next time.
8. If a step fails (sheet unreachable, Chrome not connected, site blocked), keep going with what works and list the problem at the top of the notes file. If the sheet can't be written, put all rows in the notes file instead.

Don't apply to jobs, send messages, or change any file other than the new notes file.
