# Row 2269 GUIDE analysis. Applies the reading rules fixed in section 0 of the note. Guide only.
import json, math, os, sys
from collections import defaultdict
D = os.path.dirname(os.path.abspath(__file__))
def load(name):
    p = os.path.join(D, name)
    return [json.loads(l) for l in open(p)] if os.path.exists(p) else []
def combine(recs):
    # mean of chain means; error = max(pooled SE of the mean, half the difference of chain means)
    qs = [r["q"] for r in recs]; es = [r["err"] for r in recs]
    m = sum(qs) / len(qs)
    pooled = math.sqrt(sum(e * e for e in es)) / len(es)
    half = abs(qs[0] - qs[1]) / 2 if len(qs) == 2 else 0.0
    return m, max(pooled, half), len(qs)
def group(recs, key):
    g = defaultdict(list)
    for r in recs: g[key(r)].append(r)
    return g
f = lambda x: "%+.4f" % x

def gm(name, ns):
    R = load(name)
    if not R: return
    G = group(R, lambda r: (round(r["beta"], 4), r["m"], r["pin"], round(r["lambda"], 4), r["n"]))
    C = {k: combine(v) for k, v in G.items()}
    print("## %s: qhat_{m,z}(n) at lambda = 1, Mhat = qhat(1) - qhat(0) at n = %d" % (name, ns[-1]))
    print("| beta | m | pin | " + " | ".join("qhat(n=%d)" % n for n in ns) + " | Mhat(n=%d) | reading |" % ns[-1])
    print("|---|---|---|" + "---|" * len(ns) + "---|---|")
    for beta in (1.0, 1.1):
        for m in (2, 9):
            for pin in "FHZCT":
                vals = [C.get((beta, m, pin, 1.0, n)) for n in ns]
                if any(v is None for v in vals): continue
                (q4, e4, _), (q6, e6, _), (q8, e8, _) = vals[-3:] if len(vals) >= 3 else (vals[0], vals[0], vals[-1])
                if len(ns) == 3:
                    d1, s1 = q8 - q6, math.hypot(e8, e6); d0, s0 = q6 - q4, math.hypot(e6, e4)
                    if d1 > 3 * s1 and d0 > 3 * s0: rd = "GROWTH"
                    elif q8 <= max(q4, q6) + 3 * max(e8, e4, e6): rd = "bounded-compatible"
                    else: rd = "unresolved"
                else:
                    rd = "-"
                z = C.get((beta, m, pin, 0.0, ns[-1]))
                if z:
                    M = vals[-1][0] - z[0]; Me = math.hypot(vals[-1][1], z[1])
                    sg = "pos" if M > 3 * Me else ("neg" if M < -3 * Me else "unres")
                    ms = "%s +- %.4f (%s)" % (f(M), Me, sg)
                else: ms = "-"
                print("| %.2f | %d | %s | " % (beta, m, pin) + " | ".join("%s +- %.4f" % (f(v[0]), v[1]) for v in vals) + " | %s | %s |" % (ms, rd))
    lam = [(k, v) for k, v in C.items() if k[3] not in (0.0, 1.0)]
    if lam:
        print("\n## lambda shape at m = 2, n = 6: qhat^(lambda)")
        print("| beta | pin | lam=0 (n=6 not run) | 0.25 | 0.5 | 0.75 | 1 |")
        print("|---|---|---|---|---|---|---|")
        for beta in (1.0, 1.1):
            for pin in "FZ":
                row = [C.get((beta, 2, pin, l, 6)) for l in (0.25, 0.5, 0.75, 1.0)]
                print("| %.2f | %s | - | " % (beta, pin) + " | ".join("%s +- %.4f" % (f(v[0]), v[1]) if v else "-" for v in row) + " |")

def gs(name, betas, pairs, ns, title):
    R = load(name)
    if not R: return
    G = group(R, lambda r: (round(r["beta"], 4), r["m"], r["n"]))
    C = {k: combine(v) for k, v in G.items()}
    H = {k: (v[0] * k[1] / k[2], v[1] * k[1] / k[2]) for k, v in C.items()}
    print("\n## %s" % title)
    print("| beta | n | d | H(d) | H(2d) | R | window | reading |")
    print("|---|---|---|---|---|---|---|---|")
    for beta in betas:
        for (d, d2) in pairs:
            for n in ns:
                a = H.get((beta, d, n)); b = H.get((beta, d2, n))
                if not a or not b:
                    if a and d2 is None:
                        print("| %.2f | %d | %d | %s +- %.4f | - | - | - | - |" % (beta, n, d, f(a[0]), a[1]))
                    continue
                Rv = a[0] - 0.05 * min(a[0], 1) - b[0]; se = math.hypot(a[1], b[1])
                lo, hi = a[0] - 3 * a[1], a[0] + 3 * a[1]
                win = "in" if (lo >= 0.05 and hi <= 3) else ("outside" if (hi < 0.05 or lo > 3) else "edge")
                rd = ("favourable" if Rv > 3 * se else ("adverse" if Rv < -3 * se else "unresolved")) if win == "in" else "-"
                print("| %.2f | %d | %d | %s +- %.4f | %s +- %.4f | %s +- %.4f | %s | %s |" % (beta, n, d, f(a[0]), a[1], f(b[0]), b[1], f(Rv), se, win, rd))

