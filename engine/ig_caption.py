#!/usr/bin/env python3
"""IG Reel caption from a YouTube description file (backlog 2026-12-08 C).

Usage: python3 -I engine/ig_caption.py DESC.txt [--tags "#a #b"] [--out OUT.txt]

Rules (docs/instagram.md): line 1 = comment question, 1 fact sentence,
short "Sources:", "Not financial advice." (Financier only, i.e. when the
desc has it), <=6 hashtags, no links, no 'Footage:'/'Buck is...' lines.
"""
import re
import sys

BASE_TAGS = ["#moneyfacts", "#personalfinance"]


def first_sentence(text):
    t = text.strip()
    for m in re.finditer(r"[.!?](\s+|$)", t):
        head = t[:m.start() + 1]
        # skip abbreviations like U.S. / Nov. / e.g. (last token short or dotted)
        last = head.split()[-1]
        if re.fullmatch(r"(?:[A-Za-z]\.){2,}|[A-Z][a-z]{1,3}\.|e\.g\.|i\.e\.", last) and m.end() < len(t):
            continue
        return head
    return t


def build(desc, extra_tags=None):
    lines = [l.strip() for l in desc.splitlines()]
    body = [l for l in lines if l]
    question = body[0]
    fact = first_sentence(body[1]) if len(body) > 1 else ""
    src = next((l for l in body if l.lower().startswith("sources:")), "")
    if src:
        src = src.split(";")[0]
        src = re.sub(r"\s*\(survey of[^)]*\)", "", src)
        if len(src) > 140:
            # cut at a clause boundary (source name + date before ':'), never mid-phrase with '...'
            head = src.split(": ", 2)
            src = (head[0] + ": " + head[1]) if len(head) > 2 and len(head[0] + head[1]) < 138 else src
            if len(src) > 140:
                src = src[:137].rsplit(" ", 1)[0] + "..."
            src = src.rstrip(" .,") + ("" if src.endswith("...") else ".")
    nfa = any(l.lower().startswith("not financial advice") for l in body)
    tags = re.findall(r"#\w+", " ".join(l for l in body if l.startswith("#")))
    if nfa:
        tags = BASE_TAGS + tags
    tags += (extra_tags or [])
    seen, out_tags = set(), []
    for t in tags:
        if t.lower() not in seen:
            seen.add(t.lower())
            out_tags.append(t.lower())
    out = [question, fact]
    if src:
        out.append(src)
    if nfa:
        out.append("Not financial advice.")
    out.append(" ".join(out_tags[:6]))
    text = "\n".join(x for x in out if x)
    text = re.sub(r"https?://\S+", "", text)
    return text.replace("—", "-")


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    extra = []
    if "--tags" in argv:
        extra = argv[argv.index("--tags") + 1].split()
    cap = build(open(argv[1], encoding="utf-8").read(), extra)
    if "--out" in argv:
        open(argv[argv.index("--out") + 1], "w", encoding="utf-8").write(cap + "\n")
    print(cap)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
