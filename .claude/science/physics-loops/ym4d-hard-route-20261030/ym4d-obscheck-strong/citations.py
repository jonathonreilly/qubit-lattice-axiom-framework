"""Print row 2022's citation index. All source text comes from pinned Git blobs."""

import argparse
from collections import Counter, defaultdict
from pathlib import Path
import re
import subprocess


LANE = Path(__file__).resolve().parents[1]
SOURCE_PIN = "960790847fe7e2e884e8c539495beeb2a7cda934"
NOTE_PIN = "7b6536ef6166a4726c133812214ebdf5ed09ec9b"
NOTE = "library/gap-obscheck-strong-astra62.md"

# These expressions reconstruct the described full search. The original
# expressions did not survive. The steering locations themselves did survive.
TERMS = {
    "G1": r"\b(?:K7|Q3|U1-TRAJ)\b|twin(?:s|[- ]test)?\b|purity[- ]crux[- ]card"
          r"|false (?:or void )?for weak|reads? the dimension|mixed[- ]fundamental[- ]adjoint"
          r"|mixed[- ]action|457\s*/\s*625.{0,80}(?:adjoint|5D)|\brow\s+(?:1818|1977)\b",
    "S1": r"CA[- ]FAIL|cafail[- ]link|all[- ]pinnings|pinned (?:thin )?slab"
          r"|(?:4\s*G_?3|2\s*I_?3)\b|1\.0109|worst[- ]case (?:slab|planar)"
          r"|Fr[oö]hlich[-– ]Simon[-– ]Spencer|\brow\s+(?:1072|1074|1908|1914)\b",
    "S2": r"lemma\s+FLOOR|one[- ]link (?:chord|price|floor)|path[- ]floor|pin[- ]rule"
          r"|0\.5466|0\.5\s*[-–]\s*0\.55|strong[- ]typical|\brow\s+(?:1854|1858|1889)\b",
    "S5": r"\bF1\s*[-–—]+\s*F12\b|\b(?:B4|R4)\b|gap[- ]band[- ]mid[- ]fable"
          r"|twelve (?:tool|famil)|separate[- ]state (?:local|bound)|thermal plaquette shift"
          r"|\brow\s+(?:1331|1867|1888|1927)\b",
}
PATTERNS = {key: re.compile(expr, re.I) for key, expr in TERMS.items()}
FINISH_ROW = re.compile(r"^\|\s*(\d+)\s*\|")


def git(*args):
    return subprocess.check_output(["git", "-C", str(LANE), *args])


def git_files():
    for entry in git("ls-tree", "-rz", SOURCE_PIN, "--", ".").split(b"\0"):
        if not entry:
            continue
        meta, name = entry.split(b"\t", 1)
        _, kind, oid = meta.split()
        path = name.decode("utf-8")
        if kind == b"blob" and Path(path).suffix.lower() in {".md", ".tex", ".txt", ".item"}:
            yield path, oid


def concordance():
    """Read only the surviving steering index. FINISH uses row IDs except for two prose lines."""
    note = git("show", f"{NOTE_PIN}:./{NOTE}").decode("utf-8")
    index = note.split("<summary>Line index", 1)[1].split("</details>", 1)[0]
    anchors = defaultdict(set)
    family = None
    for line in index.splitlines():
        header = re.fullmatch(r"\*\*(G1|S1|S2|S5)\*\*", line)
        if header:
            family = header[1]
        if not line.startswith("- "):
            continue
        group, entries = line[2:].split(" — ", 1)
        group = group.strip("`")
        if group == "FINISH":
            rows = re.match(r"rows ([0-9,]+)", entries)[1]
            for number in rows.split(","):
                anchors[("FINISH.md", "row", int(number))].add(family)
            prose = re.search(r"prose at lines ([0-9,]+)", entries)
            if prose:
                for number in prose[1].split(","):
                    anchors[("FINISH.md", "line", int(number))].add(family)
        else:
            parent = "" if group == "Other briefs" else group + "/"
            for ref in re.findall(r"`([^`]+)`", entries):
                path, numbers = ref.rsplit(":", 1)
                for number in numbers.split(","):
                    anchors[(parent + path, "line", int(number))].add(family)
    return anchors


def read_blob(batch, oid):
    batch.stdin.write(oid + b"\n")
    batch.stdin.flush()
    got, kind, size = batch.stdout.readline().split()
    if got != oid or kind != b"blob":
        raise ValueError("unexpected Git object")
    data = batch.stdout.read(int(size))
    if len(data) != int(size) or batch.stdout.read(1) != b"\n":
        raise ValueError("incomplete Git blob")
    return data.decode("utf-8", errors="strict")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--steering", action="store_true", help="only locations printed in the note")
    parser.add_argument("--context", action="store_true", help="print the source line at each location")
    args = parser.parse_args()
    anchors = concordance()
    pending = set(anchors)
    steering_files = {path for path, _, _ in anchors}
    counts = Counter()
    command = ["git", "-C", str(LANE), "cat-file", "--batch"]
    with subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE) as batch:
        for path, oid in git_files():
            if args.steering and path not in steering_files:
                continue
            for n, line in enumerate(read_blob(batch, oid).split("\n"), 1):
                row = FINISH_ROW.match(line) if path == "FINISH.md" else None
                key = (path, "row", int(row[1])) if row else (path, "line", n)
                families = set(anchors.get(key, ()))
                pending.discard(key)
                if not args.steering:
                    families.update(k for k, rx in PATTERNS.items() if rx.search(line))
                for family in sorted(families):
                    locator = f"{path} row {key[2]}" if row else f"{path}:{n}"
                    print(f"{family} {locator}" + (f" | {line}" if args.context else ""))
                    counts[family] += 1
        batch.stdin.close()
        if batch.wait() != 0:
            raise RuntimeError("git cat-file failed")
    if pending:
        raise ValueError(f"unresolved printed locations: {sorted(pending)}")
    print(" ".join(f"{family}={counts[family]}" for family in TERMS)
          + f" total={sum(counts.values())}; unresolved steering locations=0")


if __name__ == "__main__":
    main()
