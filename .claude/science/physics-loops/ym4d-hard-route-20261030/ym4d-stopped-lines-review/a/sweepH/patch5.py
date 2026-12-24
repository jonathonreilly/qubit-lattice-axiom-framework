def rep(fn,pairs):
    s=open(fn).read()
    for a,b in pairs:
        n=s.count(a)
        if n!=1: print(fn,'count',n,'for',a[:90]); continue
        s=s.replace(a,b)
    open(fn,'w').write(s)
rep('data3.py',[
 ("Carries the gap: a massless field fails it on every box (F/outside97c.md:181).","Carries the gap: a massless field fails it (F/outside97c.md:181), because the test would give a rate on all larger tori."),
 ("No. A word search finds OL97c only in S:592, 780-781, 931-933 and in its own file.","No. A word search finds OL97c only in S:592, 780-781, 931-933, in the search note F/outside98.md:81 and in its own file."),
])
