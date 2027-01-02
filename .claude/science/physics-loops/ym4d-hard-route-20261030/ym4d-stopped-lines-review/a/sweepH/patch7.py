def rep(fn,pairs):
    s=open(fn).read()
    for a,b in pairs:
        n=s.count(a)
        if n!=1: print(fn,'count',n,'for',a[:90]); continue
        s=s.replace(a,b)
    open(fn,'w').write(s)
rep('data1.py',[
 ('MW54 (5) narrows it to one momentum component',
  '"+q("F/slice54.md",78,"For the Wilson law, control localization in direction 1 of a cut representative of a near-extremizing sequence, with error in the loss form.")+" MW54 (5) narrows it to one momentum component'),
])
rep('rest.md',[
 ("{{F/modulated54.md|84|In particular (5) remains an unproved Wilson estimate.}} No method.",
  "{{F/modulated54.md|84|In particular (5) remains an unproved Wilson estimate.}} The thread does sketch a way in: a strict saving is proved for readings supported in one strip, so it would be enough to localize a nearly extremal sequence in one strip (F/slice54.md:78, F/axcrit55.md:90). But that localization is the gap again: {{F/slice54.md|78|Such localization is unproved. Unrestricted spatial wave packets are an explicit danger.}} For photons the nearly extremal states are such spread-out packets. Round 55 adds that the saving on a strip does not survive waiting (G:236)."),
])
