def rep(fn,pairs):
    s=open(fn).read()
    for a,b in pairs:
        n=s.count(a)
        if n!=1: print(fn,'count',n,'for',a[:90]); continue
        s=s.replace(a,b)
    open(fn,'w').write(s)
rep('rest.md',[
 ("- `parts/gap--slow-sectors.md`: lines 390-835 only the first 500 characters or so of each paragraph; lines 835-1070 (requests to checkers) only first sentences.",
  "- `parts/gap--slow-sectors.md`: lines 1-835 only the first 400 to 760 characters of each paragraph, the full paragraph only where I quote it; lines 835-1070 (requests to checkers) only first sentences."),
])
