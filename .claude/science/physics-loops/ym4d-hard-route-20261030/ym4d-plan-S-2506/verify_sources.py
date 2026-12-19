"""Check the report's NOV path/line references and actual bytes against the staged manifest."""
from pathlib import Path
from hashlib import sha256
import re

root = Path(__file__).resolve().parents[1]
nov = root / "_releases" / "OpenAI-YM-20261104"
answer = (root / "astra-S.md").read_text(encoding="utf-8")
wanted = {"README.md": ["1–24"], "lean/lean-toolchain": ["1"]}
pattern = r"`((?:@/)?[A-Za-z0-9]+(?:/[A-Za-z0-9]+)*\.lean):([0-9,–-]+)`"
for ref, ranges in re.findall(pattern, answer):
    if ref.startswith("@/"):
        name = "lean/" + ref[2:]
    elif ref.startswith("G/"):
        name = "lean/YM/MS/Graphical/" + ref[2:]
    else:
        name = "lean/YM/MS/" + ref
    wanted.setdefault(name, []).extend(ranges.split(","))
with (nov / "SOURCES.sha256").open(encoding="utf-8") as f:
    hashes = {}
    for line in f:
        digest, name = line.rstrip("\n").split("  ", 1)
        if name in wanted:
            if name in hashes:
                raise ValueError("duplicate manifest entry for " + name)
            hashes[name] = digest
for name in sorted(wanted):
    raw = (nov / name).read_bytes()
    digest = sha256(raw).hexdigest()
    if hashes.get(name) != digest:
        raise ValueError("unlisted or changed input " + name)
    lines = len(raw.splitlines())
    for span in wanted[name]:
        ends = [int(x) for x in re.split("[–-]", span)]
        if len(ends) > 2 or not 1 <= ends[0] <= ends[-1] <= lines:
            raise ValueError(f"bad range {name} {span}")
    print(digest, name, ",".join(wanted[name]))
print("OK", len(wanted), "manifest matches with in-bounds ranges, including",
      sum(name.endswith(".lean") for name in wanted), "Lean source files")
