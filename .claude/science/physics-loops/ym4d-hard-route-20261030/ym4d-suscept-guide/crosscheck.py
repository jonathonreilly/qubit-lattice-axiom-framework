"""Read the archived Wilson block means directly, in row 2032's unscaled sign convention."""
import csv
import sys
from fractions import Fraction
from pathlib import Path
from math import isclose

source=Path(sys.argv[1])
output=Path(sys.argv[2])
bins=list(csv.DictReader((output/"bins.csv").open()))
decisions=list(csv.DictReader((output/"decisions.csv").open()))
err=[]
for row in bins:
    beta,i,half=(int(row[k]) for k in ("beta","bin","half"))
    c=beta//2 if i==1 else beta
    B0=3*beta//2 if i==1 else 2*beta
    B1=2*beta if i==1 else 4*beta
    bybox=[]
    for b in (2,4,6,12):
        pair=[]
        for B in (B0,B1):
            data=[]
            for h in (0,1):
                with (source/f"b{b}_B{B}_h{h}.csv").open() as f:
                    values=[Fraction(r["A"]) for r in csv.DictReader(f)]
                assert len(values)==128
                data+=values[(half-1)*64:half*64]
            pair.append(sum(data)/len(data))
        bybox.append(c*(pair[0]-pair[1]))
    unscaled=81*(bybox[1]-bybox[0])-(bybox[3]-bybox[2])
    err.append(abs(float(unscaled/81)-float(row["J"])))
assert max(err)<1e-10,err
for row in decisions:
    selected=[r for r in bins if r["beta"]==row["beta"] and r["half"]=="2"]
    assert isclose(sum(float(r["residual"]) for r in selected),float(row["fixed"]),abs_tol=1e-10)
print(f"Checked {len(err)} bin estimates in both halves. Max raw-action difference {max(err):.3g}.")
