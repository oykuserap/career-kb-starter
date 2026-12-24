# Google Sheets layout (for Claude)

Create these in the owner's Google Drive with the Google Sheets connector during setup (CLAUDE.md step 6). Every sheet: delete the default "Sheet1", header in row 1, row 1 frozen, a filter on the header row across all columns, date cells formatted `yyyy-mm-dd`, link cells written as a hyperlink to the same URL. Put each link in the "Daily search" section of `preferences.md`.

## 1. "<Firstname> Daily Job Matches"
Tabs `Matches` and `Runners-up`, same layout.
- Header: background `#1E3863`, white bold text, vertical align middle, wrap.
- Data cells: "Why it fits", "Gaps" and "Link" are top-aligned and wrapped.

| Col | Header | Width (px) |
|---|---|---|
| A | Date found | 95 |
| B | Company | 120 |
| C | Job title | 260 |
| D | Location | 150 |
| E | Level | 95 |
| F | Match score (0-100) | 95 |
| G | Why it fits | 320 |
| H | Gaps | 320 |
| I | Link | 220 |
| J | Job ID | 110 |
| K | Status | 110 |

Status: dropdown (arrow), values New, Applied, Interviewing, Skip, Rejected, Offer. New rows: "New".

## 2. "<Firstname> Startup Job Matches" (only if startup search is on)
Tabs `Matches` and `Runners-up`, same header style as sheet 1.

| Col | Header | Width (px) |
|---|---|---|
| A | Date found | 95 |
| B | Company | 120 |
| C | Category | 130 |
| D | Job title | 260 |
| E | Location | 150 |
| F | Level | 95 |
| G | Match score (0-100) | 95 |
| H | Why it fits | 320 |
| I | Gaps | 320 |
| J | Sponsors visa? | 110 |
| K | Connection / Possible referral | 180 |
| L | Link | 220 |
| M | Job ID | 110 |
| N | Status | 110 |

"Sponsors visa?" is Yes / No / Unknown (leave the column out if the owner doesn't need sponsorship). Status dropdown as in sheet 1.

## 3. "<Firstname> Applied Jobs"
One tab, `Applied`.
- Header: background `#D8E5F7`, bold black text. Only "Match score (0-100)" wraps.

| Col | Header | Width (px) |
|---|---|---|
| A | Date applied | 100 |
| B | Company | 150 |
| C | Job title | 340 |
| D | Location | 230 |
| E | Match score (0-100) | 90 |
| F | Job link | 300 |
| G | Notes | 280 |
| H | Status | 140 |

Status: strict dropdown shown as chips: "In progress" (chip `#FFF2B2`), "Declined" (`#F9CCCC`), "Got interview" (`#CCEDCC`). New rows: "In progress".

### Applied Jobs rules
- Every time a resume is tailored, add one row. "Date applied" = the day the owner asked for the tailored resume.
- Match score: copy it from the job's row in a Matches/Runners-up tab; leave blank if the job wasn't from a search.
- Notes: where the score came from, job ID, anything notable (e.g. "asks 2+ yrs").
- If the owner decides not to apply, delete that row. Never change rows otherwise; the owner updates Status.
