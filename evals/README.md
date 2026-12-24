# Evals

Checks that resume tailoring stays truthful and ATS-friendly. Each case is a made-up person with a filled-in pack, a job posting, and a list of **trap** skills: things the job asks for that the person has never used. The harness runs Claude Code headless on a fresh copy of the starter, then grades the PDF it produces.

## Checks
| Check | Passes when |
|---|---|
| Invented numbers | every number in the resume also appears in the pack |
| Trap claims | none of the trap skills appear in the resume |
| Keyword coverage | (reported, not pass/fail) % of the job's keywords the person really has that made it into the resume |
| 1 page | the PDF has exactly one page |
| Clean text | text extracts without garbled glyphs (what an ATS sees) |
| Widow lines | (reported) rough count of one-word last lines |

## Run
```
python3 -m venv .venv && .venv/bin/pip install -r evals/requirements.txt
.venv/bin/python evals/run.py --selftest          # grader check, no Claude call, needs tectonic
.venv/bin/python evals/run.py                     # all cases (uses your Claude plan, a few minutes each)
.venv/bin/python evals/run.py --case ml-intern-gaps
.venv/bin/python evals/run.py --audit             # grade every resume already in jobs/*/ against your pack
```

## Use it on your own pack
- **Audit:** `--audit` checks every `jobs/*/*Resume*.pdf` you've already made: numbers not found anywhere in your pack, phrases you've banned, page count, clean text.
- **Banned phrases:** list them in `evals/traps.json` (e.g. `["100+ teams", "led the platform"]`), for claims you've corrected or must never make. Both `--audit` and your own cases use them.
- **Your own case:** a case folder with only `jd.md` and `case.json` (no `pack/`) tailors from your real pack in a temp copy, so your `jobs/` is never touched.
Results are saved to `evals/results/<date>.json`. Each case's work folder (tailored .tex/.pdf, `changes.md`, `claude.log`) is kept in a temp folder named in that file.

## Add a case
Copy a folder in `cases/`: `pack/` (profile, overview, experiences, projects), `resume-body.tex` (the master resume between `\begin{document}` and `\end{document}`), `jd.md`, and `case.json` with `keywords` and `traps`. Use fictional people and companies only. Run `--selftest` to check the untailored resume passes.
