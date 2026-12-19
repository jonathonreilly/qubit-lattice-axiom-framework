"""Row 2027. Use bash run.sh. All statistics are GUIDE."""
import csv
import ctypes as ct
import hashlib
import json
import math
import os
from pathlib import Path
import re
import resource
import statistics as st
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
SE = lambda v: st.stdev(v) / math.sqrt(len(v))
ENDS = ["flat", "pattern-a", "rough", "all-opposed", "axes", "rough-opposed", "bands", "rough-tilt"]
KEYS = ["H", "p", "J", "early", "late", "outer_dot"]
lowest_free, peak_rss, last_check = 100, 0, 0.


def guard(start=False):
    global lowest_free, peak_rss, last_check
    if not start and time.monotonic() - last_check < 1:
        return
    output = subprocess.check_output(["/usr/bin/memory_pressure", "-Q"], text=True)
    free = int(re.search(r"System-wide memory free percentage: (\d+)%", output)[1])
    lowest_free = min(lowest_free, free)
    peak_rss = max(peak_rss, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    if free < (50 if start else 40) or peak_rss >= 2_000_000_000:
        raise RuntimeError(f"memory guard: free={free}%, peak RSS={peak_rss}")
    last_check = time.monotonic()


def moment(k):
    # Ratio I2(k)/I1(k) by their positive power series.
    def bessel(order):
        term = (k/2)**order / math.factorial(order)
        total = term
        for m in range(1, 32):
            term *= k*k / (4*m*(m+order))
            total += term
        return total
    return bessel(2) / bessel(1) if k else 0.


def reference(beta, nodes):
    norm = overlap = 0.
    for i in range(nodes):
        angle = (i+.5) * math.pi / nodes
        t = math.cos(angle)
        wt = math.sin(angle)**2 * math.exp(beta*t)
        norm += wt
        overlap += wt * moment(beta * math.sqrt(2+2*t))**2
    return beta * (1-overlap/norm) / (2*math.sqrt(3))


def summarize(rows, depth):
    vals = [(r["early"]+r["late"])/2 for r in rows]
    drift = [r["early"]-r["late"] for r in rows]
    hot, cold = vals[::2], vals[1::2]
    delta = st.mean(hot)-st.mean(cold)
    split_se = math.hypot(SE(hot), SE(cold))
    mu, se = st.mean(vals), SE(vals)
    def transform(b):
        return 4*max(b, 0)**2 if depth else max(b, 0)
    return dict(B=mu, se=se, estimate=transform(mu), lo=transform(mu-5*se),
                hi=transform(mu+5*se), hot_minus_cold=delta, split_se=split_se,
                early_minus_late=st.mean(drift), drift_se=SE(drift),
                valid=abs(delta)<=5*split_se+.005 and abs(st.mean(drift))<=5*SE(drift)+.005)


def main(lib_path):
    guard(True)
    if os.getpriority(os.PRIO_PROCESS, 0) < 1:
        raise RuntimeError("positive nice required")
    sample = ct.CDLL(lib_path).sample
    sample.argtypes = [ct.c_int]*3+[ct.c_double]+[ct.c_int]*2+[ct.c_uint, ct.POINTER(ct.c_double)]
    sample.restype = ct.c_int
    data = Path(os.environ.get("TNFREE_DATA", HERE))
    raw = (data/"blocks.csv").open("x")
    writer = csv.DictWriter(raw, fieldnames=["side","beta","depth","end","phase","block","seed","hot"]+KEYS)
    writer.writeheader()
    stats = (data/"cells.jsonl").open("x")
    last_size_time = {}

    def record(**fields):
        print(json.dumps(fields, allow_nan=False), file=stats, flush=True)

    def cell(side, coupling, depth, kind, phase, deadline):
        rows = []
        for block in range(16):
            guard()
            if time.monotonic()>deadline:
                raise TimeoutError("20 minute batch limit")
            key = f"TNfree-2027/{side}/{coupling}/{depth}/{kind}/{phase}/{block}"
            seed = int.from_bytes(hashlib.sha256(key.encode()).digest()[:4], "little")
            hot = int(block%2==0)
            out = (ct.c_double*6)()
            if sample(side,depth,kind,coupling/100,phase=="null",hot,seed,out):
                raise RuntimeError(f"input or direct plaquette check failed: {key}")
            if not all(map(math.isfinite, out)):
                raise ArithmeticError(key)
            row = dict(zip(KEYS,out))
            writer.writerow(dict(side=side,beta=coupling/100,depth=depth,end=ENDS[kind],
                                 phase=phase,block=block,seed=seed,hot=hot,**row))
            rows.append(row)
        raw.flush()
        result = summarize(rows, depth)
        if phase=="null":
            ref = reference(1.02,256)
            assert abs(ref-reference(1.02,512))<1e-12
            dots = [r["outer_dot"] for r in rows]
            result.update(reference_B=ref,outer=st.mean(dots),outer_se=SE(dots),outer_ref=moment(1.02))
            result["valid"] &= (abs(result["B"]-ref)<=5*result["se"] and
                                abs(st.mean(dots)-moment(1.02))<=5*SE(dots))
        record(side=side,beta=coupling/100,depth=depth,end=ENDS[kind],phase=phase,**result)
        return result

    for side in (4,6,8):
        if side==8 and all(t*(8/6)**3>=1200 for t in last_size_time.values()):
            break
        null = cell(side,102,1,0,"null",time.monotonic()+1200)
        print("null",side,null["valid"],flush=True)
        for coupling in (102,110,120):
            if side==8 and last_size_time[coupling]*(8/6)**3>=1200:
                record(side=side,beta=coupling/100,skipped="6-side timing projection")
                continue
            began=time.monotonic()
            deadline=began+1200 if side==8 else math.inf
            try:
                for depth in (1,2,0):
                    training=[cell(side,coupling,depth,k,"train",deadline) for k in range(len(ENDS))]
                    winner=max(range(3,len(ENDS)),key=lambda k: training[k]["B"])
                    for k in (0,1,2,winner):
                        cell(side,coupling,depth,k,"test",deadline)
            except TimeoutError:
                if side!=8:
                    raise
                record(side=side,beta=coupling/100,skipped="20 minute limit, partial batch")
            elapsed=time.monotonic()-began
            print("batch",side,coupling,"seconds",round(elapsed,2),flush=True)
            record(side=side,beta=coupling/100,seconds=elapsed,lowest_free=lowest_free,peak_rss=peak_rss)
            if side==6:
                last_size_time[coupling]=elapsed
    stats.close()
    raw.close()


if __name__=="__main__":
    main(sys.argv[1])
