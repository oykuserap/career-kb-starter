# Job search guide (for Claude)

How to search company career sites directly. Job boards like LinkedIn and Indeed are often stale or duplicated; the company's own site is the source of truth. Endpoints below worked in late 2026 and may change; if one breaks, fall back to the public careers page (or the browser) and note it in `jobs/YYYY-MM-DD-search-notes.md`.

## Method
1. Read `preferences.md` (companies, roles, locations, level, filters) and `profile.md` (skills, work authorization).
2. For each company, pull recent postings with the title keywords, then open each candidate posting and read its qualifications.
3. Keep only postings that match the level, location and filters. Skip "no sponsorship", US-citizen-only or clearance-required roles if the owner needs sponsorship.
4. Check **legitimacy** and **score** each posting (sections below). Say **why it fits** and the **gaps** in one line each.
5. Never list a posting already listed before (check past search notes / the results sheet). Never invent a posting: every row needs a real link and job ID.

## Match score (0–100)
Rate five dimensions 0–5 from facts in the pack only, then score = sum of (rating / 5 × weight), rounded.

| Dimension | Weight | 5 means | 0 means |
|---|---|---|---|
| Skills | 40 | owner has every required skill, each shown in a bullet | most required skills are gaps |
| Level | 20 | years and level asked match the owner's | 2+ levels off |
| Role | 15 | one of the target role families in `preferences.md` | unrelated role |
| Logistics | 15 | location/remote, sponsorship and salary floor all fit | one of them clearly fails |
| Domain | 10 | domain or product matches the owner's experience or projects | no overlap |

- **Unknown is not good or bad:** if the posting doesn't say (e.g. sponsorship), rate 3 and put "unknown: <what>" in Gaps.
- **Hard stops are not scored, they are dropped:** no sponsorship when the owner needs it, citizenship or clearance required, or 3+ levels off.
- **Bands:** 85+ strong apply · 70–84 apply · 55–69 maybe (say what would need to be true) · under 55 skip.
- **Show the breakdown** at the start of "Why it fits": `S4 L5 R4 Lo5 D3 · <one line why>`.

## Posting legitimacy
Check before scoring. These are signals, never accusations; write them as facts ("posted 94 days ago").

| Signal | Caution when |
|---|---|
| Live on the company's own site | only found on a job board, or the apply link is dead or redirects elsewhere |
| Age | posted 60+ days ago (or no date shown) |
| Reposts | same title + location at this company listed 2+ times in 90 days (check past notes and the sheet tabs) |
| Realistic requirements | entry-level title asking 4+ years, or 15+ unrelated "required" tools |
| Pay transparency | no pay range in a state that requires one (CA, CO, NY, WA, IL, MD, MA, MN, HI, VT, NJ, DC) |
| Who posts it | a staffing agency or recruiter with no client named |

- **Verdict:** 0 signals = **OK**. 1–2 = **Caution**: list it and start Gaps with `Caution: <signals>`. 3+, or the posting is gone = **Suspicious**: don't list it; note it in the search notes.
- Legitimacy never changes the match score.

## Endpoints that work with curl
- **Greenhouse** (many startups): `https://boards-api.greenhouse.io/v1/boards/<slug>/jobs?content=true`
- **Ashby** (many startups): `https://api.ashbyhq.com/posting-api/job-board/<slug>`
- **Lever**: `https://api.lever.co/v0/postings/<slug>?mode=json`
- **Amazon**: `https://www.amazon.jobs/en/search.json?base_query=<q>&loc_query=<loc>&sort=recent&result_limit=100` (results include `basic_qualifications`).
- **Microsoft**: `https://apply.careers.microsoft.com/api/pcsx/search?domain=microsoft.com&query=<q>&location=<loc>&sort_by=timestamp&start=N`, details at `/api/pcsx/position_details?position_id=<id>`. Retry on timeouts.
- **Google**: the results page `https://www.google.com/about/careers/applications/jobs/results?q=<q>&location=<loc>` embeds data in `AF_initDataCallback` (key `ds:1`).
- **Apple**: `https://jobs.apple.com/en-us/search?search=<q>&sort=newest`, parse `__staticRouterHydrationData` → `searchResults`. Detail pages can time out; retry.
- **Netflix**: `https://explore.jobs.netflix.net/api/apply/v2/jobs?domain=netflix.com&sort_by=timestamp`
- **Goldman Sachs**: POST `https://api-higher.gs.com/gateway/api/v1/graphql` (`roleSearch`).
- Some sites (e.g. Uber) block scripts; use the browser or skip and say so.

Finding a startup's slug: open its careers page and look for `boards.greenhouse.io/<slug>`, `jobs.ashbyhq.com/<slug>` or `jobs.lever.co/<slug>` links.

## After each search
Save `jobs/YYYY-MM-DD-search-notes.md`: what was searched, the best fits, what to skip next time, and any endpoint changes.
