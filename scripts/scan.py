#!/usr/bin/env python3
"""scan.py: pass 1 counting for the write-like-a-human skill. It never rewrites anything.

    python3 scripts/scan.py draft.txt        (or pipe the text in:  cat draft.txt | python3 scripts/scan.py)
    python3 scripts/scan.py draft.txt --json

It reads every .md file in references/tells/ and looks for each phrase written inside backticks on a bullet line
(case-insensitive). A phrase that starts with "re:" is a regular expression. Then it counts the words in every
sentence and reports runs of same-length sentences, how flat the lengths are overall, and em dashes.
Only the Python standard library is used.
"""
import json
import re
import statistics
import sys
from pathlib import Path

TELLS = Path(__file__).resolve().parent.parent / "references" / "tells"
BULLET = re.compile(r"^\s*[-*]\s+`([^`]+)`(.*)$")
ABBR = re.compile(r"\b(Mr|Mrs|Ms|Dr|Prof|St|vs|etc|e\.g|i\.e|No|Inc|Ltd|Jr|Sr)\.", re.I)


def load_library():
    """[(kind, shown, compiled, file, heading)] from every tells file."""
    out = []
    for f in sorted(TELLS.glob("*.md")):
        heading = ""
        in_code = skip_next = False
        for line in f.read_text(encoding="utf-8").splitlines():
            if line.strip().startswith("```"):
                in_code = not in_code
                continue
            if in_code:
                continue
            if line.startswith("#"):
                heading = line.lstrip("#").strip()
                continue
            if "example line" in line.lower():
                skip_next = True
                continue
            if skip_next and line.strip():
                skip_next = False
                if BULLET.match(line):
                    continue
            m = BULLET.match(line)
            if not m:
                continue
            raw = m.group(1).strip()
            try:
                if raw.startswith("re:"):
                    note = re.sub(r"^\s*\([^)]*\)\s*", "", m.group(2)).strip()      # my-tells lines carry their own note
                    label = note[:60] if (f.name == "my-tells.md" and note) else (heading or raw[3:])
                    out.append(("pattern", label, re.compile(raw[3:], re.I), f.name, label))
                else:
                    body = re.escape(raw).replace(r"\ ", r"\s+").replace("'", "['’]")
                    left = r"(?<!\w)" if raw[0].isalnum() else ""
                    right = r"(?:s|es|d|ed|ing)?(?!\w)" if raw[-1].isalnum() else ""      # leverage -> leverages, leveraged
                    if raw[-1] == "e":
                        body = body[:-1] + r"(?:e|ing)"                                   # delve -> delving
                    out.append(("phrase", raw, re.compile(left + body + right, re.I), f.name, heading))
            except re.error as e:
                print(f"note: could not read `{raw}` in {f.name} ({e})", file=sys.stderr)
    return out


def strip_markdown(text):
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    text = re.sub(r"^\s{0,3}#{1,6}\s+", "", text, flags=re.M)
    text = re.sub(r"^\s*(?:[-*+]|\d+[.)])\s+", "", text, flags=re.M)
    text = re.sub(r"[*_`>]", "", text)
    return text


def sentences(text):
    """[(sentence, words, paragraph_index)]; paragraphs are split on blank lines."""
    out = []
    for p, para in enumerate(re.split(r"\n\s*\n", strip_markdown(text))):
        flat = " ".join(para.split())
        if not flat:
            continue
        flat = ABBR.sub(lambda m: m.group(0).replace(".", "․"), flat)
        for s in re.split(r"(?<=[.!?…])[\"'”’)\]]*\s+(?=[\"'“‘(\[]?[A-Z0-9])", flat):
            s = s.replace("․", ".").strip()
            n = len(re.findall(r"[A-Za-z0-9](?:[A-Za-z0-9'’\-]|\.(?=[A-Za-z0-9]))*", s))
            if n:
                out.append((s, n, p))
    return out


def runs(sents, tol=2, least=3):
    """Runs of >= `least` consecutive sentences whose lengths all sit within `tol` words of each other."""
    found, i = [], 0
    while i < len(sents):
        j, lo, hi = i, sents[i][1], sents[i][1]
        while j + 1 < len(sents):
            n = sents[j + 1][1]
            if max(hi, n) - min(lo, n) > tol:
                break
            lo, hi, j = min(lo, n), max(hi, n), j + 1
        if j - i + 1 >= least:
            found.append((i, j))
            i = j + 1
        else:
            i += 1
    return found


