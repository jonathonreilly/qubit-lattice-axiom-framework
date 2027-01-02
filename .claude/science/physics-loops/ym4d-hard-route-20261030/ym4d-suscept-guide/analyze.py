"""Reconstruct the row 2041 projections and diagnostics from equal-block moments."""
import csv
import ctypes
import itertools
import json
import math
import statistics
import resource
import time
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
SIDES = (2, 4, 6, 12)
BASE = (4, 6, 8)
VOLUME = dict(zip(SIDES, (-1, 1, 1/81, -1/81)))
D = 11*math.log(2)/(3*math.pi**2)
HOT_COLD = (0, 1)
POOLED = (0, 1)
DATA = {}
CHECKS = []
START = time.monotonic()


def guard(floor=40):
    # The production machine and shell entry points use the same macOS gauge.
    if sys.platform == "darwin":
        percent = ctypes.c_int()
        size = ctypes.c_size_t(ctypes.sizeof(percent))
        rc = ctypes.CDLL(None).sysctlbyname(b"kern.memorystatus_level",
            ctypes.byref(percent), ctypes.byref(size), None, 0)
        if rc or percent.value < floor:
            raise RuntimeError("memory gate")
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform != "darwin":
        peak *= 1024
    if peak > 2.e9 or time.monotonic()-START > 1090:
        raise RuntimeError("analysis resource limit")


