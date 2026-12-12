"""Index the pinned local sources for the exercise. Source rows keep their own status."""
import csv
import os
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
LANE = HERE.parents[2]
PACKET = LANE / "ym4d-exercise-1208"
LIB = LANE / "library"
LEDS = {"cmtej-cruxledger-openai", "cmtej-cruxledger-anthropic", "gap-band-ledger-opus",
        "gap-obstruction-inventory", "gap-weakend-inventory-luna",
        "gap-registry-after-checks-max", "open-registry"}
SPECIAL = ("gap-afield-", "gap-outside-box", "gap-invent-selective", "gap-assume",
           "gap-wall-assum", "cmteu-")
TEXT = {".md", ".txt", ".lean", ".py", ".sh", ".c", ".cpp", ".h", ".hpp", ".item",
        ".tsv", ".csv", ".tex", ".log", ".out", ".json", ".jsonl", ".awk", ".in", ".err"}
# Narrow object searches, also across attack notes and held briefs that lack method tables.
OBJECTS = re.compile(
    r"bilocal|point[- ]split|stress[- ](?:tensor|energy)|traceless stress|spin[- ]two"
    r"|cyclic.{0,30}plaquette|plaquette.{0,30}cyclic|Wick sector|odd (?:Gaussian|Wiener) chaos"
    r"|triple (?:product|trace)|inverse moment|mapping torus|crossover width|positive control",
    re.I)
VERDICT = re.compile(r"\b(?:RESULT|VERDICT)\b[^\w\n]{0,8}\s*", re.I)
ROW = re.compile(r"^\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|")
NUMBER = re.compile(r"^(\d+) \| (.*?) \|")
SECTION = re.compile(r"^(#{1,6})\s+(.*)")
METHOD = re.compile(r"\b6[acd](?:\b|[./])|set.aside|discard verdicts|discard tests|kill table|"
                    r"after the checks|the route registry|^the registry$|re.judg", re.I)
SEP = re.compile(r"^\|\s*:?-{2,}")

def columns(path, keys, rows):
    with (HERE / path).open("w", newline="") as out:
        writer = csv.writer(out, delimiter="\t", lineterminator="\n")
        writer.writerow(keys)
        writer.writerows(rows)

def relative(path):
    return path.relative_to(LANE).as_posix()

def tracked_texts():
    # Prune peer directories before enumeration. No source outside the lane is traversed.
    for root, dirs, names in os.walk(LANE):
        base = Path(root)
        if base == PACKET:
            dirs[:] = [d for d in dirs if d == "committee-snapshot"]
        dirs[:] = sorted(d for d in dirs if d not in {".git", "__pycache__", ".lake"})
        for name in sorted(names):
            p = base / name
            if p.suffix in TEXT and not p.is_symlink():
                yield p

def record_summary(lines):
    matches = [(n, s.strip()) for n, s in enumerate(lines, 1) if VERDICT.match(s.lstrip("* "))]
    if not matches:
        matches = [(n, s.strip()) for n, s in enumerate(lines, 1) if SECTION.match(s)]
    if not matches:
        return "", ""
    line, value = matches[-1]
    return line, value[:230]

def source_tables(lines, p):
    scope = []
    title = ""
    header = ""
    selected = False
    for num, s in enumerate(lines, 1):
        m = SECTION.match(s)
        if m:
            level = len(m[1])
            scope = [item for item in scope if item[0] < level] + [(level, m[2])]
        if not s.startswith("|"):
            header = ""
            continue
        if not header:
            header = s
            title = " / ".join(label for _, label in scope)
            selected = bool(METHOD.search(title) or
                re.search(r"\b(method|reason given|re.judgement|kill verdict|terminal obligation|"
                          r"claims to exclude|test .?model|what comes back)\b", header, re.I))
            if p.stem in {"gap-obstruction-inventory", "gap-registry-after-checks-max", "gap-band-ledger-opus"}:
                selected = True
            continue
        if SEP.match(s) or not selected:
            continue
        # Keep full source cells intact. A superseded exercise row is a dated disposition.
        yield [relative(p), num, title, header, s, "Scoped as reported at source date; read later check before use."]

def main():
    named = []
    methods = []
    count = Counter()
    scans = Counter()
    source_rows = {}
    index_rows = {}
    for p in tracked_texts():
        path = relative(p)
        held = (p.stem in LEDS or p.parent == LIB and
                ("exercise" in p.name or p.name.startswith(SPECIAL)) or
                path.startswith(("agy-exercise/", "ym4d-exercise-1208/committee-snapshot/")) or
                p.name in {"ROW_INDEX.md", "ym4d-exercise-1208-history.md"})
        # Stream large logs and code. Only explicit textual historical surfaces need table parsing.
        with p.open(errors="replace") as inp:
            if held or p.name in {"FINISH.md", "QUEUE_DONE.md"}:
                lines = inp.read().splitlines()
                if held:
                    hit = [i for i, s in enumerate(lines, 1) if OBJECTS.search(s)]
                    last, excerpt = record_summary(lines)
                    named.append([path, len(lines), ",".join(map(str, hit)), last, excerpt])
                    if p.suffix == ".md" and p.stem != "exercise-skill-v2":
                        methods.extend(source_tables(lines, p))
                if p.name == "ROW_INDEX.md":
                    for s in lines:
                        m = NUMBER.match(s)
                        if m:
                            index_rows[int(m[1])] = m[2]
                if p.name in {"FINISH.md", "QUEUE_DONE.md"}:
                    for n, s in enumerate(lines, 1):
                        m = ROW.match(s)
                        if m and int(m[1]) <= 2352:
                            k = int(m[1])
                            if k not in source_rows or p.name == "FINISH.md":
                                flags = list(VERDICT.finditer(s))
                                disposition = s[flags[-1].end():] if flags else s
                                source_rows[k] = (path, n, m[2], disposition.strip(" |")[:310])
            else:
                # Every text in library/parts/gates/checks and other lane inputs is eligible.
                # Counts locate overlap; they do not certify semantic absence.
                for s in inp:
                    if OBJECTS.search(s):
                        scans[path.split("/")[0]] += 1
                        break
        count[path.split("/")[0]] += 1
    missing = sorted(set(index_rows) - set(source_rows))
    if missing:
        raise ValueError(f"row source missing: {missing}")
    columns("record_index.tsv", ["row", "index label", "ledger", "line", "full row label",
                                 "source excerpt (see full row for later qualifications)"],
            [[i, label, *source_rows[i]] for i, label in sorted(index_rows.items())])
    columns("held_sources.tsv", ["source", "lines", "object hit line numbers", "last result or heading line",
                                 "result/heading excerpt"], sorted(named))
    columns("historical_methods.tsv", ["source", "line", "section", "original columns", "source disposition",
                                      "reading in 2355"], sorted(methods))
    print("Indexed historical rows:", len(index_rows), "from", min(index_rows), "through", max(index_rows))
    print("Missing row numbers in supplied index:", sorted(set(range(1, 2353)) - set(index_rows)))
    print("Named closed sources opened:", len(named), "method/test/registry table entries:", len(methods))
    print("Text files searched:", sum(count.values()))
    print("Major source counts:", {k: count[k] for k in ["library", "parts", "gates", "checks"]})
    print("Row 2353 present:", (LIB / "prior/ym4d-exercise-1208-history.md").is_file())

if __name__ == "__main__":
    main()
