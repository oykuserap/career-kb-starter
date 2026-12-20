# Job search guide (for Claude)

How to search company career sites directly. Job boards like LinkedIn and Indeed are often stale or duplicated; the company's own site is the source of truth. Endpoints below worked in late 2026 and may change; if one breaks, fall back to the public careers page (or the browser) and note it in `jobs/YYYY-MM-DD-search-notes.md`.

## Method
1. Read `preferences.md` (companies, roles, locations, level, filters) and `profile.md` (skills, work authorization).
2. For each company, pull recent postings with the title keywords, then open each candidate posting and read its qualifications.
3. Keep only postings that match the level, location and filters. Skip "no sponsorship", US-citizen-only or clearance-required roles if the owner needs sponsorship.
4. Score each 0–100 against the pack (skills, years asked vs. owner's years, domain). Say **why it fits** and the **gaps** in one line each.
5. Never list a posting already listed before (check past search notes / the results sheet). Never invent a posting: every row needs a real link and job ID.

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