def write_table(path, records):
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(records[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)


def read_chains(data):
    sources = {0, *(i for beta in BASE for i in endpoints(beta))}
    for b, B, h in itertools.product(SIDES, sorted(sources), HOT_COLD):
        guard()
        with (data / f"b{b}_B{B}_h{h}.csv").open() as f:
            rows = list(csv.DictReader(f))
        width = 32 if B == 0 else (8192 if b <= 4 else 128)
        if len(rows)!=128 or any(int(row["n"])!=width or int(row["block"])!=j
                                 for j,row in enumerate(rows)):
            raise ValueError(f"incomplete chain {b}, {B}, {h}")
        for half in (0, 1):
            part = rows[64*half:64*(half+1)]
            for key in ("A","A2","winding2"):
                values = [float(row[key]) for row in part]
                if not all(map(math.isfinite, values)):
                    raise ValueError("nonfinite block")
                DATA[b,B,h,half,key] = values


def summary(values):
    mean = statistics.fmean(values)
    errors = []
    for batches in (8, 16):
        width = len(values)//batches
        means = [statistics.fmean(values[j:j+width]) for j in range(0,len(values),width)]
        errors.append(statistics.stdev(means)/math.sqrt(batches))
    return mean,max(errors)


def obs(b, B, h, half, key, center=None):
    if key=="centered2":
        return summary([m2-2*center*m+center*center for m,m2 in zip(
            DATA[b,B,h,half,"A"], DATA[b,B,h,half,"A2"])])
    return summary(DATA[b,B,h,half,key])


def endpoints(beta):
    return (3*beta//2, 2*beta, 4*beta)


def trial(beta):
    small,large=beta,beta-11*math.log(3)/(3*math.pi**2)
    budget=3*D*(1/small+1/(81*large))/16
    poles=[]
    for l,r in ((beta/2,beta),(beta,3*beta)):
        def integ(u):
            return 1.5*l*D*((u+l)**-2-(u+r)**-2)
        poles.append(integ(small)-integ(large)/81)
    return poles,budget


def contrast(beta, weights):
    B=endpoints(beta)
    coefficients=defaultdict(float)
    poles,budget=trial(beta)
    for index,(c,weight) in enumerate(zip((beta/2,beta),weights)):
        for b,factor in VOLUME.items():
            coefficients[b,B[index]]+=factor*c*weight
            coefficients[b,B[index+1]]-=factor*c*weight
    reference=sum(p*w for p,w in zip(poles,weights))
    return coefficients,reference


def linear(coefficients, reference, half, starts):
    terms=[reference]
    error2=[]
    for (b,B),weight in coefficients.items():
        for h in starts:
            mean,se=obs(b,B,h,half,"A")
            terms.append(weight*mean/len(starts))
            error2.append((weight*se/len(starts))**2)
    return math.fsum(terms),math.sqrt(math.fsum(error2))


def projected(beta, weights, half=1, starts=POOLED):
    return linear(*contrast(beta,weights),half,starts)


def check(kind, B, b, label, estimate, se):
    z=abs(estimate)/se if se else (0 if estimate==0 else math.inf)
    CHECKS.append(dict(kind=kind,source_or_base=B,side=b,comparison=label,
                       difference=estimate,se=se,z=z,passed=z<=5))


def compare(kind,B,b,label,one,two):
    check(kind,B,b,label,one[0]-two[0],math.hypot(one[1],two[1]))


def chain_checks():
    for b,B in sorted({(k[0],k[1]) for k in DATA}):
        for key in ("A","winding2"):
            for half in (0,1):
                pair=[obs(b,B,h,half,key) for h in HOT_COLD]
                compare("stream",B,b,f"{key} starts half{half+1}",*pair)
            for h in HOT_COLD:
                pair=[obs(b,B,h,half,key) for half in (0,1)]
                compare("stream",B,b,f"{key} halves hot{h}",*pair)
    for beta in BASE:
        for i,w in enumerate(((1,0),(0,1),(1,1))):
            for half in (0,1):
                pair=[projected(beta,w,half,(h,)) for h in HOT_COLD]
                compare("projection",beta,"all",f"weight{i} starts half{half+1}",*pair)
            for h in HOT_COLD:
                pair=[projected(beta,w,half,(h,)) for half in (0,1)]
                compare("projection",beta,"all",f"weight{i} halves hot{h}",*pair)


def null_checks():
    for h,half,key in itertools.product(HOT_COLD,(0,1),("A","centered2")):
        delta,se2=[],[]
        for b,weight in VOLUME.items():
            expected=6*b**4 if key=="A" else 1.5*b**4
            mean,se=obs(b,0,h,half,key,6*b**4)
            label=f"{key} hot{h} half{half+1}"
            check("null",0,b,label,mean-expected,se)
            delta.append(weight*(mean-expected))
            se2.append((weight*se)**2)
        check("null",0,"all",label,math.fsum(delta),math.sqrt(sum(se2)))


def point_rows():
    # Independent starts give an unbiased product for the square of the mean.
    # For the SE linearize m2 - 2*m_other*m about the other sample mean.
    rows=[]
    for B in sorted({k[1] for k in DATA}):
        Vsum,se2=[],[]
        for b,weight in VOLUME.items():
            mh,mc=[obs(b,B,h,1,"A")[0] for h in (1,0)]
            second=statistics.fmean(obs(b,B,h,1,"A2")[0] for h in HOT_COLD)
            v=second-mh*mc
            se=math.hypot(obs(b,B,1,1,"centered2",mc)[1],
                          obs(b,B,0,1,"centered2",mh)[1])/2
            rows.append(dict(B=B,side=b,variance=v,se=se))
            Vsum.append(weight*v)
            se2.append((weight*se)**2)
        rows.append(dict(B=B,side="contrast",variance=math.fsum(Vsum),se=math.sqrt(sum(se2))))
    return rows


def abs_interval(value,se):
    radius=5*se
    return max(0,abs(value)-radius),abs(value)+radius


def margin_change(i,j):
    # Use shared endpoint coefficients in each candidate signed difference.
    Fi,Fj=(projected(b,(1,1)) for b in (i,j))
    ai,aj=abs_interval(*Fi),abs_interval(*Fj)
    ci,pi=contrast(i,(1,1))
    cj,pj=contrast(j,(1,1))
    dh=trial(j)[1]-trial(i)[1]
    lo,hi=math.inf,-math.inf
    for si,sj in itertools.product((-1,1),repeat=2):
        if si*Fi[0]<-5*Fi[1] or sj*Fj[0]<-5*Fj[1]:
            continue
        coeff={k:si*ci.get(k,0)-sj*cj.get(k,0) for k in ci.keys()|cj.keys()}
        m,se=linear(coeff,dh+si*pi-sj*pj,1,POOLED)
        lo=min(lo,m-5*se)
        hi=max(hi,m+5*se)
    return dict(beta_from=i,beta_to=j,change=dh+abs(Fi[0])-abs(Fj[0]),
                low=max(lo,dh+ai[0]-aj[1]),high=min(hi,dh+ai[1]-aj[0]))


def results():
    bins,projections,decisions=[],[],[]
    for beta in BASE:
        poles,H=trial(beta)
        signs=tuple(1 if projected(beta,w,0)[0]>=0 else -1 for w in ((1,0),(0,1)))
        for half in (0,1):
            for starts in ((0,),(1,),POOLED):
                for kind,weights in (("fixed",(1,1)),("selected",signs)):
                    v,se=projected(beta,weights,half,starts)
                    projections.append(dict(beta=beta,half=half+1,starts=str(starts),kind=kind,
                        sign1=weights[0],sign2=weights[1],estimate=v,se=se,
                        low=v-5*se,high=v+5*se,budget=H))
            for i,w in enumerate(((1,0),(0,1))):
                v,se=projected(beta,w,half)
                bins.append(dict(beta=beta,half=half+1,bin=i+1,
                    J=v-poles[i],pole=poles[i],residual=v,se=se))
        bad=[c for c in CHECKS if not c["passed"] and (c["kind"]=="null" or
             (c["kind"]=="stream" and c["source_or_base"] in (0,*endpoints(beta))) or
             (c["kind"]=="projection" and c["source_or_base"]==beta))]
        rejected=all((lambda r:r[0]-5*r[1]>H)(projected(beta,signs,1,(h,))) for h in HOT_COLD)
        v,se=projected(beta,(1,1))
        low_abs,high_abs=abs_interval(v,se)
        decisions.append(dict(beta=beta,H=H,fixed=v,se=se,margin=H-abs(v),
                              margin_low=H-high_abs,margin_high=H-low_abs,failures=len(bad),
                              verdict="diagnostics unresolved" if bad else
                              ("reject finite trial" if rejected else "not refuted by the tested directions")))
    return bins,projections,decisions


def main():
    guard(50)
    data=Path(sys.argv[1]) if len(sys.argv)>1 else HERE/"data"
    out=Path(sys.argv[2]) if len(sys.argv)>2 else HERE/"summary"
    out.mkdir(exist_ok=True)
    read_chains(data)
    null_checks()
    chain_checks()
    bins,projections,decisions=results()
    for name,table in (("checks",CHECKS),("points",point_rows()),("bins",bins),
                       ("projections",projections),("decisions",decisions),
                       ("trend",[margin_change(i,j) for i,j in itertools.combinations(BASE,2)])):
        guard()
        write_table(out/(name+".csv"),table)
    print(json.dumps(decisions,indent=2))


if __name__=="__main__":
    main()
