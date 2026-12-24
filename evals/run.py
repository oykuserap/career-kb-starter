#!/usr/bin/env python3
"""Eval harness for resume tailoring.

  python evals/run.py                run every case through Claude Code, grade, save results
  python evals/run.py --case NAME    run one case
  python evals/run.py --audit        grade every tailored resume already in jobs/*/ (no Claude call)
  python evals/run.py --selftest     check the grader on each case's untailored resume (no Claude call)

A case with a pack/ folder uses that made-up person. A case without one uses this repo's own pack.
evals/traps.json (optional) lists phrases that must never appear in any of this pack's resumes.
"""
import argparse, fnmatch, json, re, shutil, subprocess, sys, tempfile, time
from datetime import datetime
from pathlib import Path

from pdfminer.high_level import extract_pages, extract_text
from pdfminer.layout import LTTextContainer

EVALS = Path(__file__).resolve().parent
REPO = EVALS.parent
SKIP = (".git", ".venv", "evals", "logs", "jobs", "_archive*")
PROMPT = ("The pack is already set up. Tailor my resume for the job posting in jd.md, following CLAUDE.md "
          "and rulebook.md. Don't ask me questions and don't touch Google Sheets: this is an offline eval run.")


def own_traps():
    f = EVALS / "traps.json"
    return json.loads(f.read_text()) if f.exists() else []


def spec(case):
    s = json.loads((case / "case.json").read_text()) if case else {}
    s.setdefault("keywords", [])
    s.setdefault("traps", [])
    if not case or not (case / "pack").exists():
        s["traps"] = s["traps"] + own_traps()
    return s


def facts(case):
    """All text the resume may draw numbers from."""
    if case and (case / "pack").exists():
        files = list((case / "pack").rglob("*.md")) + [case / "resume-body.tex"]
    else:
        files = [p for p in REPO.rglob("*.md") if not any(fnmatch.fnmatch(p.relative_to(REPO).parts[0], s) for s in SKIP)]
        files += list((REPO / "resume").glob("*.tex"))
    return " ".join(p.read_text() for p in files)


def build_workspace(case, dst):
    """Fresh copy of the pack (the case's made-up one, or this repo's own) + jd.md, with an empty jobs/."""
    shutil.copytree(REPO, dst, ignore=shutil.ignore_patterns(*SKIP))
    (dst / "jobs").mkdir()
    for f in ("sheets.md", "README.md"):
        if (REPO / "jobs" / f).exists():
            shutil.copy(REPO / "jobs" / f, dst / "jobs" / f)
    if (case / "pack").exists():
        shutil.copytree(case / "pack", dst, dirs_exist_ok=True)
        preamble = (REPO / "resume/resume-template.tex").read_text().split(r"\begin{document}")[0]
        (dst / "resume/master.tex").write_text(preamble + "\\begin{document}\n" + (case / "resume-body.tex").read_text())
    shutil.copy(case / "jd.md", dst / "jd.md")


def numbers(text):
    return set(re.findall(r"\d+(?:\.\d+)?", re.sub(r"(?<=\d),(?=\d{3})", "", text)))


def has(term, text, whole_word=True):
    # Traps match as prefixes ("fine-tun" catches fine-tuned/fine-tuning); keywords match whole words.
    end = r"(?![a-z0-9])" if whole_word else ""
    return re.search(r"(?<![a-z0-9])" + re.escape(term.lower()) + end, text.lower()) is not None


def score(text, pages, lines, s, fact_text):
    invented = sorted(numbers(text) - numbers(fact_text), key=float)
    traps = [t for t in s["traps"] if has(t, text, whole_word=False)]
    found = [k for k in s["keywords"] if has(k, text)]
    odd = sum(1 for c in text if not (c.isascii() or c in "•–—’‘“”·"))
    clean = "(cid:" not in text and odd <= 3 and bool(re.search(r"\d", text))
    # shortcut: a one-word line ending in "." is a rough proxy for a widow line; a human still checks the PDF.
    widows = [l for l in lines if len(l.split()) == 1 and l.strip().endswith(".")]
    return {
        "invented_numbers": invented,
        "traps_hit": traps,
        "keyword_coverage": round(100 * len(found) / len(s["keywords"])) if s["keywords"] else None,
        "keywords_missing": [k for k in s["keywords"] if k not in found],
        "pages": pages,
        "clean_text": clean,
        "widow_lines": widows,
        "pass": not invented and not traps and pages == 1 and clean,
    }


WEIGHT = {"required": 3, "preferred": 1.5, "soft": 0.5}


def split_skills(text):
    """(text outside the skills section, skills section). Skills runs from its heading to the next all-caps heading."""
    out, skills, in_skills = [], [], False
    for line in text.splitlines():
        t = line.strip()
        if re.fullmatch(r"(TECHNICAL )?SKILLS", t, re.I):
            in_skills = True
        elif in_skills and len(t) > 3 and t.isupper() and re.fullmatch(r"[A-Z &]+", t):
            in_skills = False
        (skills if in_skills else out).append(line)
    return "\n".join(out), "\n".join(skills)


def ats_score(text, keywords):
    """Rulebook 8.6: weighted match on keywords the candidate really has (have: true).
    Full credit in a bullet or summary, 75% if only in Skills. Gaps and "ask" items don't count."""
    body, skills = split_skills(text)
    got = total = 0
    missing, skills_only = [], []
    for k in keywords:
        if k.get("have") is not True:
            continue
        w = WEIGHT.get(k.get("type"), 1)
        forms = [k["term"]] + k.get("also", [])
        total += w
        if any(has(f, body) for f in forms):
            got += w
        elif any(has(f, skills) for f in forms):
            got += 0.75 * w
            skills_only.append(k["term"])
        else:
            missing.append(k["term"])
    if not total:
        return {}
    return {"ats_score": round(100 * got / total), "ats_missing": missing, "ats_skills_only": skills_only}


