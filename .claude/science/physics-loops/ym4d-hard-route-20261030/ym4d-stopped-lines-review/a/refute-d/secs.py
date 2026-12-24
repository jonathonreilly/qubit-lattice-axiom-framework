import re
for d,f in [("ym4d-two-slab-b-astra63","solution.md"),("ym4d-cube-attack-astra63","solution.md"),("ym4d-link-cov-astra63","solution.md"),("ym4d-two-slab-astra63","solution.md")]:
    s=open(d+"/"+f,encoding="utf-8",errors="replace").read()
    c=open(d+"/CHECKPOINT.md",encoding="utf-8",errors="replace").read()
    hs=[int(x) for x in re.findall(r"^#+ (?:§)?(\d{1,3})[.\s]",s,re.M)]
    cs=[int(x) for x in re.findall(r"§+\s?(\d{1,3})",c)]
    print(d,"| headings in main file up to",max(hs) if hs else None,"| sections named in checkpoint up to",sorted(set(cs))[-8:])
    print("   last lines of main file:",repr(s[-260:]))
