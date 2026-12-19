"""Collate the one-sided decisions from the two centre-aware samplers."""
import csv
from pathlib import Path
from reduce import OUT, write

def rows(name):
    path=OUT/name
    if not path.exists():return []
    with path.open() as f:return list(csv.DictReader(f,delimiter="\t"))

def matching(data,b,n,l=None):
    return [r for r in data if (int(r["beta"]),int(r["N"]))==(b,n) and
            (l is None or int(r["L"])==l)]

sectors=rows("sector-cells.tsv")
drawn=rows("sector-typical.tsv")
ex=rows("exchange.tsv")
average_ex=rows("exchange-typical.tsv")
report=[]
for beta in (230,260,300):
    for n in (1,2,4):
        out=dict(beta=f"{beta/100:.2f}",N=n)
        for l in (4,6,8):
            cell=matching(sectors,beta,n,l)
            if len(cell)!=1:raise ValueError("incomplete fixed grid")
            row=cell[0]
            fixed=(float(row["low"]),"sector",row["family"],row["f"],row["v"])
            for r in matching(ex,beta,n,l):
                if r["usable"]=="True" and float(r["low"])>fixed[0]:
                    fixed=(float(r["low"]),"exchange-"+r["sweeps"],"R",r["f"],r["v"])
            out[f"lower_L{l}"],out[f"method_L{l}"],out[f"family_L{l}"],out[f"f_L{l}"],out[f"v_L{l}"]=fixed
            avg=matching(drawn,beta,n,l)
            if not avg:continue
            a,c=map(float,(avg[0]["far_low"],avg[0]["near_low"]))
            for r in matching(average_ex,beta,n,l):
                if r["usable"]=="True":
                    a=max(a,float(r["far_low"]));c=max(c,float(r["near_low"]))
            out[f"far_L{l}"]=a;out[f"near_L{l}"]=c;out[f"product4_L{l}"]=4*a*c
        max_a=max(out.get(f"lower_L{l}",0) for l in (4,6,8))
        max_prod=max(out.get(f"product4_L{l}",0) for l in (4,6,8))
        if max_a>.5 or max_prod>1:
            raise SystemExit(f"independent repeat required at {beta}, {n}")
        out["verdict"]="not refuted by the tested directions"
        report.append(out)
# The optional grid can stop at different sizes if the wall budget expires.
keys=list(dict.fromkeys(k for r in report for k in r))
with (OUT/"verdicts.tsv").open("w") as f:
    w=csv.DictWriter(f,fieldnames=keys,delimiter="\t");w.writeheader();w.writerows(report)
