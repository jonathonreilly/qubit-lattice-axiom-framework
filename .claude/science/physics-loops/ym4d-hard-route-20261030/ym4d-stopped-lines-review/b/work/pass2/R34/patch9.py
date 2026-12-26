import io
p='R34.md'
t=io.open(p,encoding='utf-8').read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a[:90]); t=t.replace(a,b)
r('''   Fails: "precise enough to start today" (no method is named), "not tried" (M3-C1 SIGN at `library/gap-crux-skeleton-combined.md:777`;
   `library/cmtey-crux-fable.md:473-491`, stopped after one round) and "not the seed under another name" (it is the coupling derivative of the
   defect; the integrated form needs accuracy D^(-4)).''',
'''   Fails: "precise enough to start today" (no method is named), "not tried" (the sign of this difference is leaf M3-C1,
   `library/gap-crux-skeleton-combined.md:777`; its size was the second line of row 2482, `library/cmtey-crux-fable.md:473-491`, stopped after one round) and "not
   the seed under another name" (it is the coupling derivative of the defect, needed to accuracy D^(-4)).''')
r('''   - Left open by the notes and worth a word: 2108 L350-351 and 2120 L77 name cancellation between the two volumes, which holds for every beta. It is leaf M3-C1 (test
     T6) again. 2120's other option,''',
'''   - Left open by the notes and worth a word: 2108 L350-351 and 2120 L77 name cancellation between the two volumes. The identity behind it holds for every beta
     (2108 L49-53). It is the difference of means whose sign is leaf M3-C1 (test T6). Row 2482 took up its size as its second line and stopped after one round
     (`cmtey-crux-fable.md` L470-492); section N3 does not list that. 2120's other option,''')
io.open(p,'w',encoding='utf-8').write(t)
