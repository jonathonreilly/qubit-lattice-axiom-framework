"""Inventory the supplied lane. Records contain file names and line anchors only."""
from pathlib import Path
import re
from hashlib import sha256
from collections import Counter
import sys

here = Path(__file__).resolve().parent
lane = here.parent / ".claude/science/physics-loops/ym4d-hard-route-20261030"
tests = {
    "angle": (r"(arccos|acos|purity angle|angle bound|angular speed|speed limit|bures|wigner[ -]?yanase|fubini[ -]?study)", r"(purity|renyi|rényi|thermal|partition|log z|logz|trac[e]|plaquette)"),
    "lag": (r"(half[- ](?:period|time|way|distance)|antipod|mid[- ]?point|(?:D|t|n|m|B|L)\s*/\s*2\b)",r"(slab|score|action|plaquette)",r"(correlat|cov\b|covariance|cauchy|fisher information|variance)"),
    "response": (r"(purity|thermal sum|thermal trace|doubling defect|Φ|\\phi|phi[_\(])",r"(deriv|slope|rate|transport|lipschitz|respons|with beta|d/d|d beta|\\partial|∂)",r"(cauchy|schwarz|fisher|variance|var\(|cov\(|half[- ]period)"),
    "square": (r"(sqrt.{0,4}(phi|δ|defect|\\phi|g\b)|square root of (the )?(defect|variance|volume|purity|phi)|√[ΦGδ])",r"(variance|derivative|slope|thermal|plaquette|purity)"),
    "moment": (r"(sum|\\sum|∑).{0,16}p[_{}()i j]{0,7}(\^3|³)|third (power|moment)|collision probability",r"(purity|derivative|slope|thermal|trace)"),
    "suscept": (r"(action.{0,20}action (correl|covar)|plaquette.{0,16}plaquette (correl|covar)|variance of (the )?(total )?action|specific heat|var\(a\))",r"(thermal|derivative|doubling|purity|vir[_ -]|plaquette|slab)"),
    "fisher": (r"(fisher information|fisher metric|braunstein|quantum fisher|classical fisher|hellinger)",r"(thermal|purity|eigenvalue|derivative|doubling defect)"),
}
tests = {k: [re.compile(p, re.I) for p in group] for k,group in tests.items()}
files, counts = Counter(), Counter()
corpus=sha256()
with (here/"matches.tsv").open("w") as hits, (here/"sources.tsv").open("w") as manifest:
    print("query\tfile\tanchor",file=hits)
    for path in sorted(lane.rglob("*")):
        if path.suffix not in (".md",".txt",".py",".sh",".zsh") or not path.is_file():
            continue
        name=path.relative_to(lane).as_posix()
        data=path.read_bytes()
        sig=sha256(data).hexdigest()
        print(sig,name,sep="\t",file=manifest)
        corpus.update(f"{sig} {name}\n".encode())
        files[path.suffix]+=1
        lines=data.decode("utf8", errors="replace").splitlines()
        if name=="library/opus56-angle-bound.md" or name.startswith("opus56-angle/"):
            continue
        for k,(first,*others) in tests.items():
            for i,line in enumerate(lines):
                if name=="FINISH.md" and re.match(r"^\|\s*257[23]\s*\|",line):
                    continue
                positions=first.finditer(line)
                for m in positions:
                    excerpt="\n".join(["\n".join(lines[max(0,i-4):i])[-550:],line[max(0,m.start()-550):m.end()+550],"\n".join(lines[i+1:i+5])[:550]])
                    if all(test.search(excerpt) for test in others):
                        print(k,name,i+1,sep="\t",file=hits)
                        counts[k]+=1
                        break
print(corpus.hexdigest(),dict(files),dict(counts))
