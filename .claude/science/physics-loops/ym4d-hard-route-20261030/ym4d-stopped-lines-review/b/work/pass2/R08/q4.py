import io,re
def norm(t): return re.sub(r'\s+',' ',t.replace('**','').replace('$','').replace('`',''))
B='record/'
CS=B+'ym4d-exercise-1208/committee-snapshot/'
chk=[
('review.md','(S) false at small coupling as stated'),
('review.md','Proved only for beta < 1/3'),
('review.md','a pinned response with no gauge analogue on file'),
('review.md','no gap consumer'),
('review.md','so signed sums save nothing there'),
('review.md','conditional on the seed'),
('review.md','so these are not needed for a gap'),
('review.md','Limits of the statement'),
('review.md','The step to the October family uses more October statements, (439) and (445)'),
(CS+'R-opus/report.md','Stand-alone stiffness exits fail (row 2241 Theorem K, CHECKED by 2254).'),
(CS+'K-opus/brief-crossover.txt','Stiffness hypotheses on all profiles or all pins (row 2241 Theorem K, checked by 2254).'),
(CS+'L-opus/report.md','It has no exit (Theorem K checked; 2252).'),
(CS+'N-opus/report.md','Typical-field forms meet Theorem K.'),
(CS+'M-opus/report.md','no stiffness bound over all coupling profiles exits'),
(B+'library/cmteh-checkmixture-astra62.md','A single homogeneous law at all pins, (b1), does not supply the component premise.'),
(B+'library/cmtev-skeleton-r1.md','Scope: the selected volume-first scalar hierarchy'),
(B+'library/cmtev-skeleton-r1.md','The existing S9 theorem ends at the scalar sector.'),
(B+'library/cmtei-checkthermalport-opus.md','FAILS as an identification'),
(B+'library/cmteg-localweight-fable.md','is the continuum gap of this one vector'),
(B+'library/cmteg-shortstep-fable.md','neither proved nor refuted'),
(B+'library/cmteg-shortstep-fable.md','at rough pins not even a Gaussian value is on record'),
(B+'FINISH.md','No stiffness hypothesis works as a stand-alone exit'),
(B+'library/cmteg-exit-opus.md','So no stiffness hypothesis (flat walls, all pins or typical pins, any normalization) can imply the entrance on that class'),
(B+'ym4d-method-transfer-astra63/transfer.md','It does not need (445), the other direction of the October length comparison.'),
]
for f,q in chk:
    L=io.open(f,encoding='utf-8',errors='replace').read().split('\n')
    hits=[i+1 for i in range(len(L)) if norm(q) in norm(L[i])]
    if not hits:
        hits=['%d-%d'%(i+1,i+3) for i in range(len(L)-2) if norm(q) in norm(' '.join(L[i:i+3]))][:2]
    print('OK ' if hits else 'NO ',f.split('/')[-2]+'/'+f.split('/')[-1] if '/' in f else f,hits[:4],q[:70])
