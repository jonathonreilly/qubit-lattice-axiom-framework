import io,re
L='record/library/'
RV='review.md'
def lines(p): return io.open(p,encoding='utf-8').read().split('\n')
C={}
def get(p,a,b):
    if p not in C: C[p]=lines(p)
    return re.sub(r'\s+',' ',' '.join(C[p][a-1:b]))
def norm(x): return re.sub(r'\s+',' ',x)
T=[
(RV,23,25,"The seed itself"),(RV,23,25,"2252"),(RV,23,25,"2319"),(RV,23,24,"its neutral or electric half, or a condition that implies one of them"),
(RV,120,120,"for every b from beta on and heights s up to exp(sqrt(beta))"),
(RV,507,508,"for s up to exp(sqrt(beta)) and every b from beta on"),
(RV,604,604,"what it would have to deliver is equivalent to the neutral gap (rows 2252, 2263)"),
(RV,706,706,"what is missing there is the neutral half of the seed (2252, 2263)"),
(RV,741,741,"rows 2252 and 2263 give the reason that holds"),
(RV,215,215,"Rows 2453 and 2456 claim it"),
(RV,760,760,"It is not sufficient for the seed, because nothing bounds the number of levels"),
(RV,761,761,"a bounded number of slow levels"),
(RV,74,75,"So a proof must use the cubic shape. This excludes correlation inequalities that do not see the shape"),
(RV,127,128,"The wall stiffness does not see neutral states"),
(RV,738,738,"the wall stiffness does not see neutral states"),
(RV,211,211,"The obstruction covers product references only"),(RV,211,211,"A joint reference escapes it"),
(RV,711,711,"a joint Gaussian reference for all loops"),
(RV,133,133,"At height exp(sqrt(beta)) the box is still cold, so the seed is false there (ARGUED)"),
(RV,128,129,"the estimate it would pass through, a neutral gap on four fixed boxes, is not even enough for the seed"),
(RV,753,753,"Every term is priced except the slow signed covariance"),
(RV,754,754,"2331"),(RV,761,761,"2283"),
(RV,769,769,"Only the finest step is reduced to a signed slow covariance"),
(RV,740,740,"L306"),(RV,173,173,"2339"),
(RV,126,126,"so to leading order (9) also holds in a theory without a gap"),
(RV,71,72,"at one physical size on all fine cutoffs"),(RV,80,80,"infinitely many cutoffs"),
(RV,74,74,"For U(1) it is a theorem on every shape"),(RV,755,755,"2336"),
(RV,165,165,"2314"),(RV,168,168,"2313"),(RV,169,169,"2319"),(RV,213,213,"2269"),(RV,219,219,"2313"),(RV,221,221,"2335"),
(RV,739,739,"2269"),(RV,742,742,"2292"),(RV,764,764,"2319"),
(L+'cmteh-nexito-astra62.md',139,146,"First unproved step on this route"),
(L+'cmteh-nexito-astra62.md',169,171,"cutoff-independent neutral gap in physical units on these four fixed physical boxes"),
(L+'cmteh-nexito-astra62.md',206,206,"was neither proved nor refuted"),
(L+'cmteh-nexito-astra62.md',25,25,"Local log-affinity therefore fails to pass to these mixtures"),
(L+'cmtem-spatial-trace.md',234,243,"cutoff-uniform zero-momentum gap on the fixed physical cube"),
(L+'cmtem-spatial-trace.md',311,314,"scale-moving step"),
(L+'cmtel-wallrunning.md',178,183,"s=q="),
(L+'cmtel-wallrunning.md',186,186,"stronger than the single endpoint inequality (14)"),
(L+'cmtel-wallrunning.md',200,200,"remains open"),
(L+'cmtek-crossover-openai.md',234,240,"The first estimate I cannot prove"),
(L+'cmtek-crossover-openai.md',250,250,"the positive decrement in (14) fails"),
(L+'cmtek-crossover-openai.md',252,252,"The spectator lacks the exact Wilson fact"),
(L+'cmtek-crossover-openai.md',95,95,"^{1/8}"),
(L+'cmtek-crossover-openai.md',306,306,"The first unproved step is the pinned one-wall stiffness decrement (14)"),
('record/ym4d-exercise-1208/committee-snapshot/carbon/B-carbon.md',167,167,"suffices for `CubicSeed` across **all** neutral and charged sectors"),
(L+'cmtek-slow-levels.md',181,190,"four shapes B_j"),(L+'cmtek-slow-levels.md',205,212,"the count from the anchor"),
(L+'cmtek-checkslowlevels-astra62.md',38,38,"on each shape"),(L+'cmtek-checkslowlevels-astra62.md',257,257,"bounds the exact and truncated slow-level counts"),
(L+'cmtei-periodicflux-astra62.md',248,248,"More generally, if"),
(L+'cmtei-periodicflux-astra62.md',83,85,"at every finite spatial shape"),
(L+'cmtei-su2fluxorder-astra62.md',190,190,"a coefficient compatible with the available decay of $D_s(P)$ would also suffice"),
(L+'cmtei-su2fluxorder-astra62.md',181,181,"lies outside the cubic quantifiers"),
(L+'cmtej-flux-average.md',15,15,"with explicit uniform constants"),(L+'cmtej-flux-average.md',203,203,"with explicit uniform constants"),
(L+'cmtej-loop-transfer.md',126,126,"recodings that change which variables carry the correlation"),
(L+'cmtei-formLnoise-astra62.md',196,196,"A nonlinear map mixing a tested shell with its complement"),
(L+'cmtei-noisevertex-opus.md',49,49,"standard Gaussian on all fine noises"),
(L+'cmtei-noisevertex-opus.md',99,99,"Theorem 1"),(L+'cmtei-noisevertex-opus.md',136,136,"Theorem 3"),(L+'cmtei-noisevertex-opus.md',158,158,"Exact fine-shell transport"),
('record/ym4d-method-transfer-astra63/transfer.md',1988,2004,"\\tag{66}"),
('record/ym4d-method-transfer-astra63/transfer.md',7416,7462,"\\tag{392}"),('record/ym4d-method-transfer-astra63/transfer.md',7416,7462,"\\tag{395}"),
('record/ym4d-method-transfer-astra63/transfer.md',8440,8445,"\\tag{453}"),
('record/ym4d-method-transfer-astra63/transfer.md',8447,8447,"supplies **(TC)**"),
(L+'cmteg-windingcol-opus.md',245,279,"The physical endpoint"),(L+'cmteg-windingcol-opus.md',403,405,"uniform free-boundary unit-cube"),
(L+'cmteg-windingcol-opus.md',344,346,"clustering statement at the physical scale"),(L+'cmteg-windingcol-opus.md',405,406,"decay of the Möbius-connected footprint terms"),
(L+'cmtep-boundary-influence.md',149,156,"1/1000"),(L+'cmtep-boundary-influence.md',302,309,"a cleaner statement of it"),(L+'cmtep-boundary-influence.md',302,310,"progress on the estimate"),
(L+'cmtep-boundary-influence.md',89,96,"decide which holds"),
(L+'cmtej-cruxledger-anthropic.md',56,72,"SU(5) and SU(6)"),(L+'cmtej-cruxledger-anthropic.md',74,104,"two kinds of proof only"),(L+'cmtej-cruxledger-anthropic.md',152,157,"the ultraviolet anchor"),
(L+'cmtel-october-anchor.md',289,291,"Hypothesis (TC)"),(L+'cmtel-october-anchor.md',344,346,"do not determine Delta_{N,P} to O(1)"),
(L+'cmtel-october-anchor.md',268,274,"slopesAgree"),
(L+'cmtel-check-crossover.md',187,196,"negative and (L) gives loss > d_m"),
(L+'cmteq-low-energy-complement.md',143,143,"the small-volume obstruction stays ARGUED"),(L+'cmteq-low-energy-complement.md',124,124,"no partition-function form that I found"),
(L+'cmteq-low-energy-complement.md',143,143,"No Monte Carlo of twist ratios"),
(L+'cmtep-periodic-return-tail.md',77,77,"the cheapest quantity to sample first"),(L+'cmtep-periodic-return-tail.md',108,108,"No sampling was done"),
(L+'cmtew-crux-fable-5-2.md',192,192,"(1/8) sum_v z_v = (1 + theta^neu)/(1 + theta_3(D))"),
('record/ym4d-fresh-attack-astra63/build.md',6417,6417,"Corollary 125"),('record/ym4d-fresh-attack-astra63/build.md',16541,16541,"Theorem 475"),
]
bad=0
for p,a,b,q in T:
    if norm(q) not in get(p,a,b):
        bad+=1; print('MISS',p,a,b,'::',q); 
print(len(T),'checked,',bad,'missing')
