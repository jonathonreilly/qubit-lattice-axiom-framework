"""Extract the ready-to-send 2579 bodies, pin evidence, and check handoff integrity."""
from pathlib import Path
import hashlib
import re
D = Path("ym4d-plan-2579")
P = Path("next-plan-2579.md")
L = Path(".claude/science/physics-loops/ym4d-hard-route-20261030")
B = L / "library"
N = Path("_releases/OpenAI-YM-20261104/lean/YangMills")
YM = N.parent / "YM"
def digest(f):
    h = hashlib.sha256()
    with f.open("rb") as src:
        for block in iter(lambda: src.read(2**18), b""):
            h.update(block)
    return h.hexdigest()
def manifest(path, sources):
    files=sorted(set(sources))
    path.write_text("".join(f"{digest(f)}  {f}\n" for f in files))
    print(path.name, len(files), "files")
def source_file(name):
    if name == "W.lean": return D / name
    if name.startswith("LANE/"): return L / name[len("LANE/"):]
    if name.startswith("library/") or name in ("FINISH.md","GOAL.md"): return L / name
    if name.endswith(".lean"):
        return (YM if name.startswith(("OS/", "Phase/")) else N) / name
    return B / name
s=P.read_text()
assert s.splitlines()[-1].startswith("RESULT:") and s.count("RESULT:")==1
assert all(s.count(x)==s.count(y) for x,y in ((r"\(",r"\)"),(r"\[",r"\]"),("{","}")))
assert "TODO" not in s and "PLACEHOLDER" not in s
section=s.split("## 2. Sendable bodies",1)[1].split("## 3. Rules after the returns",1)[0]
texts=re.findall(r"^### ([A-Z0-9]) · [^\n]+\n\n~~~text\n(.*?)^~~~$", section, re.S|re.M)
assert [t[0] for t in texts]==list("W0LUCNR")
out=D/"briefs"
out.mkdir(exist_ok=True)
items=[]
for id_,text in texts:
    if id_ in "WLUR": assert all(x in text for x in ["G1′","G2.","G3."])
    f=out/(id_+".txt")
    assert text.strip() and text.endswith("\n")
    f.write_text(text)
    assert f.read_bytes()==text.encode()
    items.append(f)
    print(id_,len(text.split()),"words, body matches")
assert len(list(out.glob("*.txt")))==len(items)
for tag,code in [("W01","W"),("Pow01","Powers")]:
    file=D/(code+".lean")
    assert file.read_bytes()==(D/(tag+".source")).read_bytes()
    assert (D/(tag+".exit")).read_text().strip()=="0"
    log=(D/(tag+".log")).read_text()
    assert log in s
    a=file.read_text()
    assert not re.search(r"\b(native_decide|sorry|axiom|admit)\b",a)
    names=re.findall(r"^theorem (\w+)",a,re.M)
    assert names==re.findall(r"^#print axioms (\w+)",a,re.M)
    assert names==re.findall(r"^'\w+\.(\w+)' (?:depends on axioms|does not depend on any axioms)",log,re.M)
    assert not (D/(tag+"-inventory.log")).read_bytes()
    pf=(D/"preflight.log").read_text()
    m=re.search(r" "+tag+r" free=(\d+)% lsof=(\d+) lean=(\d+)",pf)
    assert m and int(m[1])>=40 and int(m[2])>1 and int(m[3])==0
    print(tag,len(names),"theorems, source, preflight, exit and receipt match")
pins=set()
length={}
for name,lines in re.findall(r"([\w./-]+\.(?:md|lean)):(\d[0-9,–-]*)",s):
    f=source_file(name)
    if f not in length:
        length[f]=sum(1 for x in f.open())
    hi=max(int(v) for v in re.findall(r'\d+',lines))
    assert hi<=length[f],(f,hi,length[f])
    if f.parent != D: pins.add(f)
print(len(pins),"named staged files with numeric references checked for existence and range")
r8=B/"cmtev-contract-r8.md"
assert digest(r8)=="4a527a761560b4b5e5fa822d74d0c0dd1a409834c079bdf6c975b5ad81357f11"
assert digest(r8) in (L/"GOAL.md").read_text()
print("contract pin matches GOAL")
pins.update(B/n for n in ("plan-2569-E-astra63-check.md","plan-2514-T-astra63-check.md"))
pins.update([L/"ym4d-plan-2569/P-2576/preflight.zsh", *D.glob("web-*/*.json")])
manifest(D/"sources.sha256",pins)
manifest(D/"handoff.sha256",[P,*items,*[f for f in D.iterdir() if f.is_file()
    and f.name not in ("verification.log","handoff.sha256","checkpoint.md")]])
print("Package checks passed. No verdict on the mathematics.")