def gp(name):
    R = load(name)
    if not R: return
    G = group(R, lambda r: (round(r["beta"], 4), r["n"]))
    C = {k: combine(v) for k, v in G.items()}
    print("\n## G-P: H(2,n) on the homogeneous height-2 slab")
    print("| beta | H(2,8) | H(2,12) | H(2,16) | reading |")
    print("|---|---|---|---|---|")
    for beta in (1.2, 1.4, 1.6, 1.8):
        v = [C.get((beta, n)) for n in (8, 12, 16)]
        if any(x is None for x in v): continue
        h = [(x[0] * 2 / n, x[1] * 2 / n) for x, n in zip(v, (8, 12, 16))]
        if all(x[0] > 3 * x[1] for x in h) and h[2][0] >= h[0][0] - 3 * math.hypot(h[0][1], h[2][1]): rd = "ORDERED-compatible"
        elif abs(h[2][0]) < 3 * h[2][1]: rd = "DISORDERED-compatible"
        else: rd = "unresolved"
        print("| %.1f | " % beta + " | ".join("%s +- %.4f" % (f(a), e) for a, e in h) + " | %s |" % rd)

def gu(name):
    R = load(name)
    if not R: return
    G = group(R, lambda r: (round(r["beta"], 4), r["d"], r["n"]))
    C = {}
    for k, v in G.items():
        for r in v: r["q"], r["err"] = r["H"], r["Herr"]
        C[k] = combine(v)
    print("\n## G-U: compact U(1), H(d,n)")
    print("| beta | n | d -> 2d | H(d) | H(2d) | R | reading |")
    print("|---|---|---|---|---|---|---|")
    for beta in (1.1, 1.5, 2.0):
        for (d, d2) in ((1, 2), (2, 4)):
            for n in (8, 12):
                a = C.get((beta, d, n)); b = C.get((beta, d2, n))
                if not a or not b: continue
                Rv = a[0] - 0.05 * min(a[0], 1) - b[0]; se = math.hypot(a[1], b[1])
                rd = "decrement" if Rv > 3 * se else "no decrement"
                print("| %.1f | %d | %d -> %d | %s +- %.4f | %s +- %.4f | %s +- %.4f | %s |" % (beta, n, d, d2, f(a[0]), a[1], f(b[0]), b[1], f(Rv), se, rd))

gm("gm.jsonl", (4, 6, 8))
def gm2():
    R = load("gm.jsonl") + load("gm2.jsonl")
    if not load("gm2.jsonl"): return
    G = group(R, lambda r: (round(r["beta"], 4), r["m"], r["pin"], round(r["lambda"], 4), r["n"]))
    C = {k: combine(v) for k, v in G.items()}
    print("\n## G-M2 follow-up: qhat(12) against the primary qhat(4), qhat(6), qhat(8)")
    print("| beta | m | pin | qhat(8) | qhat(12) | reading |")
    print("|---|---|---|---|---|---|")
    for beta in (1.0, 1.1):
        for m in (2, 9):
            for pin in "FHZCT":
                v = [C.get((beta, m, pin, 1.0, n)) for n in (4, 6, 8, 12)]
                if any(x is None for x in v): continue
                (q6, e6), (q8, e8), (q12, e12) = [(x[0], x[1]) for x in v[1:]]
                if q12 - q8 > 3 * math.hypot(e12, e8) and q8 - q6 > 3 * math.hypot(e8, e6): rd = "GROWTH"
                elif q12 <= max(v[0][0], q6, q8) + 3 * max(e12, v[0][1], e6, e8): rd = "bounded-compatible"
                else: rd = "unresolved"
                print("| %.2f | %d | %s | %s +- %.4f | %s +- %.4f | %s |" % (beta, m, pin, f(q8), e8, f(q12), e12, rd))
gm2()
gs("gs.jsonl", (1.0, 1.05, 1.1), ((1, 2), (2, 4)), (8, 12, 16), "G-S: homogeneous step on [1, 1.1]")
gp("gp.jsonl")
gu("gu.jsonl")
