# Applies the fixed F0b reading rule (row 2235). Input: run_f0.jsonl (d=1,2,4 at n=4) and run_f0b.jsonl (d=8,16).
import json, sys, math
rows = {}
for fn in sys.argv[1:]:
    for line in open(fn):
        r = json.loads(line)
        if r["n"] == 4: rows[(round(r["beta"],2), r["d"])] = (r["H"], r["err"])
betas = [1.5, 2.0, 2.5, 3.0]; ds = [1, 2, 4, 8, 16]
print("| beta | " + " | ".join(f"H(d={d})" for d in ds) + " |"); print("|---" * (len(ds)+1) + "|")
for b in betas: print(f"| {b} | " + " | ".join(f"{rows[(b,d)][0]:.4f}({rows[(b,d)][1]:.4f})" for d in ds) + " |")
print(); print("| beta | " + " | ".join(f"q_{d}" for d in ds) + " |"); print("|---" * (len(ds)+1) + "|")
for b in betas: print(f"| {b} | " + " | ".join(f"{4/d*rows[(b,d)][0]:.4f}({4/d*rows[(b,d)][1]:.4f})" for d in ds) + " |")
def ratio(b, d):
    (h1, e1), (h2, e2) = rows[(b, d)], rows[(b, 2*d)]
    r = h2/h1; return r, abs(r)*math.sqrt((e1/h1)**2 + (e2/h2)**2)
print(); print("| beta | H(2)/H(1) | H(4)/H(2) | H(8)/H(4) | H(16)/H(8) | (H(16)/H(8)-2)/se | (H(8)/H(4)-1)/se | verdict |"); print("|---"*8 + "|")
for b in betas:
    rs = [ratio(b, d) for d in (1, 2, 4, 8)]
    t1 = (rs[3][0]-2)/rs[3][1]; t2 = (rs[2][0]-1)/rs[2][1]
    v = "saturation seen" if (abs(t1) <= 3 and t2 > 3) else "not seen"
    print(f"| {b} | " + " | ".join(f"{r:.3f}({e:.3f})" for r, e in rs) + f" | {t1:+.1f} | {t2:+.1f} | {v} |")
