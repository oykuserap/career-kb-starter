# Resume Playbook

Rules for tailoring a master resume to a specific job post. Every rule is meant to be checkable. Sources are cited in [brackets]; sections 0–6 are distilled from a resume-writing course (ATS slide deck, templates, checklists, prompt guides), and sections 7–13 add later research. Names like "Alex Moreno" and "Devon Marsh" are the course's sample resumes, not real candidates.

**This pack builds resumes in LaTeX** (`resume/master.tex`, built with `tectonic`). The Word-template details in section 1.1 are background on what a clean ATS resume looks like; apply the same ideas to the LaTeX template.

---

## 0. Hard rules (never break)

1. **Truthfulness:** never invent employers, titles, dates, skills, degrees, certifications, or metrics. Rephrase, reorder, and emphasize only. If a metric is missing, put a placeholder `[ADD METRIC]` or ask the candidate. Do not guess. [12 Prompts #1, #3, #10; ChatGPT Notes prompts #2, #3, #10; Slide 37]
2. List only skills the candidate really has and can show in an interview. [Slide 37]
3. Use a single column. No tables used for layout, no text boxes, no sidebars, no images, icons, charts, star/bar skill ratings, or photos. [Slides 16, 34; Bingo; Devon Marsh]
4. Keep all content in the document body. Nothing important, especially name or contact details, goes in the header or footer. [Slide 16]
5. Use the **same format for every date**. [Checklist; Slide 23]
6. Length is **1 page** for students and early-career candidates (under about 2 years of experience, which covers every sample template here). The maximum for anyone is 2 pages. Target 450–650 words. [Slides 15, 19, 34; Checklist]
7. Name the file `Firstname_Lastname_Role.pdf` (or `.docx`), and make the name match the name on the resume. [Checklist; Slide 31; Notes "9 fixes" #8]

---

## 1. Templates: structure, layout, formatting

### 1.1 Recommended base: `Resume_Template_Clean.docx` (filled example: `SoftwareEngineer_AlexMoreno.docx`)

These two files share the same skeleton. The Clean template holds the rules as placeholder text. Alex Moreno is a finished one-page example of the same template for a software engineer. **Use Resume_Template_Clean.docx as the base for generating the final .docx.** It is single-column, has no tables, no header or footer, no images, uses one font, and is ATS-safe.

**Exact section order and headings** (headings are ALL CAPS, bold, 11 pt, left-aligned, plain text with no rule line):

1. Header block, centered, with no heading:
   - `First Last`: bold, 20 pt
   - `City, State`: 11 pt. Give city and state only, never a street address.
   - `(000) 000-0000  •  first.last@email.com  •  linkedin.com/in/yourhandle`: 11 pt, separated by two spaces + `•` + two spaces. Alex adds `  •  github.com/handle`.
   - (blank line)
   - Headline: `Target Job Title  |  Specialty or Top Credential`, bold, 16 pt, centered, separated by two spaces + `|` + two spaces. Alex's version is `Software Engineer  |  Backend & Cloud  |  Python, Java, AWS`.
   - (blank line)
   - Summary paragraph: 11 pt, **centered**, with no heading. Write it as 2–4 sentences. Start with a noun phrase describing what the candidate is, and never start with "I". Include the field + years of experience, 2–3 tools or domains the candidate really knows, one concrete result with a number, and optionally the strongest credential at the end. **Write it last.**
2. `TECHNICAL SKILLS`: one line per category in the form `Category: item, item, item`. The category label and colon are bold, the items are regular. Use 3–4 categories. Alex's categories: Languages / Backend & APIs / Cloud & DevOps / Testing & Practices.
3. `PROFESSIONAL EXPERIENCE`: for each role:
   - The role line is fully bold: `Job Title, Organization Name – (City, State)` + TAB + `Mon Year – Present`. The date sits on a **right-aligned tab stop at 7.0"** (7.25" in Alex, whose left margin is 0.81"). There is an en dash `–` between the org and the location, and the location is in parentheses.
   - Bullets: 3–4 for the most recent or relevant role and 2–3 for older roles. Each follows `Action verb + what you did + tool or method + result or scale (number)`. Alex's are about 85–95 characters each (one line at 11 pt). **Superseded by section 11:** bullets follow XYZ and run 1–2 lines.
   - A blank line separates roles.
4. `PROJECTS`: project name on its own bold line (Alex: `CampusSwap — Student Marketplace`), then 1–2 bullets. The first bullet covers what was built, the tools, who it served, and the outcome. The second gives one technical-depth detail plus a number.
5. `EDUCATION`: line 1 in bold is `Institution Name – (City, State)` + TAB + `Expected Mon Year` or `Year – Year`. Line 2 is regular: `Degree, Major — GPA X.X / 4.0` (Alex: `B.S., Computer Science — GPA 3.7 / 4.0`). Previous institutions follow in the same pattern.
6. `CERTIFICATIONS`: `**Certification Name**  |  Issuing Body — Year` or `— In Progress (Expected Mon Year)`.

Section order note: in-progress items must still show an expected date.

**Date format (Clean/Alex):** `Mon Year – Mon Year` with a three-letter month (May, Aug, Sep, Nov) and an en dash with spaces. Current roles use `– Present` and future graduation uses `Expected Mon Year`. The Checklist writes this as MMM YYYY – MMM YYYY. (Resume Template.docx spells out the full month, "March 2021", which is also acceptable. The Devon Marsh anti-example mixes `September 2024` with `06/2023`, and that mixing is the error. **Pick one format and keep it everywhere.**)

**Precise docx internals (for a fill-in script):**
- The file is a Google Docs export: no `docProps/app.xml`, and the style IDs are `Normal, Heading1–6, Title, Subtitle, TableNormal`. **Every paragraph uses style `normal`** (the Heading styles are never used). All formatting is direct run formatting.
- docDefaults: Calibri, `w:sz=21` (10.5 pt). Runs override this to 11 pt (name 20 pt, headline 16 pt).
- Page is US Letter 8.5×11 (12240×15840 twips). Margins are 0.75" on all sides (1080 twips). Alex uses left 0.81" (1170). Header and footer distance is 0.5" and both are empty.
- Paragraph spacing is before=0, after=0, line=1.0 (single). Vertical rhythm comes from **empty paragraphs** between blocks.
- Font color is explicitly `000000`. There is no underline, no color, and no italics except where noted.
- **Bullets are literal text, not Word numbering.** Clean uses the run text `"•\t..."` with left indent 12.9 pt and a hanging (first-line) indent of −12.9 pt. Alex uses `"• ..."` (bullet + space) with left indent −4.5 pt. A script should copy an existing bullet paragraph (deepcopy the `w:p`) and replace its text so the indent is preserved. It should not use `List Bullet` styles, which don't exist in this file.
- Role, education, and dated-project lines have one right-aligned tab stop at 7.0" (Clean) or 7.25" (Alex). The text is `left part + "\t" + date`, and both runs are bold.
- Skill lines have two runs: bold `"Category: "` and regular `"items"`.
- Certification lines have two runs: bold `"Name"` and regular `"  |  Issuer — Year"`.
- Tables: 0. Hyperlinks: 0 (links are plain text). Images: 0. Section breaks: 1.
- Paragraph map of the Clean template (0-based): 0 name; 1 city; 2 contact; 3 blank; 4 headline; 5 blank; 6 summary; 7 blank; 8 `TECHNICAL SKILLS`; 9–12 skill categories; 13 blank; 14 `PROFESSIONAL EXPERIENCE`; 15 role 1 line; 16–19 role 1 bullets; 20 blank; 21 role 2 line; 22–24 role 2 bullets; 25 blank; 26 `PROJECTS`; 27 project 1 name; 28–29 bullets; 30 project 2 name; 31 bullet; 32 blank; 33 `EDUCATION`; 34 inst 1 line; 35 degree line; 36 blank; 37 inst 2 line; 38 degree line; 39 blank; 40 `CERTIFICATIONS`; 41–42 cert lines.
- Recommended generation approach: open the Clean template, keep paragraphs 0–8 as prototypes, and for each repeating block clone the prototype paragraph (role line, bullet, project name, edu line, degree line, cert line). Set run texts while keeping run properties, then delete any unused prototypes. Check that the result is 1 page (convert to PDF and count pages if a converter is available; otherwise keep to ≤ ~46 non-empty lines at 11 pt with 0.75" margins, as Alex's full page does).

### 1.2 `Resume Template.docx` (Robert McMullan, VP-level): an alternative, not recommended as the base
- Times New Roman throughout. docDefaults are Cambria 11 with after=10 pt and line 1.15, but runs override to TNR. Margins: top/bottom 0.4", left/right 0.5". Contains an embedded NotoSansSymbols font.
- Name: `Heading 1` style, TNR 28 pt, color `1F497D` (navy), centered. Title line: `Heading 2`, TNR 15 pt, `Title • Brand phrase`. Contact line: TNR 12 pt, `(phone) | email | City, ST | LinkedIn`, where "LinkedIn" is a hyperlink (2 hyperlinks in the file).
- Section headings are `Heading 3` paragraphs made of dashes, e.g. `------ PROFESSIONAL SUMMARY ------`, navy `1F497D`, centered. Order: PROFESSIONAL SUMMARY → AREAS OF EXPERTISE → PROFESSIONAL EXPERIENCE → EDUCATION → CERTIFICATIONS.
- AREAS OF EXPERTISE is a **2×2 table** (`PROFESSIONAL SKILLS` / `TECHNICAL SKILLS` labels on the left, pipe-separated lists on the right). Tables are less ATS-safe.
- Role line: **bold title**, regular `Company | City, ST`, and the date is pushed right with multiple tabs and spaces (fragile). Format is `March 2021 – Present`. Next comes a one-sentence italic or plain scope paragraph (justified). Bullets use real Word numbering (`numPr`, indent 36/−18 pt), and each starts with a **bold sub-theme label**: `Hypergrowth Scaling: Led ...`. This is the "sub-sections / sub-themes" tip from Slide 42.
- Certifications: `Name | Year` joined by a line break.
- Useful ideas to borrow: a one-line role scope statement, bold theme labels on bullets for senior candidates, and a Summary that is a paragraph with numbers (e.g. "42 to 310 employees in 30 months ... time-to-fill cut 48%").
- Drawbacks as a base: tables, dash-art headings, tab-stack date alignment, color, and heading styles used for decoration.

### 1.3 Alternative section orders from other sources
- Slide 9 "What to show": Summary, Skills, Work Experience, Education, Projects (fresher), Achievements, Certificates.
- Checklist order for freshers: Personal Info → Skills → Education → Projects → Internships → Activities → Certifications.
- Slide 42 (Applicability): if the candidate has experience, **lead with experience**. Education goes at the end of page 1 or after experience. Skills may come before experience if the work is tool-heavy. No relevant courses if the candidate has matching experience.
- **Decision rule:** default to the Clean order (Header/Headline/Summary → Skills → Experience → Projects → Education → Certifications). For a student with no relevant experience, move Education above Experience and Projects. Include a Projects section when experience is under 2 years. With more than 2 years of experience, fold projects into the experience bullets (Slide 20). Headings may be renamed to fit the post, e.g. "Research Experience" or "Additional Employment Experience" (Slide 37).

### 1.4 Formatting rules (all sources)
- [ ] Body font 10–12 pt (the Checklist says 10–12; Slide 41 says 11 pt or more is preferred). Templates use 11 pt body, 20 pt name, 16 pt headline.
- [ ] One simple font. Make headings visually distinct from bullets (bold or caps).
- [ ] Use bold and italics for emphasis. **No underlining.**
- [ ] Leave enough white space and don't cram. Keep margins no narrower than 0.5", preferably 0.75".
- [ ] Content stays inside the margins (Slide 15 margin rule).
- [ ] Use simple round bullets `•` and the same bullet style everywhere.
- [ ] Punctuation: either every bullet ends with a period or none does (Slide 31). The Clean/Alex templates put a period on every bullet.
- [ ] Use a clear visual hierarchy and descriptive section headings.
- [ ] Tense: present tense for the current role and past tense for past roles. Active voice. No personal pronouns (I, me, my, our).
- [ ] Links: LinkedIn is always included (with a custom URL, not the default auto-generated tail), plus GitHub or portfolio when relevant. Test every link. Clickable links to projects help.
- [ ] Total bullets in the core (experience + projects) section: **12–18** (Slide 29). Up to 5 bullets per role (Slide 17 "Professional Experience"). Keep 3 bullets or fewer per project.
- [ ] Work history should go back no more than 10–15 years, in reverse-chronological order.

---

## 2. Bullet writing: Google XYZ formula and action verbs

### 2.1 Formulas [Google XYZ Formula.pdf; Slide 43]
- **Google XYZ:** `Accomplished [X] as measured by [Y], by doing [Z].`
- **Austin Belcak variant:** Action word + uncommon/industry words + action word + measurable metric, e.g. *"Developed tiered triage system that eliminated 40% of JIRA ticket backlog in less than 8 weeks."*
- **Jonathon Javier color model:** every bullet should combine **action verbs + soft skills + hard skills + impact statements + impact metrics**, e.g. "Create and improve operations processes for user inquiries, solving 300+ customer inquiries weekly through CRM platforms including Zendesk, Confluence, and Jira."
- **Template form (Clean):** `Action verb + what you did + tool/method + result/scale (number)`.
- **Action + Task + Result** (ChatGPT Notes prompt #3) and **STAR** (12 Prompts #2) are equivalent framings.
- **When stuck, answer these questions:**
  - WHY did the company do the project? What was the hypothesis, and what was the desired outcome? This gives the impact statement and action words.
  - HOW did you work on it? How did you test the thesis, how did you build a baseline, and what software or tool did you use? This gives the soft skills, hard skills, and industry terms.
  - WHAT was the result? Was there a qualitative improvement, and above all a **quantitative** one? This gives the measurable and impact metrics.
- **Bloom's Taxonomy:** choose verbs near the top of the pyramid.
  - CREATE: design, assemble, construct, develop, formulate, author, investigate
  - EVALUATE: appraise, argue, defend, judge, select, support, critique, weigh
  - ANALYSE: differentiate, organise, relate, compare, contrast, distinguish, examine, experiment, test
  - APPLY (middle): execute, implement, solve, use, demonstrate, operate
  - Avoid the lower levels UNDERSTAND and REMEMBER (describe, discuss, explain, identify, list, define, repeat, state).
- Metric types to use: %, $, #, time saved, team size, users/accounts served, volume, before→after (e.g. "610ms to 380ms (38%)", "51% to 84%", "40 minutes down to 12"). For readers: "Numbers create credibility." Include revenue generated, costs reduced, time saved, and team growth percentage.
- Good examples (Alex Moreno): "Cut median API response 610ms to 380ms (38%) with PostgreSQL indexes and a Redis cache." / "Resolved 900+ help desk tickets across Windows and macOS at 4.8/5.0 satisfaction."

### 2.2 Weak vs strong verbs [Slides 24, 27, 28]
- **Never start with:** Involved in, Organized (weak as used there), Used, Worked (on), Working in/on, Responsible for, Duties include, Helped with, Was tasked with, Participated.
- **Prefer:** Achieved, Attained, Completed, Accelerated, Doubled, Reduced, Strengthened, Transformed, Pioneered, Expanded, Effected, Overcame, Mastered, Initiated, Led.
- **Show soft skills through verbs** instead of naming them. Words like "Teamwork" should never appear as bare claims (Slide 24).
  - Analytical: Analysed, Designed
  - Communication: Addressed, Advised, Arranged, Developed, Guided, Moderated, Resolved, Authored, Awarded
  - Examples: "Authored Data Engineering Articles on LinkedIn", "Facilitated workshops on technical skill development".

### 2.3 Action verb bank [Describe Your Experience with Action Verbs.png]
- **Achievement:** accelerated, accomplished, achieved, activated, attained, competed, earned, effected, elicited, executed, exercised, expanded, expedited, generated, improved, increased, insured, marketed, mastered, obtained, produced, reduced, reorganized, reproduced, restructured, simplified, sold, solicited, streamlined, succeeded, upgraded
- **Administrative:** arranged, channeled, charted, collated, collected, coordinated, dispensed, distributed, established, executed, implemented, installed, maintained, offered, ordered, outlined, performed, prepared, processed, provided, purchased, recorded, rendered, served, serviced, sourced, supported
- **Communication:** addressed, arbitrated, articulated, briefed, communicated, conducted, contacted, conveyed, corresponded, delivered, demonstrated, edited, entertained, interviewed, informed, lectured, mediated, negotiated, persuaded, presented, promoted, proposed, publicized, reported, represented, responded, suggested, translated, wrote
- **Creative:** authored, changed, conceived, constructed, created, developed, devised, drafted, established, formulated, founded, illustrated, influenced, introduced, invented, launched, originated, revamped, revised, staged, updated, visualized
- **Financial:** allocated, analyzed, appraised, audited, balanced, budgeted, calculated, compiled, computed, controlled, disbursed, estimated, figured, financed, forecasted, projected, reconciled, tabulated
- **Technical:** adapted, adjusted, applied, built, computed, constructed, designed, diagnosed, engineered, experimented, maintained, modified, operated, prescribed, programmed, proved, reinforced, repaired, resolved, restored, solved, specified, systematized, tested, united
- **Help/Teach:** advised, clarified, coached, collaborated, consulted, counseled, educated, explained, facilitated, guided, helped, instructed, modeled, participated, taught, trained, tutored
- **Lead/Manage:** acquired, administered, approved, assigned, chaired, contracted, controlled, decided, delegated, directed, enlisted, governed, handled, initiated, instilled, instituted, managed, motivated, presided, recruited, retained, reviewed, selected, shaped, supervised
- **Plan/Organize:** allocated, anticipated, arranged, catalogued, categorized, classified, collected, consolidated, convened, edited, eliminated, employed, gathered, grouped, monitored, organized, planned, regulated, scheduled, structured, summarized, targeted
- **Research/Analytical:** assessed, compared, critiqued, defined, derived, detected, determined, discovered, evaluated, examined, explored, found, inspected, interpreted, investigated, located, measured, observed, predicted, rated, recommended, researched, reviewed, searched, studied, surveyed, verified

Verb selection rules: don't repeat the same opening verb within a role, and try not to repeat it across the resume (Slide 24, "Repetition"). Match verb categories to the JD's emphasis (e.g., Lead/Manage verbs for leadership posts). "helped" and "participated" appear in the bank but are weak. Avoid them as openers.

---

## 3. ATS rules, recruiter screens, checklist, anti-patterns

### 3.1 ATS facts and rules [Slides 12–19, 22–32, 34–39]
- Context: ~~about 75% of resumes are never seen by a human~~ (**myth**: it traces to a 2012 sales pitch by the vendor Preptel, with no published method; see 8.1). 99% of large organizations use an ATS. Big companies get 50k–75k resumes a week. A posting averages 250 applications, and 4–6 of those applicants get interviews. Recruiters give a resume under 10 seconds (Slide 41) or about 7 seconds (the "10 reasons" graphic).
- The ATS scans, sorts, and ranks by **keywords**. Include the relevant keywords from the JD, but **don't overstuff** (Slides 15, 35: "Don't overdo it").
- Find recurring JD terms with a text-frequency pass (the deck suggests Online-Utility.org Text Analyzer).
- Formatting must be clear, and content must be split into distinct sections. Don't repeat content. Leave out irrelevant information.
- Pick the file type deliberately (PDF vs Word). Follow the post's instructions, and default to .docx for ATS portals and PDF for email.
- Keep contact details out of the header and footer.
- Include a **resume headline** (the title line). Keep it role-specific and keyword-rich (Notes "9 fixes" #3).
- No images, charts, or graphics. No sidebar. Use simple bullets and a clean design with a clear hierarchy.
- All the essential sections must be present (Education, Experience, Skills, etc.), with no empty sections.
- The **Profile Summary carries the highest ATS weight** and forms the first impression (Slide 34).
- The ATS scorer's five categories for improving from 38 to 100 (Slides 24–32):
  1. **IMPACT:** strong verbs instead of weak ones, quantified impact ("speed increased 4 times", "cost reduced 40%"), no repetition, and a focus on accomplishments over responsibilities.
  2. **BREVITY:** bullet count (12–18 in the core section), bullet length, and no filler words. To cut bullets, remove the less relevant ones first, then ones that duplicate a skill, then the oldest.
  3. **STYLE:** no buzzwords (e.g. "proven track record", "results-driven", "team player", "synergy", "robust", "leverage"). Keep bullets consistent. No personal pronouns (I, me, mine, ours). No passive voice.
  4. **SECTIONS:** improve the Summary with length, **metrics and numbers**, and years of experience (e.g. "Skilled Big Data Engineer with 4 years ... saving project costs by around 20%"). Keep punctuation consistent. The file name must contain the candidate's name.
  5. **SOFT SKILLS:** show core competencies (analytical, teamwork, communication, drive) through action verbs and achievements, not as labels.
- Checking tools: Resume Worded, Top Resume, Jobscan, Rezi, Enhancv, Kickresume. The review has two parts: a content and design critique, plus what the ATS was able to extract and which keywords the resume ranks for.
- Also leave out: objective statements, correspondence or full street address, family members, nationality, gender, DOB, marital status, and religion. Education should list graduation and post-graduation only (no high school). Group technical skills when there are many (e.g. Programming Languages, Backend Frameworks, Web Development, Databases, Big Data Frameworks, Dashboarding Tools). Don't spend much space explaining projects in detail inside Work Experience. Don't leave out an Achievements section when the candidate has real achievements.
- Location: give city and state or country only, optionally adding "(willing to relocate)". **Always include the LinkedIn URL.**

### 3.2 RARe rules [Slides 40–43]
- **Readability:** make the resume scannable. Ease up on margins, avoid walls of bullet text, use 11 pt or larger, keep formatting simple and consistent, and don't cram to hit one page (2 pages is fine when justified). Use different font styles for headings and bullets.
- **Applicability:** page 1, especially its top half, is prime real estate, so put the most impactful material there. Lead with experience if the candidate has it. Education goes at the end of page 1 or after experience. List no coursework when the candidate has matching experience. Keep the summary under 5 bullets or lines, with 3 being best. Skills may come before experience for tool-heavy work. Don't claim soft skills like "Excellent team player". Drop the objective. Advanced option: sub-theme labels inside experience.
- **Remarkability:** use the XYZ formula, and don't hide achievements behind jargon ("don't showcase a diamond as an uncut rock").

### 3.3 10 reasons recruiters skip resumes in the first 7 seconds [jpg]
1. **No measurable results.** Show proof of impact with specific data, e.g. "Improved retention by 18% with 150+ customer accounts."
2. **Generic professional summary.** Avoid empty phrases like "Results-driven professional seeking new opportunities". Say who the candidate is and the value they bring.
3. **Missing keywords.** Mirror the JD's terms, e.g. use "Project Management" rather than "Coordinated initiatives".
4. **Responsibilities over accomplishments.** Recruiters already know the duties. Show what the candidate achieved or improved.
5. **Walls of text.** Use bullets, white space, and scannable formatting.
6. **No metrics.** Include revenue, costs reduced, time saved, and team growth %.
7. **Unclear job target.** The resume must make the target role obvious at once, which is what the headline is for.
8. **The most important information is buried.** Put the best achievements front and center.
9. **Poor formatting and typos.** Proofread grammar, spelling, and consistency.
10. **Irrelevant information.** Keep only skills, experience, and accomplishments relevant to the target role. Cut long, rambling content.

### 3.4 "9 resume fixes under 5 minutes" [Notes.docx image]
Remove "Responsible for" · Add numbers to results · Rewrite the headline with role-specific keywords · Open with the single strongest achievement · Mirror JD keywords · Replace the career objective with a concise summary · Fix formatting and spacing (consistent fonts, spacing, bullet alignment) · Rename the file `FirstName_LastName_Role.pdf` (not `Resume_Final_v8.pdf`) · Add a customized LinkedIn URL.

### 3.5 Resume checklist [Resume Checklist.pdf, Codebasics]
**Format**
- [ ] The template is simple and ATS-friendly
- [ ] Font size is 10–12 pt
- [ ] 1 page (2 only if justified)
- [ ] Enough white space
- [ ] Bold and italics for highlighting, no underlining
- [ ] Dates and formats are consistent (MMM YYYY – MMM YYYY)
- [ ] Section order is prioritized for relevance
- [ ] Section headings are clear and descriptive
- [ ] The file is named Firstname_Lastname_Position

**Section sequence (freshers)**
- [ ] Personal Information → Skills → Education → Projects → Internships → Activities → Certifications

**Personal demographics**
- [ ] Full name, phone, email, LinkedIn, Portfolio are included. Age and DOB are omitted
- [ ] Address is limited to city or state
- [ ] Only professional social links
- [ ] Every hyperlink has been tested

**Summary / Objective**
- [ ] The summary highlights unique value in simple language
- [ ] The summary has been proofread for clarity and an inviting tone

**Skills**
- [ ] Skills are categorized and matched to the job requirements
- [ ] Soft skills are shown through achievements in the experience section

**Experience (internship)**
- [ ] Titles, companies, and dates are in reverse-chronological order
- [ ] Bullets start with action verbs and are relevant and concise
- [ ] Achievements are quantified with metrics
- [ ] Tools and software used are named
- [ ] Formatting is consistent across the section
- [ ] (If there are no internships, projects serve as practical experience)

**Projects**
- [ ] Descriptions are concise with quantifiable outcomes
- [ ] There is a balance of academic and personal projects (freshers)
- [ ] Links to work samples or visualizations where relevant

**Achievements**
- [ ] Relevant awards are listed with their impact, aligned to the role

**Certifications**
- [ ] Each has title, issuer, and completion date
- [ ] Impactful and recent ones come first

**Education**
- [ ] Freshers: degree, institution, graduation date, relevant projects, GPA
- [ ] Experienced: the highest degree is prioritized

**Final checks**
- [ ] Religion and marital status are omitted
- [ ] Grammar has been checked and the resume fully proofread
- [ ] The ATS score has been checked (Resume Worded)

### 3.6 Resume Bingo: 12 teardown anti-patterns [Resume Bingo PDF]
The PDF shows all 12 on the Devon Marsh demo resume ("genuinely beautiful", and it fails):
1. A photo
2. Star-rating skills
3. "Responsible for…"
4. An objective paragraph
5. Date of birth
6. Two columns
7. Underscore email (`devonmarsh_cs@email.com`)
8. Unclaimed LinkedIn tail (`linkedin.com/in/devon-marsh-b82a51937`)
9. "Team player"
10. "Interests: travelling"
11. Street address
12. "References on request"

### 3.7 Don'ts learned from Demo_BadResume_DevonMarsh.docx
Layout is built from two 1×2 tables (two columns). Margins are 0" top and 0.4" elsewhere. It mixes fonts (Cambria, Calibri, Arial) and sizes from 7 to 26 pt, with body text at 7–9.5 pt. It runs to 2 pages for a student.
- Don't use a photo or a "[PHOTO] insert headshot" placeholder.
- Don't use a two-column or table layout, or a sidebar CONTACT/PERSONAL/SKILLS column. The PDF text extraction of this resume is scrambled word by word, which is exactly how an ATS garbles it.
- Don't use zero or tiny margins, fonts under 10 pt, or mixed font families.
- Don't use a headline of vague labels: "Computer Science Student | Aspiring IT Professional | Team Player". Use a target job title with a specialty.
- Don't put a line like "Authorized to work in the United States • Available immediately" at the top. It wastes prime space unless the post requires it.
- Don't give a full street address or apartment number. Use city and state.
- Don't use an underscore or oddly handled email. Don't use an auto-generated LinkedIn slug.
- Don't include a PERSONAL section (DOB, marital status, nationality, driving licence).
- Don't rate skills with stars or mix soft skills ("Problem Solving", "Communication") into technical skills. Don't misspell tech names: "Java Script" → JavaScript, "MySql" → MySQL, "Github" → GitHub, "CompTia" → CompTIA.
- Don't list generic LANGUAGES or INTERESTS ("Gaming, hiking, ... travelling") unless the job needs them.
- Don't write a CAREER OBJECTIVE paragraph full of clichés (highly motivated, detail-oriented, passion for technology, work well under pressure, forward-thinking, leverage, add value) or in first person.
- Don't use a CORE COMPETENCIES grid of unproven soft skills (✔ Team Collaboration, ✔ Fast Learner...).
- Don't write bullets that begin "Responsible for", "Helped with", or "Was tasked with". Don't use first person ("which gave me valuable hands-on experience", "I maintain"), asides ("— a great learning experience —"), or buzzwords ("Spearheaded a synergy", "robust", "seamless", "leveraged").
- Don't mix tenses inside a past role ("I train new team members" under a role that has ended).
- Don't mix date formats (`September 2024 – Present` vs `06/2023 – 08/2024`) or location formats (`Cedar Hollow, Ohio` vs `Cedar Hollow, OH`).
- Don't write bullets with no numbers. None of Devon's bullets are quantified.
- Don't write project descriptions without an outcome or metric ("utilising modern web technologies and industry best practices").
- Don't mix British and American spelling ("organisation", "utilising", "licence", "travelling") in a US resume.
- Don't show a weak GPA (2.9) unless it's required. The common rule is to omit it below about 3.0. Don't list introductory coursework.
- Don't pad certifications and achievements (participation certificates, "Dean's List — one semester", club membership, an "In Progress" cert with no expected date).
- Don't write an ADDITIONAL INFORMATION paragraph (willing to relocate anywhere, open to full or part time, "hard working, punctual") or add "References available upon request".
- Don't let the resume run to 2 pages as a student.

---

## 4. Prompts reframed as tailoring-procedure steps
[ChatGPT Prompts.docx; 12 Resume Prompts PDF (Heather Maietta); "10 Prompts to Land Your Dream Job" in Notes.docx; the context-interview prompt in Notes.docx]

| Step | Purpose | Distilled instruction (from source prompt) |
|---|---|---|
| A. Gather context | Avoid guessing | "Review all context, brainstorm what info you'd need, then interview me: max 10 questions, **one at a time**, adaptive, and the last question asks what we missed. Then produce [output]." Use this to fill missing metrics and scope. |
| B. Decode JD | Blueprint | "Act as a recruiter. Extract key skills, responsibilities, ATS keywords, and standout traits **in a table**." Identify the top 8–10 skills and keywords. |
| C. Role-fit matrix | Gap analysis | "Compare background to JD: strengths, gaps, CV focus, cover-letter points, interview stories." Know the gaps before the recruiter does. |
| D. Map bullets → keywords | Alignment | "Highlight which current bullets already align. Mark quantifiable achievements with `*` where metrics could be added." |
| E. Tailor resume | Core rewrite | "Rewrite for this role **without adding false information**. Improve summary, bullets, and skills using ATS keywords from the JD. Provide (1) the revised version and (2) a short **rationale for each change**." |
| F. Rewrite bullets | Impact | "Use action + task + result (or STAR). Strong verbs. **One line each** (superseded: XYZ, 1–2 lines, see section 11). Quantify where realistic. If there is no metric, insert `[ADD METRIC]` or suggest 1–2 credible metric options (%, $, #, time). Output revised bullets + suggested metrics." |
| G. Skills and accomplishments from duties | For thin histories | "From title/industry/duties list 8–10 resume-ready bullets. Don't invent. If data is missing, suggest how it could be measured." |
| H. Summary | Top-of-page | Pick a variant: <100 words with 3–5 JD keywords and no clichés ("results-driven", "team player"). Or <500 characters with years + strengths + ≥1 metric + 2–3 industry keywords. Or 3 sentences covering breadth / specialization / impact. Or executive: years + metrics (team size, revenue, cost savings) + identity ("Senior X Leader with 15+ years in Y"). A LinkedIn variant is optional. For Clean: 2–4 sentences, noun-phrase opener. |
| I. Emphasis lenses (as the JD dictates) | Angle | Leadership, collaboration, problem-solving, innovation/creativity, international/cross-cultural, transferable skills for a pivot (identify 8–10 transferable skills and note the gaps), tone calibration (leadership tone = decision authority, strategic scope, measurable outcomes). |
| J. ATS alignment check | Keywords | "Compare CV with JD: missing keywords, weak areas, ATS issues, keyword density. Suggest terms to add or emphasize. Rewrite the summary for alignment." |
| K. Proof and optimize | Polish | "Proofread for clarity and flow. Replace passive voice. Remove redundancy and filler. Check formatting consistency and section flow. Find 2–3 places to quantify. Output as table: `Section \| Issue \| Suggested Improvement \| Rationale`." |
| L. Visual check | Layout | "Recommend improvements to layout and formatting for readability." |
| M. Recruiter verdict | QA | "Review CV (+ cover letter) for this role and give a verdict of **shortlist / maybe / reject**, plus strengths, weaknesses, and quick fixes." |
| N. Cover letter and pack | Extras | Tailored cover letter matching achievements to company needs. Full pack: CV summary, cover letter, 15 interview questions (technical/behavioral/culture, with what a strong answer includes), 8 STAR stories (leadership, problem-solving, conflict, failure, achievement), questions for the interviewer, recruiter DM, follow-up email, **using only real experience**. |
| (Objective) | Avoid by default | ChatGPT Prompts includes "craft an objective statement", but the deck, the Bingo, the 10 Reasons, and the 9 Fixes all say to drop objectives. Use a summary instead. |

---

## 5. Notes.docx and video link


Notes.docx contains saved LinkedIn posts. The resume-relevant items:
- The "10 Prompts to Land Your Dream Job" (image + text) are folded into section 4.
- "9 Resume Fixes" (image) is in 3.4.
- The context-interview prompt is step A in section 4.
- The "Claude job-search system" post: set up a Project with the resume, target role, and salary. Paste a job post and have Claude rewrite the resume to match it, output as a clean PDF/DOCX. Check ATS keywords before submitting. Prep interview questions from the JD and resume. Draft offer responses in three tones (soft, balanced, aggressive). Send 20 good applications rather than 80 generic ones. Wellfound shows salary upfront, and FlexJobs vets its listings.
- Applica's free ATS readiness scan: https://lnkd.in/g-_BGRi4

Not resume-specific but recorded:
- Personal-brand plan: fix the LinkedIn profile (headline = who you help + how + proof; About section in bullets ending with a CTA; lead magnets in Featured). Find a niche ("I help [who] solve [problem] so they can [result]"). Plan a content mix. Spend about 60 minutes a day networking.
- Cold-email method: find the hiring manager (Apollo.io, Hunter.io), research them, personalize, lead with value, make one specific ask, give an easy CTA, keep it short, and send Tue–Thu 10–11am in their timezone.
- Long job-site lists: LinkedIn, Indeed, Wellfound, Glassdoor, remote boards, Jobscan/ResumeWorded/Rezi/Enhancv/Kickresume, Levels.fyi, and others.
- An animated "How to Use Claude for Job Hunting" GIF whose first frame is an empty table.

Speaker Note .docx, "Hack the Big Six Skills™ + reverse engineering":
1. Save 2–3 target job posts (posts get taken down).
2. Find the **4–6 skills mentioned most often**.
3. Rank them: skills near the top of a JD are prioritized.
4. Compare them with the candidate's skills to find gaps. Tailor authentically, without copying phrases wholesale.
5. Build the resume around those skills and show achievements for each.
6. Revisit the analysis regularly.

---

## 6. Cover letter template structure [Cover Letter Template.docx]
Format: Times New Roman 11.5 pt, 1" margins, single-spaced, blank lines between blocks, left-aligned. The body uses a 4×3 table (bold theme label | spacer | paragraph). For an ATS-safe version, render these as bold run-in headings instead of a table.
1. `Date`
2. Recipient block: Company, Department, Street, City ST ZIP
3. `Dear Hiring Manager,` (use the name if known)
4. **Hook paragraph** (2–3 sentences): a point of view on the field ("X isn't just about Y. It's about Z."), then the candidate's approach, then excitement to bring it to **[Company]**.
5. **Bridge sentence** ending in a colon: "I've applied this approach across …, driving measurable results:"
6. **3–4 themed proof blocks**, each with a short bold label that mirrors a JD requirement (e.g. "Digital Marketing Expertise", "Email Performance", "Traffic Growth", "Creative + Data-Driven"). Each block is 2–3 sentences: years or scope, a named employer, a specific action, and a **metric** (51% open rate, +19% open rates via A/B testing, +32% web traffic).
7. **Close:** "I would be thrilled to bring [strengths] to [Company], helping [company goal]. Thank you for your time and consideration; I look forward to discussing how I can contribute."
8. `Sincerely,` + blank line + full name.
Rules: tailor it to the company's needs, use only real achievements, and keep it to one page.

---


## 7. Tailoring procedure (master resume + job post → tailored resume)

**Inputs:** the master resume (`resume/master.tex`), the pack's fact files, the job post (saved in full), and the candidate's constraints (location, work authorization, links).
**Output:** a 1-page PDF built from `resume/master.tex`, saved in `jobs/<company-role>/` as `Firstname_Lastname_Resume_<Company>_<Role>.tex/.pdf`, plus a `changes.md` change log.

1. **Save and parse the JD.** Record the company, exact job title, level, location, must-haves vs nice-to-haves, and responsibilities. Save the post in the job folder (posts get taken down).
2. **Extract keywords (see 8.3).** Build a table of each keyword or skill with its frequency, its position in the JD (higher = more important), and its type (hard skill / tool / domain / soft skill / certification). Pick the **top 4–6 priority skills** and a wider list of **8–15 ATS keywords**. Keep the JD's exact spelling ("CI/CD", "PostgreSQL").
3. **Fit matrix.** For each priority skill, record the evidence from the pack, its strength (strong / partial / none), and the chosen bullet. List the gaps. Never fill a gap with invented content. Reframe with transferable skills or leave it for the cover letter and interview. If a metric or context is missing, ask the candidate (one question at a time) or use `[ADD METRIC]`.
4. **Choose section order.** See section 12. Students and new grads lead with Education; with more than 2 years of experience, Experience leads.
5. **Headline (optional).** `<JD job title>  |  <specialty matching the JD>  |  <top 2–3 JD tools the candidate has>`.
6. **Select and order content.** Keep the roles and projects that best prove the priority skills. Within each role, order bullets by relevance to the JD. Put the strongest achievement in the top half of the page. Drop irrelevant or old bullets first. Target **10–16 bullets** in total (section 11.3).
7. **Rewrite each bullet** using XYZ (section 11):
   - Open with a strong verb (present tense for the current role's ongoing work), and don't repeat openers.
   - Include one or more JD keywords where true, naming the tool or method.
   - Include a number (%, $, #, time, scale, before→after) that a fact file backs.
   - Keep it to **1–2 full lines**, ending consistently (period or no period).
   - Never start with Responsible for, Helped, Worked on, Involved in, Used, or Was tasked with. No pronouns, passive voice or buzzwords.
8. **Skills section.** 3–4 categories named for the JD's domains. JD-matching skills first, spelled exactly as in the JD. Only real skills. No ratings or bars.
9. **Summary (optional, write last).** 2–4 sentences or under 100 words. Noun-phrase opener, 2–3 JD tools or domains, one quantified result. No "I", no clichés.
10. **Education and certifications.** One date format. GPA only if it helps (≥ 3.0, or ≥ 3.5 for students) or is requested. Coursework only if experience is thin and the courses match the JD. In-progress items show an expected date.
11. **Header hygiene.** Name; phone • email • custom LinkedIn • GitHub/portfolio if relevant. City, ST is optional. No street address, DOB, photo, or "References available upon request".
12. **Keyword coverage check (8.6).** Every required keyword the candidate truly has appears in Skills **and** in a bullet. Record real gaps in `changes.md`; never add them.
13. **Format and length check.** Exactly 1 page (early career), body font ≥ 10 pt (the LaTeX template uses 10–11 pt; don't shrink it to fit, cut words instead). One date format everywhere. No one-word second lines.
14. **QA pass.** Run the checklist (3.5), the Bingo 12 (3.6), the bad-resume don'ts (3.7), and the 10 skip reasons (3.3). Check tech-name spelling (JavaScript, PostgreSQL, GitHub). Check that the PDF text copy-pastes cleanly. Then give a recruiter-style verdict (shortlist / maybe / reject) with fixes, and iterate.
15. **Deliver.** Write `changes.md`: each change and its reason, the remaining gaps, and any `[ADD METRIC]` items to confirm. Optionally draft a cover letter (section 6).

---

## 8. Keyword and ATS scoring rules

Added after research on how ATS products and match-rate tools actually score resumes. A common failure: a resume scores low not because skills are missing, but because real work is described in the candidate's own words instead of the JD's. **Where this conflicts with sections 1–7, this section wins.**

### 8.1 How screening actually works (so we optimize the right thing)
- Few ATS reject resumes by themselves. The widely used automatic rejection is the **knockout questions** on the application form (graduation date, work authorization, location, degree), so answer those accurately. Taleo can auto-reject too, if the employer sets up workflow rules.
- Two things decide whether a resume gets seen:
  1. **Recruiter search and filters.** 99.7% of recruiters use keyword filters, filtering by skills (76%), education (60%), job title (55%), certifications (51%), years (44%) and location (43%) [Jobscan recruiter survey]. This search is often **exact-string**: Taleo search for "project manager" misses "project management", and Lever stems words but **does not expand acronyms** ("B.S." ≠ "Bachelor of Science").
  2. **AI match ranking.** Workday HiredScore (A–D), Greenhouse Talent Matching, iCIMS Role Fit, SmartRecruiters (1–5 stars), Eightfold (0–5) and Ashby (an LLM that checks each criterion and **cites the resume line** as evidence). These are semantic: they map synonyms and reward **evidence in context**.
- **So we write for both at once:** the JD's exact words, each backed by a bullet that proves it.
- Myths to ignore: "75% of resumes are auto-rejected" (Preptel, 2012), "ATS rejects PDFs", "more repetitions always rank higher".

### 8.2 The biggest lever: translate true work into the JD's words
Before writing bullets, map each JD term to the evidence and **use the JD's term in the bullet**. Examples:

| JD term | Evidence the candidate has | Written in own words (no match) | Write it as |
|---|---|---|---|
| performance optimization | made a slow page load in 0.6 s | "made the page faster" | "**Optimized performance** by caching…, cutting load time to 0.6 s" |
| containerization | services run with Docker Compose | "shipped as Docker services" | "**containerized** with Docker Compose" |
| automated testing | 120 pytest tests in CI | "wrote tests" | "**automated testing** (pytest) in CI/CD" |
| relational / NoSQL databases | PostgreSQL, MongoDB | product names only | Skills: "PostgreSQL (relational), MongoDB (NoSQL)" |
| Bachelor's degree | B.S. | "Computer Science, B.S." | "**Bachelor of Science** in Computer Science" |
| LLMs | OpenAI API work | "LLM" only | "large language models (**LLMs**)" once, then "LLM" |

Rule: a term goes in only if a fact file backs it. Rewording is allowed; inventing is not.

### 8.3 Extracting keywords
1. **Job title**, exactly as posted.
2. **Hard skills, tools, languages, frameworks, platforms, methodologies** and certifications. Count how often the JD uses each; frequent terms weigh more.
3. Mark each **required / preferred / soft**. Required outweighs preferred. Soft skills weigh least.
4. **Degree wording** and graduation requirement (education is the second most-filtered field).
5. List accepted surface forms (plural, acronym, long form). Mark true gaps as "don't have" and unclear ones as "ask the candidate".
6. Keep the JD's exact spelling: "Node.js", "REST APIs", "CI/CD", "PostgreSQL".
7. **Save the list as `keywords.json` in the job folder** (the ATS score in 8.6 reads it):
   ```json
   [{"term": "PostgreSQL", "also": ["Postgres"], "type": "required", "have": true},
    {"term": "Kafka", "type": "preferred", "have": false},
    {"term": "Agile", "type": "soft", "have": "ask"}]
   ```
   `type` is required / preferred / soft. `have` is true only when a fact file backs it; false for real gaps; "ask" until the candidate answers.

### 8.4 Placement rules (checkable)
1. If there's a headline, it holds the JD's exact job title. Never change a past employer's official title.
2. Every **required** keyword the candidate has appears **word-for-word** at least once.
3. Priority keywords appear in **Technical Skills and in at least one bullet**. A skills-list-only hit is weak for AI rankers and humans.
4. **Acronyms: write both forms once**, e.g. "large language models (LLMs)", "Continuous Integration/Continuous Delivery (CI/CD)". Then use the short form.
5. Cover **all required before preferred**, then soft skills, and only where a bullet shows them ("reviewed pull requests" shows code review).
6. Prefer the JD's exact phrase over a synonym.
7. **No stuffing:** no hidden or white text, and no keyword lists outside Skills. 1–3 uses per keyword is typical.
8. Each bullet with a keyword follows action + keyword + result, so AI rankers that cite evidence find it.
9. Each project's tech line lists the JD's stack terms the project truly used.
10. **Students:** Education sits at the top, with the degree spelled out and `Expected Mon YYYY`. A `Relevant Coursework:` line is a legitimate place for JD terms (Data Structures, Algorithms, Operating Systems, Databases), but **only courses actually taken**. Add GPA if ≥ 3.5.

### 8.5 Format rules that affect parsing
- **Section headings: standard names only.** EDUCATION, TECHNICAL SKILLS, EXPERIENCE (or PROFESSIONAL EXPERIENCE), PROJECTS, LEADERSHIP EXPERIENCE, VOLUNTEER EXPERIENCE, CERTIFICATIONS, AWARDS, SUMMARY. No custom headings like "AI & AGENT EXPERIENCE". Combined headings ("LEADERSHIP & VOLUNTEERING") may be filed as "other".
- **Dates:** one format everywhere (e.g. `Jul 2026 – Aug 2026`, `Present`, `Expected Dec 2027`). Don't mix `Jul.` with `December`.
- **Font:** body ≥ 10 pt. Cut words to fit instead of shrinking.
- **Every role has a location** (City, ST or "Remote").
- **File type:** a text-selectable PDF is fine for most portals. Send DOCX when the portal asks for Word.
- **Copy-paste test:** extract the PDF text (`pdftotext file.pdf -`). Check reading order, no dropped ligatures (fi/fl/ff), no garbage glyphs or broken digits.
- Tables for layout, columns, text boxes, header/footer content and icons stay banned (section 0).

### 8.6 Keyword coverage check
- Run the ATS score: `.venv/bin/python evals/run.py --audit`. It reads each job's `keywords.json` and scores the PDF: required ×3, preferred ×1.5, soft ×0.5; full credit in a bullet or summary, 75% if only in Skills. Gaps and "ask" items don't count. It also lists MISSING and skills-only keywords, and fails the resume on numbers not in the pack or banned phrases (`evals/traps.json`).
- **Target about 75–85% coverage** of the keywords the candidate truly has. Jobscan, SkillSyncer, Resume Worded and Teal all put the sweet spot around 80%. Don't push to 100% with padding.
- Fix in this order: required MISSING → required skills-only → preferred MISSING → headings, dates and font.
- Record the before/after score in `changes.md`. Optionally cross-check with Jobscan or Resume Worded.

Sources: Jobscan (ATS guides, match-rate target, recruiter survey), Greenhouse Talent Matching FAQ, Workday HiredScore docs, Ashby AI-assisted review docs, SmartRecruiters, Eightfold engineering blog, Tech Interview Handbook, Enhancv recruiter interviews (2025), HBS "Hidden Workers" (2021).

---

## 9. Run checklist (one application)

Work in `jobs/<company>-<role-slug>/`. Every run produces the same files.

| # | Do | Output |
|---|---|---|
| 1 | Save the post in full: company, title, level, location, required vs preferred, knockout questions if visible | `job-post.md` (or .html) |
| 2 | Read the pack: `profile.md`, the relevant experience/project files (Owner answers win), `resume/master.tex`. Mark any claim with no source as unverified | notes |
| 3 | Extract keywords per 8.3 (have / don't have / ask) | `keywords.json` |
| 4 | Ask the candidate about every "ask" keyword and unverified claim that matters for this post, one question at a time. Save answers in the matching file's "Owner answers" | pack updated |
| 5 | Map each keyword to evidence in the JD's words (8.2); choose order and headings (12, 8.5) | fit matrix |
| 6 | Copy `resume/master.tex` into the job folder and edit it: skills, bullets, summary last | `.tex` |
| 7 | Build (`tectonic file.tex`), confirm 1 page. If it overflows, cut words; don't shrink the font | `.pdf` |
| 8 | Check repetition, spelling and consistency (section 10), then run the ATS score (8.6) until it passes at 75–85% | score in `changes.md` |
| 9 | QA pass (step 14 of section 7), the **13.6 content checklist**, and a recruiter verdict | |
| 10 | Write the change log: each change with its reason, real gaps, `[ADD METRIC]` items, unverified claims used or left out | `changes.md` |

**Stop conditions:**
- Never raise coverage by adding a skill the candidate doesn't have, a claim they haven't confirmed, or anything they say isn't real. Ship the lower score and list the gaps.
- If a required keyword is a true gap, say so in the change log. It's material for the cover letter and interview, not the resume.

---

## 10. Preventing repetition, and spelling & consistency

Recruiters skim in seconds, so a repeated verb or a misspelled tool name reads as careless. Some ATS search is exact-string: "Postgres" doesn't match "PostgreSQL". Check these by reading the final text once, top to bottom.

### 10.1 Repetition rules
1. **Every bullet opens with a different verb, across the whole resume.** Verb families count as one: Built / Rebuilt, Designed / Redesigned, Led / Lead.
2. **Pick openers by what the bullet proves**, using the section 2.3 bank:
   - built something → Engineered, Implemented, Developed, Constructed, Programmed
   - designed a system → Architected, Modeled, Specified
   - made it faster or cheaper → Reduced, Accelerated, Streamlined, Cut
   - made it correct or safe → Verified, Secured, Hardened, Enforced, Validated
   - measured something → Benchmarked, Evaluated, Measured, Profiled
   - moved something → Migrated, Ported, Consolidated
   - removed toil → Automated
   - led people → Led, Mentored, Coordinated
   - published or wrote → Published, Authored, Documented
3. **No content word in 3+ bullets** (e.g. "data", "pipeline"). Tool names are exempt, because repeating a real skill in context helps ATS.
4. **No repeated phrase of 3+ words** across bullets.
5. **One fact, one place.** A metric appears in one bullet only. The summary may restate the single strongest one.
6. **Don't repeat a section's context in its bullets.** If the role line says "Acme Corp", the bullets don't say "at Acme Corp". If the project name says "Chrome extension", the bullet doesn't open with "Built a Chrome extension".
7. **Headline, summary, and first bullet say different things.**
8. **Skills list:** each tool appears once, in one category.

### 10.2 Spelling rules
1. **Tool names use the vendor's official spelling and case.** JavaScript, TypeScript, Node.js, Next.js, React, GitHub, GitLab, PostgreSQL, MySQL, MongoDB, SQLite, FastAPI, OpenAI, LangChain, Docker Compose, Kubernetes, pytest, Tailwind CSS, TensorFlow, PyTorch, NumPy, GraphQL, macOS, CI/CD, REST API.
2. **When the JD spells a tool differently** (e.g. "Postgres"), use the official name in Skills and the JD's form once in a bullet, or write "PostgreSQL (Postgres)".
3. **US spelling throughout:** optimize, organization, analyze, modeling, behavior, center, program.
4. **Plain words:** email (not e-mail), website, front end (noun) / front-end (adjective), open source (noun) / open-source (adjective).
5. **Proofread names:** company, school and product names, and the candidate's own name in both the file name and the header.

### 10.3 Consistency rules
Pick one form per item and use it throughout the document.

| Item | House style |
|---|---|
| Dates | one format, e.g. `Mon YYYY – Mon YYYY`; `Present`; `Expected Mon YYYY` |
| Ranges | en dash `–` (`2–3 hours`). No spaced hyphen ` - ` |
| Bullet endings | every bullet ends with a period, or none does |
| Numbers | digits for all counts (`3-person`); thousands commas (`5,100+`); `%` with no space; multipliers as `7x` |
| Units | pick one: `minutes` or `min`, and keep it |
| Abbreviations | pick one: `pull requests` or `PRs`. Spell out an acronym on first use when the JD uses the long form |
| Lists | Oxford comma always |
| Tense | current role's ongoing work in present tense; finished work and past roles in past tense |
| Voice | active, no pronouns (I, me, my, we, our) |
| Locations | `City, ST` for the US, `City, Country` abroad, or `Remote`. Every role has one |
| Role lines | same order for every entry |
| Skill lines | `Category: item, item, item`, no trailing period |
| Capitalization | Title Case for titles and project names; sentence case in bullets; ALL CAPS or small-caps section headings |

---

## 11. Bullet structure and length: the Google XYZ method

**This section overrides every earlier "one line" or "~100 characters" rule.** It governs form; section 13 governs content. One-line caps cut bullets down to a verb and a noun, losing the Y (the measure) and the Z (the method).

### 11.1 The formula
> **Accomplished [X] as measured by [Y], by doing [Z].** (Laszlo Bock, Google)

| Part | Question it answers | What it looks like | Missing it reads as |
|---|---|---|---|
| **X**, the accomplishment | What changed because of the candidate? | strong verb + outcome: "Cut report prep time…", "Shipped a booking app…" | a duty ("Worked on the backend") |
| **Y**, the measure | How big or how good? | %, #, time, $, scale, before→after: "from 3 hours to 10 minutes", "for 200+ users" | an unproven claim |
| **Z**, the method | How, and with what? | tools, techniques and decisions, in the JD's words: "by automating the export in Python and Airflow" | a result with no evidence of skill (and no ATS keywords) |

**Z is where the keywords live** (section 8). Naming the tool in the "by doing" clause is keyword-in-context, which AI rankers credit and a bare Skills list doesn't get.

### 11.2 Allowed shapes (vary them)
1. **X + Y + Z:** "Cut weekly report prep from 3 hours to 10 minutes by automating data pulls in Python and scheduling them with Airflow."
2. **X + Z, then Y:** "Built a FastAPI service that queries 5 internal APIs concurrently and streams results to the UI, cutting page load from 8 s to 1.5 s."
3. **Y-led, for the strongest number:** "Reached 98% test coverage on the payments module by adding 120 pytest tests and a CI gate."
4. **Scope as Y when there is no outcome metric:** count what was built, served or covered (19 tables, 12 services, 50 tasks). If nothing countable exists, write `[ADD METRIC]` and ask. Never invent a number.

### 11.3 Length rules
- **1–2 lines.** At 10 pt on a ~7.5" text width that's about 125 characters per line; a full XYZ bullet usually runs 180–250 characters.
- **Never 3 lines.** Split it or cut Z down to the tools the JD cares about.
- **No widows:** the second line should be at least ~40% full. If it holds 1–3 words, cut words or add a relevant detail.
- **Allocate length by relevance:** the most relevant role gets 3–4 bullets, mostly 2 lines; older roles 1–2; projects 1–2; leadership 1 line each.
- **Keep the page at 1.** At 10 pt, one page holds about 11–14 two-line bullets plus a few one-liners, so total bullets are **10–16**. Drop the least relevant entry before shrinking bullets back to X only.

### 11.4 Per-bullet checklist
- [ ] **X:** unique strong verb (10.1), states an outcome, not a duty.
- [ ] **Y:** at least one number or concrete scale that a fact file backs.
- [ ] **Z:** names the method and 1–3 tools, in JD spellings where true.
- [ ] 1–2 lines, no widow, consistent ending.
- [ ] Doesn't repeat a fact, number or phrase used elsewhere (10.1).

### 11.5 Before → after
| Before | After (XYZ) |
|---|---|
| "Worked on dashboards for the sales team." (duty, no Y or Z) | "Built 6 Tableau dashboards on Snowflake data for a 40-person sales team, replacing a weekly manual Excel report." |
| "Developed REST APIs using Flask." (tool only) | "Developed 8 Flask REST APIs for the mobile app's checkout flow, cutting median response time from 900 ms to 300 ms with query caching." |

---

## 12. Layout and section order (default)

The pack's LaTeX template (`resume/resume-template.tex`, Jake's Resume style) is the default for every tailored version. **Ask the candidate once which order they prefer and record it in CLAUDE.md.**

### 12.1 Section order
- **Students and early career (under ~2 years):** EDUCATION → EXPERIENCE → PROJECTS → (LEADERSHIP) → TECHNICAL SKILLS, or move TECHNICAL SKILLS right after EDUCATION for tool-heavy roles.
- **2+ years of experience:** EXPERIENCE → PROJECTS → EDUCATION → SKILLS, or fold projects into experience.
- Leadership is optional; cut it first when space is tight unless the JD values it.

### 12.2 Entry layout (in the template)
- **Experience:** line 1 is **Title** (bold) + dates; line 2 is *Organization* (italic) + location. Keep the same order for every entry.
- **Projects:** one line: **Name**  |  *tech stack* + dates. Keep it from wrapping: short name, 4–6 JD-relevant tools.
- **Education:** school + location, then degree + GPA + expected date, then Relevant Coursework if used.

### 12.3 Bold key numbers (skim aid)
- Bold 1–2 key numbers or phrases per bullet with `\textbf{…}`.
- **Bold only verified numbers.** Owner estimates and unverified claims stay plain.
- Never bold whole sentences or tool names.

---

## 13. What a bullet must say: project vs. experience content

Sections 2 and 11 govern a bullet's **form**. This section governs its **content**: what a reader must learn from it. **Where it conflicts with earlier sections, this section wins.**

Sources: Tech Interview Handbook (techinterviewhandbook.org/resume); SWE Resume (sweresume.app); Laszlo Bock's XYZ post (LinkedIn, 2014); Gayle McDowell, "Great resumes for software engineers"; MIT CAPD resume toolkit (PAR); Harvard FAS career services; Yale OCS, "Writing impactful resume bullets"; Resume Worded; Gergely Orosz, *The Tech Resume Inside Out* (via reviews).

### 13.1 The legibility test (both kinds)
After one read, a **non-engineer recruiter** must be able to say (a) what was built or changed, (b) for whom or why, and (c) why it mattered. [MIT PAR; SWE Resume]
- No internal codenames or unexplained product names. If one is needed, the same bullet or the entry line must say what it is.
- Spell out an acronym on first use unless it's a universal tech term (API, SQL, CI/CD).

### 13.2 Project bullets
A project has no employer name to give it context, so the entry has to supply it.
1. **The first bullet defines the project:** what it does, for whom, and the problem it solves, in plain words, **before any metric**. Pattern: `[Verb] a/an [what it is] that [does what] for [whom], [instead of / cutting …] by [how/stack].`
   - Good: "Shipped a Chrome extension that lets students compare course sections side by side in one click instead of opening 4 tabs…"
   - Bad: "Secured the OAuth flow of a Chrome extension (5.0-star rating)…" — a technical detail that opens a project the reader hasn't met yet.
2. **At least one bullet shows the hard part:** a technical decision, tradeoff or hard problem (concurrency, failure handling, data modeling, security, scale, performance).
3. **Team projects:** state what *you* owned ("built the backend of a 4-person team's app").
4. **No users or business metric?** Use an engineering result: latency, test count, dataset size, before→after, or a concrete design decision. **Never invent adoption numbers.**
5. **The tech line** lists the stack. In bullets, name a tool only when it explains *how*.
6. Link the project (GitHub or live URL) where the format allows.

### 13.3 Vanity metrics
- **Star ratings, GitHub stars, downloads, likes and small user counts never carry a bullet** and never replace the description.
- A usage number may appear as a trailing credibility signal only if (a) the bullet already says what the product does and (b) the number is meaningful at the reader's scale ("used by 7.6k+ projects" yes; "9 users" no).

### 13.4 Experience bullets
1. **Outcome, not duty.** Every bullet answers "so what?". [McDowell: "Reduced time to perform X by 75% by optimizing Y" beats "Responsible for optimizing X"]
2. **The first bullet of a role gives scope** (what the team or product is, and the candidate's ownership) when the company name alone doesn't explain it.
3. **Order bullets by impact and by JD relevance.** The strongest goes first.
4. **Intern work with no business metric:** use scope (services, tables or users affected), a before→after state, or an adoption fact ("adopted by the team", "shipped to production"). Don't pad with made-up percentages.
5. **Collaboration and leadership are shown through actions** ("led a 3-person team", "reviewed interns' pull requests"), never claimed as adjectives.
6. 2–4 bullets per main role and 1–2 for minor roles, with no sub-bullets.

### 13.5 Both kinds
- **Every number needs scale or a baseline**: from → to, out of N, per unit of time. "Improved performance 40%" with no baseline is weak.
- **No tool-only bullets.** Every tool named is tied to what it did.
- **No "we" / "our team" / "helped" / "worked on" / "assisted".**
- **House rules where sources disagree:**
  - *Every bullet quantified?* Aim for a number; a bullet that tells a real design or safety story may go without one if `changes.md` says why.
  - *Tech in every bullet?* Yes when it's a JD keyword; otherwise only when it explains how.
  - *Depth vs. readability?* Plain-words what/why first, technical how second, in the same bullet.

### 13.6 Per-entry checklist
- [ ] **Project:** the first bullet says what it does and for whom, before any metric
- [ ] **Project:** one bullet shows a decision, tradeoff or hard problem
- [ ] **Project (team):** the candidate's own share is stated
- [ ] **Experience:** the first bullet gives scope and ownership; bullets ordered by impact and JD relevance
- [ ] **Experience:** every bullet ends with an outcome ("so what")
- [ ] **Both:** passes the 13.1 legibility test; no unexplained codenames
- [ ] **Both:** every number has scale or a baseline; no vanity metrics as the main claim
- [ ] **Both:** no tool-only bullet; no "we" or "helped"