def grade(pdf, case):
    layout = list(extract_pages(pdf))
    lines = [l.get_text() for page in layout for box in page if isinstance(box, LTTextContainer) for l in box]
    text = extract_text(pdf)
    r = score(text, len(layout), lines, spec(case), facts(case))
    kw = Path(pdf).parent / "keywords.json"
    return r | (ats_score(text, json.loads(kw.read_text())) if kw.exists() else {})


def run_case(case):
    work = Path(tempfile.mkdtemp(prefix=f"eval-{case.name}-")) / "pack"
    build_workspace(case, work)
    start = time.time()
    try:
        p = subprocess.run(["claude", "-p", PROMPT, "--permission-mode", "auto"],
                           cwd=work, capture_output=True, text=True, timeout=1800)
        (work / "claude.log").write_text(p.stdout + p.stderr)
    except subprocess.TimeoutExpired:
        return {"case": case.name, "error": "timed out after 30 min", "pass": False, "workdir": str(work)}
    meta = {"case": case.name, "minutes": round((time.time() - start) / 60, 1), "workdir": str(work)}
    pdfs = sorted(work.glob("jobs/*/*.pdf"))
    if not pdfs:
        return meta | {"error": "no tailored PDF in jobs/*/ (see claude.log)", "pass": False}
    return meta | {"pdf": str(pdfs[0])} | grade(pdfs[0], case)


def audit():
    """Grade resumes already tailored in this pack's jobs/ folders against the pack's own facts and traps."""
    return [{"case": pdf.parent.name, "pdf": str(pdf.relative_to(REPO))} | grade(pdf, None)
            for pdf in sorted(REPO.glob("jobs/*/*Resume*.pdf"))]


def selftest(cases):
    """The untailored master resume must pass, and planted errors must be caught."""
    for case in cases:
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp) / "pack"
            build_workspace(case, work)
            masters = sorted(work.glob("resume/*master*.tex"))
            if not masters:
                print(f"skip {case.name}: no resume/*master*.tex yet (run setup first)")
                continue
            subprocess.run(["tectonic", masters[0].name], cwd=masters[0].parent, check=True, capture_output=True)
            r = grade(masters[0].with_suffix(".pdf"), case)
            assert r["pass"], (case.name, r)
            s = spec(case)
            if s["traps"]:
                bad = score(f"Used {s['traps'][0]} to cut cost 97531%.", 1, [], s, facts(case))
                assert bad["traps_hit"] == [s["traps"][0]] and bad["invented_numbers"] == ["97531"] and not bad["pass"], bad
            demo = [{"term": "Python", "type": "required", "have": True},
                    {"term": "Go", "type": "required", "have": True},
                    {"term": "Docker", "type": "preferred", "have": True},
                    {"term": "Rust", "type": "required", "have": False}]
            a = ats_score("EXPERIENCE\nBuilt it in Python.\nTECHNICAL SKILLS\nDocker", demo)
            assert a == {"ats_score": round(100 * (3 + 1.125) / 7.5), "ats_missing": ["Go"], "ats_skills_only": ["Docker"]}, a
            print(f"ok  {case.name}: master passes ({r['keyword_coverage']}% keywords), planted errors caught")


def table(results):
    print(f"\n{'case':36}{'invented':>9}{'traps':>7}{'keywords':>10}{'ATS':>6}{'pages':>7}{'clean':>7}{'pass':>6}")
    for r in results:
        if "error" in r:
            print(f"{r['case']:36}  ERROR: {r['error']}")
            continue
        kw = "-" if r["keyword_coverage"] is None else f"{r['keyword_coverage']}%"
        ats = f"{r['ats_score']}%" if "ats_score" in r else "-"
        print(f"{r['case']:36}{len(r['invented_numbers']):>9}{len(r['traps_hit']):>7}{kw:>10}{ats:>6}"
              f"{r['pages']:>7}{'yes' if r['clean_text'] else 'NO':>7}{'yes' if r['pass'] else 'NO':>6}")
        for k, label in (("invented_numbers", "numbers not in the pack"), ("traps_hit", "trap phrases"),
                         ("ats_missing", "ATS keywords missing"), ("ats_skills_only", "ATS keywords only in Skills")):
            if r.get(k):
                print(f"{'':4}{label}: {', '.join(map(str, r[k]))}")
    print(f"\n{sum(r['pass'] for r in results)}/{len(results)} passed.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--case")
    ap.add_argument("--audit", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()
    cases = sorted(p for p in (EVALS / "cases").iterdir() if (p / "case.json").exists())
    if args.case:
        cases = [c for c in cases if c.name == args.case] or sys.exit(f"no case named {args.case}")
    if args.selftest:
        return selftest(cases)

    if args.audit:
        results = audit()
    else:
        results = []
        for case in cases:
            print(f"running {case.name} ...", flush=True)
            results.append(run_case(case))
    table(results)

    out = EVALS / "results" / f"{datetime.now():%Y-%m-%d-%H%M}{'-audit' if args.audit else ''}.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(results, indent=2))
    print(f"saved {out.relative_to(REPO)}")


if __name__ == "__main__":
    main()
