import re
R='record/'; L=R+'library/'; C=R+'ym4d-exercise-1208/committee-snapshot/'
S='work/pass2/R36/review-snapshot2.md'
T56=R+'ym4d-method-transfer-astra63/transfer.md'; B53=R+'ym4d-fresh-attack-astra63/build.md'
T63=R+'ym4d-method-transfer-1214-astra63/transfer.md'; FB=R+'ym4d-fresh-attack-b-astra63/build.md'
items=[
(S,792,792,'what they leave is again the seed'),(S,792,792,'The part seen by the grid is bounded uniformly'),(S,792,792,'Rightly parked'),
(L+'cmtel-cylinder-splitting.md',229,229,'at one fixed aspect'),(L+'cmtel-cylinder-splitting.md',25,30,'Choose one integer'),
(L+'cmtel-cylinder-splitting.md',32,32,'passes the fixed-aspect fold for sufficiently large fixed'),(L+'cmtel-cylinder-splitting.md',88,93,r'\rho_k=o(D^{-N})'),
(T56,3733,3737,r'\tag{172}'),(T56,3738,3742,r'\tag{173}'),(T56,10283,10286,r'\tag{548}'),(T56,9963,9963,r'This says nothing comparable about \(m=1\)'),
(B53,13020,13023,r'\tag{794}'),(B53,16541,16543,r'\tag{1000}'),(B53,12983,12988,r'\tag{790}'),
(S,788,788,'or need beta <= 1/(96 D^4)'),(L+'cmtej-neutral-volume.md',5,5,r'1/(96D^4)'),(L+'cmtej-neutral-volume.md',220,220,r'1/(96D^4)'),
(L+'cmtej-neutral-resolution.md',150,159,r'0<\beta<1/18'),(L+'cmtej-neutral-resolution.md',228,228,r'0<\beta<1/18'),
(S,171,171,'The conclusion is the neutral half in a weak form'),(L+'cmtei-boxgap-fable.md',124,125,'With h and r\' free, this statement is scale-blind. It does not carry the gap.'),
(L+'cmtei-boxgap-fable.md',132,140,'expected to hold at every r'),(S,193,193,'A first gap on a fixed physical box'),
(S,787,787,'No upper bound on W'),(L+'cmtel-cylinder-splitting.md',15,15,r'\theta(D)\le C=\exp(S_0 r^4/8)-1'),(L+'cmtei-boxgap-fable.md',97,97,'p_0 >= e^{-a}'),
(S,74,74,'the sign of one integral'),(L+'cmtei-su2fluxorder-astra62.md',185,185,'The remaining unit-coefficient claim is the single integrated sign'),
(S,124,124,'It is stronger than what row 2298 asks for'),(L+'cmtel-checkwallrunning-opus.md',237,239,'should say "sufficient for"'),(C+'codex-M/report.md',31,31,'Strictness of that implication is unknown'),
(L+'cmtel-wallrunning.md',186,186,'stronger than the single endpoint inequality (14)'),
(S,62,62,'For Z_2 and U(1) at every coupling and size (row 2257, Theorem A)'),(L+'cmtei-su2fluxorder-astra62.md',166,172,'a correction for multiple pinned slices'),
(S,64,65,'The termwise version and the pointwise version are false'),(L+'cmtei-su2fluxorder-astra62.md',19,23,r'\beta=L^{32L}'),(L+'cmtei-su2fluxorder-astra62.md',19,19,'L=100P^4'),
(L+'cmtei-periodicflux-astra62.md',94,101,r'\tag{9}'),(L+'cmtei-periodicflux-astra62.md',120,125,r'8L\log(1/h(a))/\kappa'),
(S,196,196,'The estimate itself is where row 2322 left it'),(S,196,196,'It is one more form of the seed'),
(R+'FINISH.md',2625,2625,'HOLD 34, FAIL 0'),(L+'plan-2514-R-astra63.md',175,181,r'\tag{10}'),(L+'plan-2514-R-astra63.md',173,173,r'\(O(1/w)\)'),
(L+'plan-2514-R-astra63.md',372,376,r'\tag{21}'),(L+'plan-2514-R-astra63.md',388,388,'Thus spatial sparsity and disjointness cannot give any strict contraction of all such overlaps in the norm that enters R'),
(T56,29512,29512,'In particular a gap is equivalent to'),(L+'cmteq-owner-decisions-neon.md',29,29,'could bypass finite-volume dark states'),
(FB,4002,4004,r'\tag{AQ.1}'),(FB,4249,4251,r'\tag{AU.3}'),(B53,34656,34670,r'\tag{2229}'),(B53,34656,34656,'Theorem 1049'),
(S,242,242,'One reason stands: the covariance of the retained links is unpaid'),(S,773,773,'the covariance of the retained links is unpaid'),
(S,804,804,'The reasons given are mathematical and hold as far as they go'),(L+'cmteq-owner-decisions-neon.md',26,26,'no gap consumer'),(L+'next-plan-2569-astra63-check.md',151,151,'no longer applies'),
(S,243,243,'that is the wrong test'),(S,41,41,'Two steps that look open'),(S,25,25,'Rows 2252 and 2319 ended at something weaker'),(S,43,43,'lists every such case I found'),
(T56,3947,3951,r'\tag{183}'),(T56,4437,4440,r'\tag{214}'),(B53,16185,16188,r'\tag{982}'),(L+'cmtei-neutralslice-opus.md',438,442,r'\tag{8.1}'),
(L+'cmtei-neutralslice-opus.md',444,444,'the coarse-matrix bound'),(C+'codex-K/brief-neutral-seed.txt',10,11,'at most 1/3 suffices'),(C+'codex-K/brief-neutral-seed.txt',10,10,'Tr M-lambda_max(M)'),
(S,195,195,'What a neutral seed gives'),(L+'cmtej-neutralprop.md',232,232,'EV-STEP'),(L+'cmtej-checkneutralprop-astra62.md',86,86,'Identifying it with the publicly selected actor'),
(L+'cmtev-skeleton-r1.md',105,105,'Identification with the selected phase OPEN'),(T63,6446,6457,r'\tag{424}'),(L+'opus56-free-b.md',152,155,'Theorem N'),(T63,7903,7903,'I did **not** get this particular constant'),
(S,789,789,'One-cube neutral seed N(r)'),(L+'cmteq-owner-decisions-neon.md',16,16,'or if a new-model crux builds a neutral-only route needing follow-up'),
(R+'FINISH.md',2571,2571,'gpt-6.3-astra'),(L+'cmtew-crux-carbon.md',386,388,r'\frac{\pi^2}{2}\beta'),
(C+'carbon2/B-carbon.md',186,191,'Repair 1'),(C+'R-opus/report.md',232,241,'it stops at the top of the band'),(C+'R-opus/report.md',236,236,'it stops at the top of the band'),
(L+'cmteh-opencrux-fable.md',61,62,'It is a filter for the M1 failure mode only.'),(L+'cmteh-opencrux-fable.md',163,168,'FAIL'),(L+'cmteh-opencrux-fable.md',190,190,'There is no slack'),
(R+'ym4d-exercise-1208/fable/EXERCISE.md',477,482,'Theorem T'),(R+'ym4d-exercise-1208/fable/EXERCISE.md',670,670,'4.04'),(L+'cmteu-campaign.md',65,65,'with no slack'),
(S,738,738,'A joint reference'),(L+'cmtej-compact-block.md',240,240,'one must integrate or recode the surviving rungs'),(L+'cmtej-compact-block.md',164,164,'A different correlated reference on the surviving rectangular holonomies'),
(S,779,779,'2288'),(L+'cmtej-replica-response.md',209,209,'before any use'),
(S,82,83,'What a proof would give'),(L+'cmtei-periodicflux-astra62.md',248,248,r'H\le1/18003'),
(L+'cmtej-signed-stiffness.md',15,15,'First unproved step'),(L+'cmtej-flux-average.md',214,214,'GUESSED'),(S,346,346,'no four-dimensional number in between'),
]
norm=lambda s: re.sub(r'\s+',' ',s)
bad=0; cache={}
for p,a,b,q in items:
    if p not in cache: cache[p]=open(p,encoding='utf-8',errors='replace').read().split('\n')
    t=norm(' '.join(cache[p][a-1:b]))
    if norm(q) not in t:
        bad+=1
        hits=[i+1 for i,l in enumerate(cache[p]) if norm(q) in norm(l)]
        print('MISS',p,a,b,repr(q),'found at',hits[:6])
print(len(items),'checked,',bad,'missing')
