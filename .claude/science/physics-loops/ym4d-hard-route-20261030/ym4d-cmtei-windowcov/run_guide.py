# Row 2269 GUIDE runner. Runs pslab sequentially (one numeric worker), appends JSON lines. Resumable.
import json, os, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(D, sys.argv[1] + ".jsonl")
def jobs(which):
    J = []
    if which == "gm":
        for beta in (1.0, 1.1):
            for m in (2, 9):
                th, me = (2000, 40000) if m == 2 else (1000, 10000)
                for pin in "FHZCT":
                    for n in (4, 6, 8):
                        J.append((n, m, beta, 1.0, pin, th, me))
                    J.append((8, m, beta, 0.0, pin, th, me))
            for pin in "FZ":
                for lam in (0.25, 0.5, 0.75):
                    J.append((6, 2, beta, lam, pin, 2000, 40000))
    elif which == "gs":
        for beta in (1.0, 1.05, 1.1):
            for dd in (1, 2, 4):
                for n in (8, 12, 16):
                    J.append((n, dd, beta, 1.0, "F", 2000, 20000))
    elif which == "gp":
        for beta in (1.2, 1.4, 1.6, 1.8):
            for n in (8, 12, 16):
                J.append((n, 2, beta, 1.0, "F", 2000, 20000))
    elif which == "gm2":
        for beta in (1.0, 1.1):
            for m in (2, 9):
                for pin in "FHZCT":
                    J.append((12, m, beta, 1.0, pin, 2000, 40000))
    return J
done = set()
if os.path.exists(OUT):
    for l in open(OUT):
        r = json.loads(l); done.add((r["n"], r["m"], round(r["beta"],4), round(r["lambda"],4), r["pin"], r["seed"]))
with open(OUT, "a") as f:
    for k, (n, m, beta, lam, pin, th, me) in enumerate(jobs(sys.argv[1])):
        for rep in (0, 1):
            seed = 1000003 * (k + 1) + 7919 * rep + {"gm": 1, "gs": 2, "gp": 3, "gm2": 4}[sys.argv[1]] * 100000007
            if (n, m, round(beta,4), round(lam,4), pin, seed) in done: continue
            pinseed = 424242 + k  # same pin for both chains of a point
            out = subprocess.run(["nice", os.path.join(D, "pslab"), str(n), str(m), str(beta), str(lam), pin,
                                  str(pinseed), str(th), str(me), str(seed)], capture_output=True, text=True, check=True)
            f.write(out.stdout.strip() + "\n"); f.flush()
