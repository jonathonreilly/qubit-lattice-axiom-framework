# list every citation of my 17 notes in the current review.md, with the size of the cited file
import re,io,os
R=io.open("review.md",encoding="utf-8").read().split("\n")
N="""gap-gbntool-astra62 gap-gbn-core-astra62 gap-weak-reopen-fable gap-direction-1201-fable gap-crux-skeleton-combined
gap-met-check-astra62 gap-driftcal-astra62 gap-scalelock-astra62 gap-uvfix-astra62 gap-pressure-level-astra62 gap-next-astra62
gap-next-neon gap-next-carbon gap-next-fable gap-next-opus gap-seed1-carbon gap-crux-fable-2127""".split()
L={n:len(io.open("record/library/"+n+".md",encoding="utf-8").read().split("\n")) for n in N}
for i,l in enumerate(R,1):
    for m in re.finditer(r"`([a-z0-9\-]+)\.md`((?:,? (?:and )?L\d+(?:–\d+)?)*)",l):
        if m.group(1) in N:
            nums=[int(x) for x in re.findall(r"\d+",m.group(2))]
            bad=[x for x in nums if x>L[m.group(1)]]
            print(i,m.group(1),m.group(2).strip(", "),"BAD" if bad else "")
