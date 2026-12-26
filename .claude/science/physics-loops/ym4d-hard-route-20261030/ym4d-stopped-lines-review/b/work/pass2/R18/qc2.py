# quote checker for the table check: (file, line, quote)
import re
L='record/library/'
F='record/FINISH.md'
Q=[
(L+'gap-tnfree-guide-astra62.md',25,'All intervals and decisions are GUIDE only.'),
(L+'gap-tnfree-guide-astra62.md',109,'The fate of the criterion for all sufficiently large tori remains open'),
(L+'gap-tnfree-guide-astra62.md',23,'NO ROOM if any valid held-out (a) lower endpoint exceeds 1'),
(L+'gap-tnfree-guide-astra62.md',103,'1.008, 1.026, 1.035'),
(L+'gap-tnfree-guide-astra62.md',52,'1.143 [1.127, 1.159]'),
(L+'gap-tnfree-guide-astra62.md',65,'1.153 [1.124, 1.182]'),
(F,2112,'this GUIDE deprioritises a TN-free proof row at 51/50'),
(L+'gap-citation-pass-opus.md',144,'inventory L72: not editable'),
(L+'test-registry-check.md',95,'These need registry entries and redo rows under rule 14(d).'),
(L+'gap-obscheck-openai-b-opus.md',39,'The true quenched gap of mu_R at any exterior. L1 is about a lower bound, not about the gap.'),
(L+'gap-dia-fable.md',272,'is open at every beta >= 1 for every single background'),
(L+'gap-boxgap-guide-astra62.md',108,'remain untested'),
(L+'gap-boxgap-guide-astra62.md',108,'Row 1999 already excludes sides at most 8'),
(L+'gap-obscheck-openai-b-opus.md',111,'Listing it under "Ruled out" is not justified by rule 12 (g)'),
(L+'gap-obscheck-openai-b-opus.md',92,'with a separate variance bound'),
(F,2125,'unchecked, they steer nothing until checked'),
(L+'gap-crux-carbon3-check-b-astra62.md',25,'FAILS as printed'),
(L+'gap-crux-carbon3-check-b-astra62.md',33,'would leave an inequality restricted to those cubic slabs to check'),
(L+'gap-crux-carbon3-check-b-astra62.md',53,'thinning identity (9) FAILS'),
(L+'gap-scalelock-astra62.md',254,'at every late cutoff'),
(L+'gap-scalelock-astra62.md',254,'remains open at its identification with a Wilson measurement'),
(L+'gap-approach-eval-neon.md',255,'modified Balaban region-price weight'),
(L+'gap-approach-eval-neon.md',232,'(WRAP-H)'),
(L+'gap-approach-eval-neon.md',259,'extra non-abelian inequality'),
(L+'gap-approach-eval-neon.md',261,'Alternative Rank 3b'),
(L+'gap-crux-skeleton-combined.md',975,'Recommendation: no.'),
(L+'cmteh-fluxbridge-opus.md',195,'(FU-B)'),
(L+'gap-purity-mark-astra62-check-opus.md',104,'full kernels K_f(U,V) evaluated at new crossed endpoint pairs'),
(L+'gap-purity-mark-astra62-check-opus.md',104,'the spectrum of T tested against the projections (6)'),
(L+'gap-purity-mark-astra62-check-opus.md',104,'arguments that use Wilson structure absent from T (x) S'),
(L+'gap-purity-mark-astra62-check-opus.md',104,'anything aimed at the second plug-in ExpClusters'),
(L+'gap-obscheck-weak-astra62.md',48,'**A conditional floor remains live.**'),
(L+'redo-2022-3-check.md',87,'this zero-centred equal-radius window on this one fibre'),
(F,2034,'(rows 1860, 1927)'),
(F,2059,'a stronger target is worse'),
(F,2075,'leaves only'),
(F,2080,'1.19'),
(F,2086,'dead at GUIDE level'),
(F,2087,'dead at GUIDE level'),
(L+'gap-direction-1201-fable.md',38,'can refute'),
(F,2278,'ust avoid'),(F,2279,'ust avoid'),(F,2280,'ust avoid'),(F,2281,'ust avoid'),
(F,2121,'60 edits'),
(L+'gap-obscheck-medium-astra62.md',94,'other tangents'),
(L+'gap-obscheck-medium-astra62.md',94,'local auxiliary variables'),
(L+'cmtew-crux-fable-5-2.md',236,'a theorem needs lower bounds on the purities P_+ and P_v on the intermediate shapes, that is the neutral trace in every magnetic sector'),
(L+'cmtew-crux-fable-5-2-check.md',50,'HOLDS'),
(L+'cmtew-crux-fable-5-2-check.md',51,'HOLDS'),
('review.md',690,'(TN-free) was reopened by check 2020 and closed by the guide 2027'),
('review.md',684,'Quenched form fails at every beta > 1 (check 1983)'),
('review.md',685,'its large-torus fate is open'),
('review.md',685,'Box form dead on numbers'),
('review.md',693,'They were tested later: W6 in 2391/2406, where its uniform form fails'),
('review.md',664,'Rightly stopped (fails its own test)'),
('review.md',689,'was never done'),
('review.md',775,'Registries of rejections and owed reviews'),
('review.md',681,'1968/1971, 1974, 1975/1977'),
('review.md',686,'three polymer criteria and the one-spectator curvature certificate fail there'),
('review.md',688,'2016'),
]
c={}
bad=0
for f,l,q in Q:
    if f not in c: c[f]=open(f,encoding='utf-8').read().split('\n')
    t=c[f][l-1]
    n=lambda x: re.sub(r'\s+',' ',x)
    if n(q) not in n(t):
        bad+=1
        hits=[i+1 for i,x in enumerate(c[f]) if n(q) in n(x)][:6]
        print('BAD',f.split('/')[-1],l,q[:70],'| found at',hits)
print('checked',len(Q),'bad',bad)
