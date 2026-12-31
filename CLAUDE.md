# Career knowledge pack: Claude guide

This folder is a knowledge pack about **one job seeker (the owner)**: who they are, their experience and projects, resume rules, and job-search preferences. Use it to find matching jobs, write tailored resumes, cover letters and application answers, and prepare for interviews.

Owner: `[NAME — filled in during setup]`. Last updated: `[DATE]`. Status: **not set up yet** (see "First-time setup" below).

## First-time setup (do this when the pack is still blank)
If `profile.md` still has `[FILL]` placeholders, the pack hasn't been set up. Run this flow:
1. **Find the resume.** Look in `resume/` for a PDF, DOCX or .tex file the owner added. If there isn't one, ask them to drop their resume into `resume/` and stop.
2. **Draft the pack from the resume.** Fill `profile.md`, `00-overview.md` and `leadership.md`. Create one file per job in `experiences/` and one per project in `projects/`, copying the `_template-*.md` layout. Mark every fact taken from the resume as **(resume)**. Never invent anything.
3. **Make the master resume.** Copy `resume/resume-template.tex` to `resume/master.tex` and fill it with the resume's content as-is. Build it with `tectonic resume/master.tex` and check it's 1 page.
4. **Interview the owner**, one short question at a time, starting with the most recent job: missing numbers, tools used daily, team size and their own role, anything confidential. Write each answer into that file's **"Owner answers"** section with the date.
5. **Ask job-search preferences**, one at a time, and fill `preferences.md`: target companies (**at least 5**; if they give fewer, suggest a few that fit their roles and location and let them choose; fill the table with each career site), roles, locations, level, work authorization / sponsorship.
6. **Set up the Google Sheets and the daily search.**
   1. Check the Google Sheets connector is available. If not, ask the owner to connect Google Drive and Google Sheets in claude.ai (Settings → Connectors), then restart Claude Code.
   2. Create "<Firstname> Daily Job Matches" and "<Firstname> Applied Jobs" in their Google Drive, laid out exactly as `jobs/sheets.md` says. Give the owner both links and save them in `preferences.md` ("Sheets").
   3. Offer the daily search (Mac only): Claude runs every day at a set time on this laptop, finds the top matches at the target companies from step 5, and adds them to the Daily Job Matches sheet. If they want it, ask one at a time:
      - What time should it run? (24-hour, e.g. 00:30. The laptop must be on; a sleeping Mac runs it when it wakes.)
      - How many top matches (K) should it add each run? (Recommend 10.)
      - Also search startups? If yes: which ones (fill "Startup companies", finding each Greenhouse/Ashby/Lever slug per `job-search-guide.md`) and K for startups (recommend 20). Then create "<Firstname> Startup Job Matches" per `jobs/sheets.md` and give them the link.
      Save the answers in the "Daily search" section of `preferences.md`.
   4. Check that the `claude` CLI works in Terminal and the Claude in Chrome extension is connected (some career sites need Chrome). Run `zsh jobs/_daily/install.sh HH:MM`. Offer a test run now with the `launchctl kickstart` command it prints, then check `jobs/_daily/logs/`, the new notes file and the sheet.
   To change the time later: rerun `install.sh` with a new time. To stop it: `install.sh off`. To change K or companies: edit `preferences.md`.
7. Update the "Owner" and "Status" lines above, and the section order they prefer (rulebook section 12).

## Start here (after setup)
1. `00-overview.md`: one-page summary. Read first.
2. `profile.md`: contact, education, skills, dates, work authorization.
3. `rulebook.md`: the resume playbook. Follow it for every resume and cover letter.
4. `preferences.md`: target companies, roles, locations. Used for job searches.
5. Then open only the experience or project files you need.

## Folder map
```
├── README.md          for humans: how to use this pack
├── CLAUDE.md          this guide
├── 00-overview.md     one-page summary
├── profile.md         contact, education, skills, timeline, work authorization
├── preferences.md     target companies, roles, locations
├── rulebook.md        resume playbook
├── leadership.md      clubs, volunteering, mentoring
├── connections.md     contacts / possible referrals by company
├── job-search-guide.md  how to search company career sites
├── experiences/       one file per job (copy _template-experience.md)
├── projects/          one file per project (copy _template-project.md)
├── resume/            the owner's original resume + master.tex (base for tailoring)
└── jobs/              one folder per application
    ├── _daily/        daily search: prompts, run script, install.sh, logs
    └── _startup-runs/ daily startup CSVs
```

## Common requests
- **"Find jobs for me" / "search <companies>"**: follow `job-search-guide.md` and `preferences.md`. Check each posting's real page, level, location and sponsorship before listing it. Check legitimacy and give the match score (0–100, five dimensions) per `job-search-guide.md`, plus why it fits and gaps.
- **"Tailor my resume for <job link>"** or **"ATS check"**: use the `ats-resume` skill (`.claude/skills/ats-resume/SKILL.md`), which follows rulebook sections 7 and 9 and adds pass/fail checks. Save to `jobs/<company-role>/` as `Firstname_Lastname_Resume_<Company>_<Role>.tex/.pdf` plus `changes.md` (what changed, why, gaps). Then add a row to the Applied Jobs sheet (rules in `jobs/sheets.md`) and give the owner the link.
- **"Set up / change the daily job search"**: follow setup step 6.
- **"Write a cover letter"**: rulebook section 6, only real achievements, 1 page.
- **"Prep me for the interview"**: use the JD + pack: likely questions, STAR stories from the experience files, gaps to be ready for.
- **Application form questions**: answer from `profile.md`; confirm work-authorization answers with the owner before submitting.

## Resume build
- Build with `tectonic <file>.tex` (install: `brew install tectonic`). Keep `\usepackage[sfdefault,lf]{carlito}` and the `\ifdefined\pdfgentounicode` guards; without `lf`, digits can turn into garbage when an ATS extracts the text.
- Always check: 1 page, PDF text extracts cleanly, no one-word second lines. Run `python3 resume/ats_check.py <pdf> --keywords <keywords.txt> --master resume/master.tex` (needs `brew install poppler`).

## How each file is organized
Summary, timeline, what they built, tech, measurable facts (each with a source), skills/keywords, open questions, and an **"Owner answers"** section at the end. **Owner answers override anything above them in the same file.**

## Claim rules (never break)
- **Truthfulness:** never invent employers, titles, dates, skills or numbers. Use only numbers listed in a file's measurable facts or owner answers. If a number is missing, write `[ADD METRIC]` or ask the owner.
- Facts marked **(resume)** come from the original resume and are accepted until the owner corrects them.
- Add rules here as the owner confirms or restricts claims (e.g. confidential employer details, exact degree wording).

## Style when talking to the owner
Short, brief and plain. One question at a time. Recommend an option instead of listing many.

## Keeping this pack current
- New experience → `experiences/experience-<name>.md`. New project → `projects/project-<name>.md`. Same layout, with an "Owner answers" section.
- After changes, update `00-overview.md` and `profile.md` so they stay in sync.
- After each job search, save short notes in `jobs/YYYY-MM-DD-search-notes.md` (what was found, what to skip next time).
