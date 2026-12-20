# Career knowledge pack: Claude guide

This folder is a knowledge pack about **one job seeker (the owner)**: who they are, their experience and projects, resume rules, and job-search preferences. Use it to find matching jobs, write tailored resumes, cover letters and application answers, and prepare for interviews.

Owner: `[NAME — filled in during setup]`. Last updated: `[DATE]`. Status: **not set up yet** (see "First-time setup" below).

## First-time setup (do this when the pack is still blank)
If `profile.md` still has `[FILL]` placeholders, the pack hasn't been set up. Run this flow:
1. **Find the resume.** Look in `resume/` for a PDF, DOCX or .tex file the owner added. If there isn't one, ask them to drop their resume into `resume/` and stop.
2. **Draft the pack from the resume.** Fill `profile.md`, `00-overview.md` and `leadership.md`. Create one file per job in `experiences/` and one per project in `projects/`, copying the `_template-*.md` layout. Mark every fact taken from the resume as **(resume)**. Never invent anything.
3. **Make the master resume.** Copy `resume/resume-template.tex` to `resume/master.tex` and fill it with the resume's content as-is. Build it with `tectonic resume/master.tex` and check it's 1 page.
4. **Interview the owner**, one short question at a time, starting with the most recent job: missing numbers, tools used daily, team size and their own role, anything confidential. Write each answer into that file's **"Owner answers"** section with the date.
5. **Ask job-search preferences** (target companies, roles, locations, level, work authorization / sponsorship) and fill `preferences.md`.
6. Update the "Owner" and "Status" lines above, and the section order they prefer (rulebook section 12).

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
```

## Common requests
- **"Find jobs for me" / "search <companies>"**: follow `job-search-guide.md` and `preferences.md`. Check each posting's real page, level, location and sponsorship before listing it. Give a match score (0–100), why it fits, and gaps.
- **"Tailor my resume for <job link>"**: follow rulebook sections 7 and 9. Save to `jobs/<company-role>/` as `Firstname_Lastname_Resume_<Company>_<Role>.tex/.pdf` plus `changes.md` (what changed, why, gaps).
- **"Write a cover letter"**: rulebook section 6, only real achievements, 1 page.
- **"Prep me for the interview"**: use the JD + pack: likely questions, STAR stories from the experience files, gaps to be ready for.
- **Application form questions**: answer from `profile.md`; confirm work-authorization answers with the owner before submitting.

## Resume build
- Build with `tectonic <file>.tex` (install: `brew install tectonic`). Keep `\usepackage[sfdefault,lf]{carlito}` and the `\ifdefined\pdfgentounicode` guards; without `lf`, digits can turn into garbage when an ATS extracts the text.
- Always check: 1 page, PDF text extracts cleanly, no one-word second lines.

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
