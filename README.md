# Career Knowledge Pack (starter)

A folder that turns Claude Code into your personal job-search assistant. You give it your resume once, it interviews you to learn the details your resume leaves out, and from then on it can find jobs that fit you, tailor your resume for each one, write cover letters and help you prep for interviews. It only uses facts you've told it, so it won't make things up.

## What you need
- **Claude Code** (needs a Claude Pro or Max plan): https://claude.com/claude-code
- **Google Drive and Google Sheets connected** in claude.ai (Settings → Connectors), so Claude can create your job sheets. Do this before setup.
- **For the daily search (Mac only):** Google Chrome with the Claude in Chrome extension.
- **Tectonic**, which builds the resume PDFs. On a Mac: `brew install tectonic`. If you skip it, Claude can still write the resume, but you'll have to turn it into a PDF yourself (for example by uploading the `.tex` file to Overleaf).
- **Poppler**, for the ATS check (`resume/ats_check.py`): `brew install poppler`.

## Setup (about 20–30 minutes, one time)
1. **Unzip** this folder anywhere, e.g. `Downloads/career-kb-starter`.
2. **Add your resume:** put your current resume (PDF or Word) in the `resume/` folder.
3. **Open Claude Code in the folder.** In Terminal:
   ```
   cd ~/Downloads/career-kb-starter
   claude
   ```
   (You can also open the folder in VS Code and use the Claude Code extension.)
4. **Tell Claude to build your pack:**
   > Set up my knowledge pack from my resume.

   Claude will read your resume, fill in the files, make a clean master resume (`resume/master.tex`), and then **interview you one question at a time**: team size, tools you used, numbers you remember, what you can't share. Answer honestly. "I don't know" is a fine answer. Every answer gets saved, so you only answer once.
5. **Claude asks what you're looking for:** at least 5 target companies, roles, locations, level, and whether you need visa sponsorship. You can also say it all at once:
   > I want backend or data engineer roles at Google, Stripe, Datadog, Microsoft and Ramp, in Seattle or remote, new-grad level. I'll need visa sponsorship.
6. **Your Google Sheets and the daily job search.** Setup creates two sheets in your Google Drive and sends you the links: **Daily Job Matches** (jobs Claude finds) and **Applied Jobs** (every job you tailor a resume for is added automatically). You need Google Drive and Google Sheets connected in claude.ai (Settings → Connectors). On a Mac, Claude can also search your target companies every day at a time you pick and add the top K matches (you choose K) to the sheet. Setup offers it, or say:
   > Set up the daily job search.

   It runs on your laptop, so the laptop has to be on, and Claude Code plus Chrome (with the Claude in Chrome extension) must be installed. Change the time with `zsh jobs/_daily/install.sh 07:00`, or turn it off with `zsh jobs/_daily/install.sh off`.

## Day-to-day use
Just ask in plain English. Some examples:
- **Find jobs:** "Find new jobs that match me at my target companies." / "Search Stripe and Ramp for entry-level SWE roles."
- **Tailor a resume:** "Tailor my resume for this job: <link>". You get a 1-page PDF in `jobs/<company-role>/` plus a `changes.md` saying what changed and which gaps you should be ready to talk about.
- **Cover letter:** "Write a cover letter for that job."
- **Application questions:** "Help me answer 'Why do you want to work here?' for this role."
- **Interview prep:** "Prep me for the interview: likely questions and STAR stories from my experience."
- **Add something new:** "I started a new project, here's what it does…" or "Add my new internship." Claude updates the pack.
- **Referrals:** "Add my friend Alex at Google to my connections." Claude will then flag jobs where you know someone.

## What's in the folder
| File / folder | What it is |
|---|---|
| `CLAUDE.md` | Instructions Claude reads automatically. You don't need to edit it. |
| `00-overview.md`, `profile.md` | Your one-page summary and basic facts (filled in during setup). |
| `experiences/`, `projects/` | One file per job and project, with the details from your interview. |
| `preferences.md` | Target companies, roles, locations. |
| `connections.md` | People you know, for possible referrals. |
| `rulebook.md` | Resume-writing rules Claude follows (ATS keywords, the Google XYZ bullet formula, 1-page rules). Worth a skim. |
| `job-search-guide.md` | How Claude searches company career sites. |
| `resume/` | Your original resume, the blank template, and your `master.tex` after setup. |
| `jobs/` | One folder per application: tailored resume, cover letter, notes. |

## Tips
- **Always read the resume before you send it.** Claude follows strict rules, but you're the one who'll be asked about every line in an interview.
- **Correct it when it's wrong.** Say "that's not right, it was 3 people, not 5." Corrections are saved and always win.
- **More numbers, better bullets.** If you remember any number (users, time saved, data size), tell Claude.
- **Keep it private.** Once it's filled in, this folder has your phone, email and work details. Share the blank starter, not your filled-in copy.
