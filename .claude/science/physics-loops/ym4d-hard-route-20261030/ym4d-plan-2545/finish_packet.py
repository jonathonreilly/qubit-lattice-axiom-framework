"""Extract the exact run bodies and audit the packet. Uses only sibling outputs."""
from pathlib import Path
from hashlib import sha256
import re

base = Path(__file__).resolve().parent
plan = base.parent / "next-plan-2545.md"
text = plan.read_text(encoding="utf-8")
assert text.rstrip().splitlines()[-1].startswith("RESULT:")
assert len(re.findall("^RESULT:", text, re.M)) == 1
assert text.count("~~~") % 2 == 0
assert text.count(r"\[") == text.count(r"\]")
assert text.count(r"\(") == text.count(r"\)")
assert list(map(int, re.findall(r"\\tag\{(\d+)\}", text))) == list(range(1,26))
jobs = text.split("## 2 · Full run texts\n",1)[1].split("## 3 · ",1)[0]
briefs = re.findall(r"^### (\w+) · [^\n]+\n\n~~~text\n(.*?)^~~~$",jobs,re.M|re.S)
assert [key for key,_ in briefs] == ["P","0","V","K","S","C","R"]
assert jobs.count("~~~text") == len(briefs)
folder = base / "briefs"
folder.mkdir(exist_ok=True)
for key, body in briefs:
    if key in ("P","V","K","S","R"):
        assert all(body.count(token) == 1 for token in ["G1′ —","G2 —","G3 —"])
    assert not any(word in body for word in ("TODO", "TBD", "PLACEHOLDER"))
    target = folder / (key + ".txt")
    target.write_text(body,encoding="utf-8")
    assert target.read_bytes() == body.encode("utf-8")
    print(key, len(body.split()), "words, exact body")
for stem,log in (("Price","01"),("Circle","04")):
    source = (base / (stem+".lean")).read_text()
    declarations = re.findall(r"^theorem (\w+)",source,re.M)
    names = re.findall(r"^#print axioms (\w+)$",source,re.M)
    assert declarations == names
    assert not re.search(r"\b(sorry|admit|native_decide|axiom)\b",source)
    output = (base / f"lean-{log}.log").read_text()
    assert output in text and "error:" not in output and "sorryAx" not in output
    assert [line.split("'")[1] for line in output.splitlines()] == [stem+"."+name for name in names]
    print(stem, len(names), "theorems, all final axiom lines matched")
for i in range(1,5):
    assert (base / f"process-{i:02d}.log").stat().st_size == 0
    pct = int((base / f"preflight-{i:02d}.log").read_text().split("%")[0].split()[-1])
    assert pct >= 40
report = [plan, *sorted(base.glob("*.lean")), *sorted(folder.glob("*.txt")), base/"lean-01.log", base/"lean-04.log"]
manifest = "".join(sha256(p.read_bytes()).hexdigest()+"  "+p.relative_to(base.parent).as_posix()+"\n" for p in report)
(base/"SHA256SUMS").write_text(manifest)
print("Plan", len(text.splitlines()), "lines, 25 equation tags, one terminal result, SHA-256",manifest.split()[0])
