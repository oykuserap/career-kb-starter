# Daily startup job search (runs unattended right after the company search)

Nobody is watching this run. Don't ask questions; make sensible choices and note them in the notes file.

1. Read `CLAUDE.md`, `00-overview.md`, `profile.md`, `preferences.md`, `connections.md` and `job-search-guide.md`. Follow every claim rule.
2. Read the newest `jobs/*-startup-search-notes.md` files, plus the newest CSVs in `jobs/_startup-runs/`, for endpoint tips and the date the last startup run covered. If there are none, search the last 7 days.
3. Search every company in the "Startup companies" table of `preferences.md` for postings since the last startup run. Use the Greenhouse/Ashby/Lever slugs listed there (find missing slugs from the careers page and note them). Same roles, level, locations and filters as the main search, plus US-remote if `preferences.md` allows remote.
4. Open each candidate posting and check it against the filters in `preferences.md` and the work authorization in `profile.md`. Drop roles above or below the owner's level.
5. Check each match's legitimacy, then score it 0–100, both per `job-search-guide.md` ("Posting legitimacy", "Match score"). Drop Suspicious postings and list them under "Dropped" in the notes file. Write "Why it fits" and "Gaps" from facts in the pack only. Fill "Sponsors visa?" (Yes/No/Unknown) if the owner needs sponsorship, and "Connection / Possible referral" from `connections.md` by company.
6. Startup sheet: the "Sheets" section of `preferences.md` has the Startup Job Matches link; columns and format are in `jobs/sheets.md`. Read `Matches` and `Runners-up` first. Append the top K new matches (K = "Startup top matches per run" in `preferences.md`) to `Matches` and the next 10–15 (score ≥ 60) to `Runners-up`, status "New". Fill "Category" from the startup table. Skip any Link or Job ID already in either tab. Never edit or delete existing rows. If there is no sheet link, skip this step.
7. Save the same rows to `jobs/_startup-runs/<today YYYY-MM-DD>-matches.csv` and `-runners-up.csv`.
8. Write `jobs/<today YYYY-MM-DD>-startup-search-notes.md`. Start it with a **"Top startups this morning"** (the K new matches) table: Company | Job title | Location | Score | Link. Then: what the search learned, what was dropped and why, endpoint notes for next time.
9. If a step fails (sheet unreachable, API down), keep going with what works and list the problem at the top of the notes file. If the sheet can't be written, the CSVs still hold the rows.

Don't apply to jobs, send messages, or change any file other than the new notes file and the two new CSVs.
