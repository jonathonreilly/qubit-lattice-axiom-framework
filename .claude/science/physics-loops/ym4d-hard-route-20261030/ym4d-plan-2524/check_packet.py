"""Local consistency and file-integrity checks only. No proof calculations."""
from hashlib import sha256
from pathlib import Path
import re
import sys

folder = Path(__file__).resolve().parent
root = folder.parent
report = root / "next-plan-2524.md"
s = report.read_text()
bodies = re.findall(r"^### (0|I|D|U|C|P) · [^\n]+\n\n~~~text\n(.*?)\n~~~$", s, re.M | re.S)
assert [key for key, body in bodies] == ["0", "I", "D", "U", "C", "P"]
assert s.startswith("**Expert prompt")
assert s.splitlines()[-1].startswith("RESULT:") and s.count("RESULT:") == 1
assert s.count(r"\[") == s.count(r"\]") and s.count(r"\(") == s.count(r"\)")
assert s.count("~~~") == 14
for key, body in bodies:
    target = folder / (key + ".txt")
    data = (body + "\n").encode()
    if "--sync" in sys.argv:
        target.write_bytes(data)
    assert target.read_bytes() == data
    if key in ["I", "D", "U", "P"]:
        assert body.startswith("G1' Interface") and "\nG2 " in body and "\nG3 " in body
    if key == "I":
        assert "lambda > 2(5+M)" in body and "B_M(b)" in body and "A_M(b)" not in body
    print(key, "identical to dispatch block,", len(body.split()), "words")
lean = (folder / "Window.lean").read_text()
assert lean == (folder / "check4.source").read_text()
named = re.findall(r"^theorem (\w+)", lean, re.M)
assert named == re.findall(r"^#print axioms (\w+)", lean, re.M)
assert not re.search(r"\b(sorry|admit|native_decide|axiom)\b",lean)
log = (folder / "check4.log").read_text()
assert re.findall(r"^'Window2524\.(\w+)'", log, re.M) == named
assert not re.search(r"sorryAx|error|warning",log)
assert len(log.splitlines()) == len(named) and log in s
for n in (2,3):
    assert log.startswith((folder / f"check{n}.log").read_text())
print("final Lean source matches run 4,",len(named),"named theorems with axiom reports, final log verbatim")
lane = root / ".claude/science/physics-loops/ym4d-hard-route-20261030"
nov = root / "_releases/OpenAI-YM-20261104/lean/YangMills"
primary = [lane / name for name in ("GOAL.md", "FINISH.md", "ym4d-fresh-attack-astra63/build.md",
   "committee-Y/opus/index.md", "library/cmtev-skeleton-r1.md", "library/cmtev-contract-r8.md",
   "library/assembly-status.md", "library/test-registry.md", "library/cmteq-owner-decisions-neon.md",
   "library/next-plan-2514-astra63.md", "library/next-plan-2514-astra63-check.md",
   "library/prior/openai-dec-methods-astra63-check.md", "library/plan-A-astra63-check.md",
   "library/plan-B-astra63-check.md", "library/plan-F-reopened-astra63-check.md")]
for name in ("R-astra63", "T-astra63", "S-plus-astra63", "repair-T-fable"):
    for suf in ("","-check"):
        primary.append(lane / f"library/plan-2514-{name}{suf}.md")
primary += [nov / (name + ".lean") for name in ("PerturbativeMatching", "Existence",
   "CorrelationHierarchy", "VacuumReconstruction", "Wightman")]
primary.append(root / "_astra-thread/.claude/science/physics-loops/ym4d-gap-20261215/parts/gap.md")
packet = [report] + sorted(p for p in folder.rglob("*") if p.is_file() and p.name not in
    ("manifest.sha256", "packet.log", "checkpoint.md") and not p.name.startswith("."))
def digest(path):
    h = sha256()
    with path.open("rb") as source:
        for block in iter(lambda: source.read(1024*512),b""):
            h.update(block)
    return h.hexdigest()
manifest = "".join(digest(f) + "  " + str(f.relative_to(root)) + "\n" for f in packet + primary)
path = folder / "manifest.sha256"
if "--sync" in sys.argv:
    path.write_text(manifest)
assert path.read_text() == manifest
print(len(primary),"staged source files and",len(packet),"packet files in manifest")
print("Packet structure OK. The analytic claims require the different-model check.")
