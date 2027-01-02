# quote checker: tuples (file, line, quote) -> OK / where found
import io,re
R="record/"
def L(f):
    return io.open(R+f,encoding='utf-8',errors='replace').read().split('\n')
C={}
def norm(t): return re.sub(r'[\s`*]+',' ',t).strip()
T=[
("library/ladders/SU2.md",75,"local methods cap near 1.0"),
("FINISH.md",1983,"DROPPED"),
("FINISH.md",1688,"no row; this is the missing tool"),
("library/gap-direction6-fable.md",227,"no row; this is the missing tool"),
("library/gap-direction6-fable.md",227,"none above the Dobrushin range"),
("library/gap-direction6-fable.md",81,"1.0109"),
("library/gap-band-direction5-fable.md",168,"1.0109"),
("library/gap-wmix-solve-neon.md",35,"1.0109"),
("library/gap-wmix-solve-neon.md",408,"1.0109"),
("library/gap-l3-direction-fable.md",350,"WALL A"),
("library/gap-l3-direction-fable.md",369,"WALL A caps every small-block and layer verification below 1.0109"),
("library/gap-k2-tool-design-fable.md",220,"1.0109"),
("library/gap-next-carbon.md",17,"polymer expansions diverge"),
("library/gap-next-carbon.md",30,"836"),
("FINISH.md",2012,"with every weak design on file dead"),
("FINISH.md",2034,"each already have a proved kill test against them in their present forms"),
("FINISH.md",1937,"BG-SD-FLOW is DEAD for the straight pin at every s"),
("FINISH.md",1825,"HOLD"),
("library/ladders/RANK.md",11,"HOLD"),
("FINISH.md",1803,"HOLD"),
("library/ladders/LOCAL.md",12,"HOLD"),
("FINISH.md",2080,"alive only below about beta 1.19"),
("FINISH.md",2086,"dead at GUIDE level for pattern a"),
("FINISH.md",2087,"dead at GUIDE level"),
("FINISH.md",2112,"this GUIDE deprioritises a TN-free proof row at 51/50"),
("library/gap-direction-1201-fable.md",38,"NO ROOM at 51/50"),
("FINISH.md",2069,"not from a quenched layer gap uniform over exteriors"),
("FINISH.md",2077,"a quenched layer certificate uniform over exteriors fails at every beta > 1"),
("FINISH.md",2077,"no criterion that reads the linear edge works at beta >= 1"),
("FINISH.md",2075,"this leaves only arguments that use transition regularity together with a volume-uniform (multi-scale) mechanism"),
("library/gap-gbn-fable.md",130,"row 2014"),
("FINISH.md",1732,"STOPPED"),
("FINISH.md",1739,"a judgement from the record, not a theorem"),
("FINISH.md",1903,"DROP S1 as a proof target"),
("FINISH.md",2059,"strictly stronger than (PUR-io)"),
("FINISH.md",2058,"STOPPED"),
("library/gap-band-mid-fable.md",118,"out of reach"),
("library/gap-band-mid-fable.md",120,"no step exists"),
("library/gap-verified-compute-sizing-fable.md",351,"a computation checked by the Lean kernel cannot discharge the seed"),
("FINISH.md",1868,"large"),
("FINISH.md",1870,"park"),
("library/ladders/README.md",15,"park"),
("FINISH.md",2278,"FL2, FL3, FL3b, FL3c"),
("FINISH.md",2279,"FL2"),
("FINISH.md",2280,"FL2"),
("FINISH.md",2281,"FL2"),
("library/cmteu-campaign.md",81,"Listed restatement; pays the electric half at most"),
("library/cmteu-campaign.md",81,"Rows 778-799, 1025-1029 not opened."),
("library/gap-next-neon.md",45,"floor"),
("library/gap-crux-skeleton-combined.md",975,"Recommendation: no"),
("library/gap-next-neon.md",44,"2040"),
("library/gap-crux-sketch-carbon.md",51,"326700"),
("library/next-plan-2533-astra63.md",161,"inventory"),
("library/next-plan-2545-astra63.md",142,"inventory"),
("library/next-plan-2553-astra63.md",46,"inventory"),
("library/next-plan-2569-astra63.md",192,"inventory"),
("library/process-review-2026-12-12-fable.md",212,"scope inflation"),
("library/process-review-2026-12-12-fable.md",270,"scope"),
("library/open-registry.md",1028,"VIR-DOWN"),
("library/open-registry.md",1020,"strictly stronger than the target"),
("library/cmteu-campaign.md",87,"descent"),
("library/cmtew-crux-fable-5-2.md",230,"On file; not pursued."),
("library/gap-crux-skeleton-combined.md",926,"326700"),
("library/gap-skeleton-combined-check-astra62.md",151,"326700"),
]
for f,n,q in T:
    if f not in C: C[f]=L(f)
    A=C[f]
    ok = n<=len(A) and norm(q) in norm(A[n-1])
    if ok: print("OK  ",f,n,q[:60])
    else:
        w=[i for i,s in enumerate(A,1) if norm(q) in norm(s)][:6]
        print("BAD ",f,n,q[:70],"-> found at",w)
