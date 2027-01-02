"""Validate the dispatch copies and finite receipt bookkeeping. No mathematics."""
from pathlib import Path
import re, hashlib
here=Path(__file__).resolve().parent
doc=(here.parent / "next-plan-2564.md").read_text()
assert doc.startswith("# Expert prompt")
parts = re.findall(r"^### (P|0|S|C|R) · [^\n]*\n\n```text\n(.*?)```",doc, re.M|re.S)
assert [name for name,_ in parts]==["P","0","S","C","R"]
for name,body in parts:
    assert body == (here/"briefs"/(name+".txt")).read_text()
    print(name,len(body),"matching characters")
for stem,log in [("Window","window-2.log"),("Pin","pin-3.log")]:
    src=(here/(stem+".lean")).read_text()
    assert not re.search(r"\b(sorry|native_decide|admit|axiom)\b",src)
    names=re.findall(r"^theorem (\w+)",src,re.M)
    assert names == re.findall(r"^#print axioms (\w+)",src,re.M)
    receipt=(here/log).read_text()
    assert receipt in doc
    got=re.findall(r"^'"+stem+r"\.(\w+)' depends on axioms: \[(.*?)\]$",receipt,re.M)
    assert names == [k for k,v in got]
    assert len(got)==len(receipt.splitlines())
    assert all(set(v.split(", ")) <= {"propext","Classical.choice","Quot.sound"} for k,v in got)
    print(stem,len(names),"matching receipts",hashlib.sha256(src.encode()).hexdigest())
assert (here/"window-1.log").read_text() in doc
assert doc.count('```')%2==0
assert doc.count(r'\[')==doc.count(r'\]')
assert doc.count(r'\(')==doc.count(r'\)')
assert doc.rstrip().splitlines()[-1].startswith("RESULT:")
print("Report bytes",len(doc.encode()),"SHA256",hashlib.sha256(doc.encode()).hexdigest())
