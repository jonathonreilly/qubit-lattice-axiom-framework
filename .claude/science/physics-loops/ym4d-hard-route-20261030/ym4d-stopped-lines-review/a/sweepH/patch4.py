def rep(fn,pairs):
    s=open(fn).read()
    for a,b in pairs:
        n=s.count(a)
        if n!=1: print(fn,'count',n,'for',a[:90]); continue
        s=s.replace(a,b)
    open(fn,'w').write(s)
rep('data1.py',[
 ('"Rounds 30, 35, 40-42, 46, 60, 62. activation30.md (GA30), TR42, AR60, CR62. Still listed open as subcubic-heat (P:1557)."',
  '"Rounds 30, 35, 40-42, 46, 60, 62, 97. activation30.md (GA30), TR42, AR60, CR62. Round 97 added sampling tests for the same number: PE97a (3), TP97b (5) (F/parity97b.md), TG97b (F/thermal97b.md). Still listed open as subcubic-heat (P:1557) and as joint-heat, posterior-parity (S:801, 816)."'),
])
rep('verd.py',[('"logheat":("30-62"','"logheat":("30-62, 97"')])
rep('rest.md',[
 ("The small part files of rounds 128-139 have 28 more. Most repeat joint-heat, force-rate or matched-edge. Those in S are the last steps of the entries «seams», «terminal», «faces», «noisefield», «signed» and «oneform».",
  "Eleven small part files in the same folder have 28 more. Most repeat joint-heat, force-rate or matched-edge. Those in S are the last steps of the entries «logheat», «noise», «signed», «seams», «oneform», «terminal», «faces» and «noisefield»."),
])
