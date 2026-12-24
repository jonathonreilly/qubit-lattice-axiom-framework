import re,sys
def mx(path):
    t=open(path,encoding="utf-8",errors="replace").read()
    tags=[int(x) for x in re.findall(r"tag\{(\d+)\}",t)]
    sec=[int(x) for x in re.findall(r"^#+ (?:§)?(\d+)\.? ",t,re.M)]
    return max(tags) if tags else None, max(sec) if sec else None
def cp(path):
    t=open(path,encoding="utf-8",errors="replace").read()
    tail=t[-9000:]
    return max([int(x) for x in re.findall(r"\((\d{2,4})\)",tail)] or [0])
base="./"
for d,f in [("ym4d-fresh-attack-astra63","build.md"),("ym4d-method-transfer-astra63","transfer.md"),("ym4d-method-transfer-1214-astra63","transfer.md"),("ym4d-two-slab-astra63","solution.md"),("ym4d-two-slab-b-astra63","solution.md"),("ym4d-cube-attack-astra63","solution.md"),("ym4d-link-cov-astra63","solution.md")]:
    print(d,"main file max tag, section:",mx(base+d+"/"+f),"| checkpoint tail max number:",cp(base+d+"/CHECKPOINT.md"))
