"""Build Row 2333's cleared rational certificates and audit the pinned literals.

Run from this scratch directory with OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1.
Only standard-library integer and Fraction arithmetic enters the tests.
"""
import math
import operator
import os
import re
import resource
import sys
from fractions import Fraction as Q
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT.parent / "ym4d-cmtep-pinned-clusters"
checks = []
relations = {"<": operator.lt, "≤": operator.le, "=": operator.eq}


def limit_job():
    if os.getpriority(os.PRIO_PROCESS, 0) < 5:
        os.nice(10)
    assert all(os.environ.get(v) == "1" for v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"))


def exp_bounds(x, order):
    term = Q(1)
    total = term
    for j in range(1, order + 1):
        term *= x / j
        total += term
    assert 0 <= x < order + 2
    return total, total + term * x / (order + 1) / (1 - x / (order + 2))


def original_claims():
    d, q = Q(1, 515), Q(1, 16384)
    lo, _ = exp_bounds(Q(83, 500), 3)
    E, _ = exp_bounds(Q(1863, 125), 60)
    lg = Q(1733, 2500)
    x = Q(5, 4)
    # Difference of series term by term, with positive zeroth coefficient.
    def coeff(m):
        return (2*x / (m+2)-1) * x**(2*m+1) / (math.factorial(m)*math.factorial(m+1))

    return {
        "h1Const": (4*d + 2*d*d/(1-d), Q(255, 32768)),
        "delta2Le": (Q(129,128)/(1-2*q), Q(127,126)),
        "h2Reduce": (7*q*d, (Q(1,1024)-q)**2),
        "exp88": (exp_bounds(Q(44,5),40)[1], 128*Q(38,5)**2),
        "sqrt2pi": (Q(44,7), Q(1567,625)**2),
        "millsTail": ((1+Q(19,5)**2)*Q(1567,625)*exp_bounds(Q(361,50),40)[1], 16384*Q(19,5)),
        "exp144": (exp_bounds(Q(36,25),30)[1], Q(1059,250)),
        "sqrt5": (Q(559,250)**2, 5),
        "invSqrt3": (3*Q(5773,10000)**2, 1),
        "slope": (Q(83,500), Q(36,125)*Q(5773,10000)),
        "latticeSum": (((lo+1)/(lo-1))**3, 1762),
        "log2": (2, exp_bounds(lg,30)[0]),
        "suffFinal": (Q(1000001,1000000)*(2*1762+60)*lg/E, Q(255,131072)*(1-1/E)**2),
        "besselKP": (-sum(coeff(m) for m in range(1,13))+2*x**27/math.factorial(13)**2, coeff(0)),
        "eLower": (Q(8,3), exp_bounds(Q(1),4)[0]),
    }


def audit_original():
    expected = original_claims()
    pattern = r"theorem (\w+) : \((\d+) : Nat\) (≤|<) (\d+) := by decide"
    source = (ROOT / "R2332.lean").read_text()
    assert source == (SOURCE / "R2332.lean").read_text()
    rows = re.findall(pattern, source)
    assert {row[0] for row in rows} == set(expected)
    for name, a, rel, b in rows:
        left, right = expected[name]
        assert Q(int(a), int(b)) == Q(left) / right, name
        assert relations[rel](left, right)
        print("R2332", name, "matches analytic rational comparison")
    neg = (ROOT / "R2332_neg.lean").read_text()
    assert neg == (SOURCE / "R2332_neg.lean").read_text()
    rev = re.findall(pattern, neg)
    assert len(rev) == 4
    for name, a, rel, b in rev:
        orig = next(r for r in rows if r[0] == name.removesuffix("_rev"))
        assert (a,b) == (orig[3],orig[1]) and not relations[rel](int(a),int(b))
        print("R2332_neg", name, "false as expected")


def check(name, left, rel, right, claim):
    l, r = Q(left), Q(right)
    assert relations[rel](l,r), (name, l, rel, r)
    checks.append((name, l.numerator*r.denominator, rel, r.numerator*l.denominator, claim))


def return_tests():
    d, c, eta, s = Q(1,515), Q(129,128), Q(1,16384), Q(1,32768)
    check("intervalCR", ((1+d)/(1-d))**2, "<", c, "Both directions of CR on G.")
    for n, rel in [(514,"<"), (513,"<")]:
        ratio = Q(n+1,n-1)**2
        low, high = (ratio,c) if n == 514 else (c,ratio)
        check(f"endpoint{n}",low,rel,high,f"Symmetric two-state CR at u=1/{n}.")
    x = Q(1,128)
    check("roundedLogFails",x-x*x/2+x**3/3,"<",Q(401,51500),"The cubic upper bound on log(129/128) is below 4.01/515.")
    check("escapeSlack",7*eta*d,"<",(Q(972,10**6)-eta)**2,"Old escape estimate is below 0.000972.")
    check("strongEscape",d*eta*(1-eta),"<",(Q(406,10**6)-eta)**2,"H3 alone bounds worst escape below 0.000406.")
    for name,b,cap in [("outerPeriod",Q(1,126),Q(797,100000)),("innerPeriod",d,Q(198,100000))]:
        check(name,(b+s)/(1-s),"<",cap,"Period-k ceiling at alpha_k <= 1/32768.")
    check("outerSquare",Q(8,1000)**2,"<",Q(1,4096),"Square of the outer 0.008 ceiling.")
    check("innerSquare",Q(198,100000)**2,"<",Q(4,10**6),"Square of the inner ceiling.")
    check("reverseBudget",s/516,"=",Q(1,16908288),"Sufficient half-time trace budget for the reverse test.")
    value=(d*d+2*s)/(1-2*s)
    check("stripsValue",value,"=",Q(281609,4345181175),"Solved two-strip bound.")
    check("stripsTarget",value,"<",Q(1,4096),"Original target with H4 alone on G_ret.")
    check("stripsVacuum",(1+value)*s,"<",eta,"H4 also implies H3 on G_ret.")

    q,u=Q(1,2**17),Q(1,2**10)
    check("commonPin",u*q/(1-q),"<",d,"The common pin is good.")
    check("rarePin",d,"<",u*(16/q-1),"Every rare pin is bad.")
    check("rareEscape",(1-u)*q,"<",Q(1,1024),"Worst good-pin escape.")
    check("rareVacuum",q,"<",eta,"Vacuum mass passes H3.")
    for name,v,answer in [("short",u,Q(419635,27262976)),("long",u*u,Q(3145727,137441050624))]:
        alpha=(q*(1-v)+16*v)/(1+16*v)
        check(name+"Marginal",alpha,"=",answer,"Normalized total rare mass at the indicated period.")
        low,high=(s,alpha) if name=="short" else (alpha,s)
        check(name+"Tail",low,"<",high,"Comparison with 1/32768.")
    check("shortTrace",Q(8,1000),"<",16*u,"Half-time trace exceeds 0.008.")
    check("longTrace",16*u*u,"<",Q(1,4096),"Full-time trace passes.")


def gaussian_tests():
    eta=Q(1,16384)
    check("varianceRough",3*eta,"<",Q(137,10000)**2,"sqrt(3 eta) < 0.0137.")
    check("varianceAllowance",Q(137,10000)+eta/(1-eta)**2,"<",Q(14,1000),"Conditional variance exceeds 0.986.")
    check("normalDensityAtFour",7000,"<",Q(12,5)*exp_bounds(Q(8),22)[0],"phi(4) < 1/7000 using 2 pi > (12/5)^2.")
    check("varianceSharp",16*eta+Q(1,7000)+eta/(1-eta)**2,"<",Q(12,10000),"Pair-average coefficient at least 1.9976.")
    check("masslessExp",exp_bounds(Q(22,7),24)[1],"<",24,"exp(pi) < 24.")
    check("masslessEmpty",Q(1,515),"<",Q(3,2*24**2),"Diagonal offset from three real nonzero massless modes.")
    check("massAtBase",Q(46,24),"<",2,"Dispersion input at M=46.")
    umax=Q(1,2000)
    check("maxMode",2000,"<",exp_bounds(Q(1863,125),60)[0],"u_max < 1/2000 at M=46.")
    check("varianceWeight",(1+umax**2)/(1-umax**2)**2,"<",Q(1000001,1000000),"Largest Gaussian weight multiplier.")
    check("thresholdBand",Q(515,126),"<",Q(409,100),"Outer/inner threshold ratio less than 4.09.")
    E=2000000
    check("fineModeMax",E,"<",exp_bounds(Q(1863,125),60)[0],"Uniform maximum mode < 1/2000000.")
    d=Q(1,515)
    floor=Q(19,10000)
    check("returnThreshold",floor,"<",d-d*d/2-Q(881,E*E-1),"Gaussian return ellipsoid threshold > 0.0019.")
    check("returnChernoff",Q(1000001,1000000)*(2*1762+60)*Q(1733,2500)/E,
          "<",floor*(1-Q(1,E))**2,"Chernoff budget on the return ellipsoid at M >= 46.")
    lo,hi=exp_bounds(Q(11),50)
    check("expElevenLower",1000,"<",lo,"exp(11) > 1000.")
    check("expElevenUpper",hi,"<",60000,"exp(11) < 60000.")
    # One-dimensional sum over each of three independent lattice labels.
    partial=1+2*sum(1/exp_bounds(Q(5*i*i,44),20)[1] for i in range(1,5))
    check("gaussian22Root",5,"<",partial,"Truncated one-dimensional Gaussian sum exceeds 5.")
    mean=Q(125,60000)*Q(1000,1001)
    check("gaussian22Mean",d,"<",mean,"Lower bound on the Gaussian quadratic-form mean at M=22.")
    check("gaussian22Tail",eta,"<",(1-d/mean)**2/3,"Paley-Zygmund lower bound exceeds H3 at M=22.")


def bessel_bounds(beta,n):
    x=beta/2
    term=x**n / math.factorial(n)
    total=term
    for m in range(1,25):
        term *= x*x / (m*(m+n))
        total += term
    first=term*x*x/(25*(25+n))
    ratio=x*x/(26*(26+n))
    return total,total+first/(1-ratio)


def crossing_tests():
    # Outward grid for each coefficient keeps the final power sum small.
    scale=10**7
    for label,beta,lower in [("low",Q(62367,10000),False),("high",Q(62369,10000),True)]:
        denlo,denhi=bessel_bounds(beta,1)
        weights=[]
        for n in range(2,11):
            lo,hi=bessel_bounds(beta,n)
            if lower:
                exact=lo/denhi
                grid=Q(math.floor(exact*scale),scale)
                check(f"{label}Coeff{n}",grid,"≤",exact,"Rounded lower coefficient from Bessel series.")
            else:
                exact=hi/denlo
                grid=Q(math.ceil(exact*scale),scale)
                check(f"{label}Coeff{n}",exact,"≤",grid,"Rounded upper coefficient from Bessel series.")
            weights.append(n*n*grid**6)
        if lower:
            check("aboveCrossing",1,"<",sum(weights),"rho_c(6.2369) > 1, terms 2..10 suffice.")
        else:
            ratio=Q(11,10)**2*(beta/22)**6
            check("orderTailRatio",ratio,"<",Q(1,2),"For n >= 10 the next closed-surface term is < half the last.")
            check("belowCrossing",sum(weights)+weights[-1],"<",1,"rho_c(6.2367) < 1 including the tail.")


def main():
    limit_job()
    audit_original()
    return_tests()
    gaussian_tests()
    crossing_tests()
    out=["-- Row 2333. Rebuild with certificates.py. All denominators are positive.",
         "namespace Row2333", ""]
    for name,a,rel,b,desc in checks:
        out.extend([f"/-- {desc} -/",f"theorem {name} : ({a} : Nat) {rel} {b} := by decide",
                    f"#print axioms {name}", ""])
        print("R2333",name,"true by exact cross-multiplication")
    out.append("end Row2333")
    (ROOT/"R2333.lean").write_text("\n".join(out)+"\n")
    print(f"{len(checks)} new propositions; local arithmetic check only.")
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform != "darwin":
        rss *= 1024
    assert rss < 2 * 1024**3
    print(f"Peak RSS {rss} bytes, nice {os.getpriority(os.PRIO_PROCESS, 0)}.")


if __name__=="__main__":
    main()