def context(text, a, b, pad=38):
    s = text[max(0, a - pad):min(len(text), b + pad)]
    s = " ".join(s.split())
    return ("…" if a - pad > 0 else "") + s + ("…" if b + pad < len(text) else "")


def scan(text):
    text = text.replace("\u2019", "'").replace("\u2018", "'")      # curly apostrophes: same length, positions hold
    lib = load_library()
    hits = []
    for kind, shown, rx, fname, heading in lib:
        for m in rx.finditer(text):
            hits.append({"tell": shown if kind == "phrase" else heading or shown, "kind": kind, "found": " ".join(m.group(0).split()),
                         "where": context(text, m.start(), m.end()), "from": fname, "group": heading, "pos": m.start(), "end": m.end()})
    hits.sort(key=lambda h: (h["pos"], -len(h["found"])))
    uniq, last = [], -1
    for h in hits:                                   # one report per place in the text: the longest match wins
        if h["end"] <= last or (uniq and h["pos"] == uniq[-1]["pos"]):
            continue
        last = max(last, h["end"])
        uniq.append(h)
    sents = sentences(text)
    lens = [n for _, n, _ in sents]
    rr = [{"from": a + 1, "to": b + 1, "lengths": lens[a:b + 1], "first": sents[a][0]} for a, b in runs(sents)]
    flat = None
    if len(lens) >= 5:
        sd = statistics.pstdev(lens)
        flat = {"mean": round(statistics.mean(lens), 1), "spread": round(sd, 1), "shortest": min(lens), "longest": max(lens),
                "flat": sd < 3.5 or (max(lens) - min(lens)) <= 8}
    dashes = len(re.findall(r"—|\s–\s|\s--\s", text))
    words = max(1, sum(lens))
    return {"library_size": len(lib), "yours": sum(1 for x in lib if x[3] == "my-tells.md"), "tells": uniq, "sentence_lengths": lens, "runs": rr, "overall": flat,
            "em_dashes": dashes, "em_dashes_flag": dashes > max(1, words // 300), "words": sum(lens)}


def report(r):
    out = [f"SCAN ({r['words']} words, {len(r['sentence_lengths'])} sentences, library of {r['library_size']} tells, {r['yours']} of them yours)", ""]
    out.append(f"Words and patterns from the library: {len(r['tells'])}")
    for i, h in enumerate(r["tells"], 1):
        label = h["tell"] if h["kind"] == "phrase" else f"{h['tell']} (pattern)"
        out.append(f"  {i:>2}. {label}  [{h['from']}]")
        out.append(f"      \"{h['where']}\"")
    out += ["", "Sentence lengths in words: " + " · ".join(map(str, r["sentence_lengths"]))]
    if r["runs"]:
        for x in r["runs"]:
            out.append(f"  SAME LENGTH: sentences {x['from']}–{x['to']} are {' · '.join(map(str, x['lengths']))} words, starting \"{x['first'][:60]}\"")
    else:
        out.append("  no run of three or more same-length sentences")
    o = r["overall"]
    if o:
        out.append(f"  overall: average {o['mean']}, shortest {o['shortest']}, longest {o['longest']}, spread {o['spread']}"
                   + ("  -> FLAT: almost every sentence is the same size" if o["flat"] else ""))
    out += ["", f"Em dashes: {r['em_dashes']}" + ("  -> more than this length needs" if r["em_dashes_flag"] else "")]
    n = len(r["tells"]) + len(r["runs"]) + (1 if o and o["flat"] and not r["runs"] else 0) + (1 if r["em_dashes_flag"] else 0)
    out += ["", f"Counted tells: {n}. The scanner only counts. Vague verbs, groups of three, slogan endings and",
            "sentences that fit anywhere still need a read (references/tells/patterns.md)."]
    return "\n".join(out)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    text = Path(args[0]).read_text(encoding="utf-8") if args else sys.stdin.read()
    if not text.strip():
        sys.exit("nothing to scan: give a file or pipe the text in")
    r = scan(text)
    if "--json" in sys.argv:
        for h in r["tells"]:
            h.pop("pos", None); h.pop("end", None)
        print(json.dumps(r, ensure_ascii=False, indent=1))
    else:
        print(report(r))


if __name__ == "__main__":
    main()
