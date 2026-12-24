import sys,re
for r in sys.argv[2:]:
    print("=== round"+r)
    L=open(f"{sys.argv[1]}/round{r}.md").read().split("\n")
    on=False
    for i,l in enumerate(L,1):
        if l.startswith("## "):
            on=not bool(re.search(r"search|screen|checkpoint|source|prior|contact|evidence only",l,re.I)) 
            print(i,l, "" if on else "[skipped]")
            continue
        if on and l.strip(): print(i,l[:1300])
