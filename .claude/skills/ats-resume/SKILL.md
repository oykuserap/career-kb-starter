---
name: ats-resume
description: Tailor the owner's resume to one job post with hard ATS and truth gates (gap check before drafting, keyword coverage %, exact titles/dates, 1 page, clean text extraction). Use for "tailor my resume for <link>", "ATS check this resume", "how well does my resume match this job".
---

# ATS resume (one job post)

The rules live in `rulebook.md` (sections 7, 8, 9, 10–13). This skill adds the order and the gates. A FAIL gate blocks delivery.

## Steps
1. **Duplicate check.** Look in `jobs/` and the Applied Jobs sheet for the same company + job ID. If found, tell the owner and ask whether to redo or reuse.
2. **Save the JD** in full to `jobs/<company-role>/job-post.md` (rulebook 9 #1).
3. **Keywords file.** Extract per rulebook 8.3 into `jobs/<company-role>/keywords.txt`: one per line, `!` for required, alternate forms with `|` (`!CI/CD|continuous integration`). Keep the JD's exact spelling.
4. **Gap check: show it before drafting.** Sort each keyword into: **have** (named skill in the pack), **shown-not-named** (evidence in a bullet, not in Skills: a wording fix), **gap** (no trace). Show the owner the gaps and ask about any "maybe" one at a time. Gaps never go on the resume.
5. **Fit score and legitimacy** per `job-search-guide.md` ("Match score", "Posting legitimacy"): show the five-dimension breakdown, the band, one line of why and one of gaps. Under 55 or Suspicious: say it plainly and recommend skipping, but let the owner decide.
6. **Recruiter risk map** (3 lines max): the doubts a recruiter will have (e.g. "only 1 yr Go", "no cloud") and which line on the page answers each.
7. **Draft** from `resume/master.tex` per rulebook 7.4–7.11. Keywords go in the summary (if any), the first bullet of each relevant role, and Skills. Reword real work into the JD's words (8.2); never broaden scope.
8. **Six-second gate.** The top third of the page shows: the role they fit, the strongest proof, the JD's top 2–3 skills.
9. **Build and check:**
   ```
   tectonic jobs/<dir>/<file>.tex
   python3 resume/ats_check.py jobs/<dir>/<file>.pdf --keywords jobs/<dir>/keywords.txt --master resume/master.tex
   ```
   FAIL = fix and rebuild (cut words, never shrink the font). WARN on missing keywords = reword real evidence or accept the gap. Coverage target 75–85% of keywords the owner truly has; never pad to 100.
10. **Truth gate (manual).** Every number on the page appears in a fact file's measurable facts or Owner answers. Any changed verb that changes meaning ("helped" → "led") needs the owner's OK.
11. **Deliver** `changes.md` (rulebook 9 #10) with: fit score, coverage before → after, gaps, risk map, `[ADD METRIC]` items. Add the Applied Jobs row (`jobs/sheets.md`). Report: PDF path, pages, coverage %, open gaps.

Needs `brew install poppler` (for `pdftotext` / `pdfinfo`) and `tectonic`.
