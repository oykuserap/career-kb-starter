#!/usr/bin/env python3
"""ATS gate for a built resume PDF. Needs poppler (brew install poppler).

Usage:
  python3 resume/ats_check.py jobs/<job>/<file>.pdf [--keywords jobs/<job>/keywords.txt] [--master resume/master.tex]

keywords.txt: one keyword per line; prefix "!" for required. Alternate forms with "|":
  !Python
  !CI/CD|continuous integration
  Kubernetes|k8s
Exit code 1 if any hard check fails (pages, broken text, changed titles/dates/employers).
"""
import argparse, re, subprocess, sys

STANDARD = {"EDUCATION", "EXPERIENCE", "PROFESSIONAL EXPERIENCE", "WORK EXPERIENCE", "PROJECTS",
            "TECHNICAL SKILLS", "SKILLS", "LEADERSHIP EXPERIENCE", "VOLUNTEER EXPERIENCE",
            "CERTIFICATIONS", "AWARDS", "SUMMARY", "PROFESSIONAL SUMMARY", "PUBLICATIONS"}
BAD_GLYPHS = re.compile(r"[\ufffd\ue000-\uf8ff\ufb00-\ufb06]|\(cid:\d+\)")


def run(*cmd):
    return subprocess.run(cmd, capture_output=True, text=True, check=True).stdout


def norm(s):
    return re.sub(r"\s+", " ", s.replace("–", "-").replace("—", "-")).strip().lower()


def has(text, phrase):
    # word-boundary match that still works for terms like C++, CI/CD, Node.js
    return re.search(r"(?<!\w)" + re.escape(norm(phrase)) + r"(?!\w)", text) is not None


def tex_plain(s):
    s = re.sub(r"\\(textbf|textit|emph|small|href\{[^}]*\})", "", s)
    s = s.replace("--", "-").replace("\\&", "&").replace("\\%", "%").replace("\\;", " ")
    return norm(re.sub(r"[{}\\$]", "", s))


def master_facts(path):
    """Titles, employers, places and dates from \\resumeSubheading{..}{..}{..}{..} in the master."""
    tex = open(path, encoding="utf-8").read()
    facts = []
    for m in re.finditer(r"\\resumeSubheading\s*" + r"\s*".join([r"\{((?:[^{}]|\{[^{}]*\})*)\}"] * 4), tex):
        facts += [tex_plain(g) for g in m.groups() if "[" not in g]  # skip unfilled [PLACEHOLDERS]
    return [f for f in facts if f]


def check(pdf, keywords=None, master=None):
    fails, warns, info = [], [], []
    pages = int(re.search(r"Pages:\s+(\d+)", run("pdfinfo", pdf)).group(1))
    (fails if pages != 1 else info).append(f"pages: {pages}")

    raw = run("pdftotext", "-layout", pdf, "-")
    text = norm(raw)
    bad = BAD_GLYPHS.findall(raw)
    if bad:
        fails.append(f"broken glyphs/ligatures in extracted text: {sorted(set(bad))[:8]}")
    if not re.search(r"\d{4}", raw):
        fails.append("no 4-digit years extracted: digits may be garbled (keep carlito 'lf')")

    lines = [l.strip() for l in raw.splitlines()]
    heads = [l for l in lines if l.isupper() and 3 < len(l) < 40 and not re.search(r"\d|@|\|", l)]
    odd = [h for h in heads if h not in STANDARD]
    if odd:
        warns.append(f"non-standard headings: {odd}")
    # shortcut: a lone word on its own line is usually a widow from a wrapped bullet; headings are excluded
    widows = [l for l in lines if re.fullmatch(r"[\w.,%)-]+", l) and l not in STANDARD and not l.isupper()]
    if widows:
        warns.append(f"possible one-word second lines: {widows}")
    if re.search(r"\[[A-Z][^\]\n]{2,60}\]", raw):
        fails.append("unfilled [PLACEHOLDER] or [ADD METRIC] left in the PDF")

    if master:
        missing = [f for f in master_facts(master) if f not in text]
        if missing:
            fails.append(f"titles/employers/dates differ from master (must match exactly): {missing}")
        else:
            info.append("titles/employers/dates: match master")

    if keywords:
        req_hit = req_all = hit = total = 0
        miss = []
        for line in open(keywords, encoding="utf-8"):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            required = line.startswith("!")
            forms = line.lstrip("!").split("|")
            ok = any(has(text, f) for f in forms)
            total += 1; hit += ok
            req_all += required; req_hit += ok and required
            if not ok:
                miss.append(("!" if required else "") + forms[0])
        pct = round(100 * hit / total) if total else 0
        info.append(f"keyword coverage: {hit}/{total} = {pct}% (target 75-85% of keywords the owner truly has)")
        if req_all:
            info.append(f"required covered: {req_hit}/{req_all}")
        if miss:
            warns.append(f"missing keywords (! = required): {miss}  -> reword real work, never invent")
    return fails, warns, info


def selftest():
    assert has(norm("Built CI/CD with C++ and Node.js"), "ci/cd") and has(norm("used C++ daily"), "C++")
    assert not has(norm("javascript"), "Java")
    assert tex_plain(r"\textbf{Jun 2026 -- Present}") == "jun 2026 - present"


if __name__ == "__main__":
    selftest()
    p = argparse.ArgumentParser()
    p.add_argument("pdf"); p.add_argument("--keywords"); p.add_argument("--master")
    a = p.parse_args()
    fails, warns, info = check(a.pdf, a.keywords, a.master)
    for tag, items in (("OK  ", info), ("WARN", warns), ("FAIL", fails)):
        for i in items:
            print(f"{tag} {i}")
    print("RESULT:", "FAIL" if fails else "PASS")
    sys.exit(1 if fails else 0)
