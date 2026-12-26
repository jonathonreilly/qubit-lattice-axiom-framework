# rows of FINISH.md 656-2590 whose text mentions a wrong length exponent, a lossy rate, or a needed comparison of cutoffs
import re
pat=[('exponent',r'wrong (?:rate|exponent|scale|length)|exponent[^.|]{0,80}(?:too (?:large|small)|exceeds|above|below)|exceeds 3 ?pi\^2/11|asymptotic[- ]freedom (?:rate|length|scale|exponent)[^.|]{0,120}(?:not|too|exceeds|below|above|fails)'),
     ('lossy',r'loss(?:y| exponent)|IR-LOSS|rate budget|power 3/2|\(A3\)|3/2 of (?:the )?(?:one|asymptotic|physical)'),
     ('cutoffcomp',r'\(A1\)|UNIV-K|UV-RATE|M2b|two[- ]cutoff|two cutoffs|compar\w+ (?:of )?(?:two|adjacent|successive) cutoffs|cutoff carry|S1d'),
     ('latticeonly',r'gap of the (?:four-dimensional )?LATTICE|lattice (?:mass )?gap (?:only|at every (?:beta|coupling))|every coupling[^.|]{0,60}lattice gap|not (?:in|a) physical units|zero in physical units|no physical scale')]
out={}
for ln,l in enumerate(open('record/FINISH.md',encoding='utf-8',errors='replace'),1):
    m=re.match(r'\| (\d+)[a-z]? \|',l)
    if not m: continue
    r=int(m.group(1))
    if not 656<=r<=2590: continue
    for name,p in pat:
        for x in re.finditer(p,l,re.I):
            out.setdefault(r,{}).setdefault(name,[]).append(l[max(0,x.start()-90):x.end()+110].replace('\n',' '))
import sys
which=sys.argv[1] if len(sys.argv)>1 else None
for r in sorted(out):
    if which and which not in out[r]: continue
    ks=out[r]
    print(r,{k:len(v) for k,v in ks.items()},'|',(ks[which][0] if which else list(ks.values())[0][0])[:260])
