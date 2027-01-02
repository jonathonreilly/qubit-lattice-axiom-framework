def rep(fn,pairs):
    s=open(fn).read()
    for a,b in pairs:
        n=s.count(a)
        if n!=1: print(fn,'count',n,'for',a[:90]); continue
        s=s.replace(a,b)
    open(fn,'w').write(s)
rep('rest.md',[
 ("- I found none that rests on an error that was identified later.\n",
  "- I found none that rests on an error that was identified later.\n- The nearest case is entry «doubling». Round 132i narrowed the test to a power that is too small. The thread found this itself and retired the narrow test. The wider range named in round 129i was then not taken up again. No text says that it was refuted.\n"),
 ("172i, 176i, 178i, and parts of 132i, 138i, 145.","172i, 176i, 178i, and parts of 122i, 125i, 129i, 132i, 138i, 145."),
])
rep('sum12.md',[
 ("Rounds are numbered as in the thread; some numbers carry an \"i\".","There are 60 entries, because the thread changed direction often. Rounds are numbered as in the thread; some numbers carry an \"i\"."),
])
