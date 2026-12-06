# F0 analysis (row 2235): applies the comparison fixed in the note before the run.
import json, math, sys
rows = [json.loads(l) for l in open(sys.argv[1])]
H = {(r['n'], r['d'], r['beta']): (r['H'], r['err']) for r in rows}
c0 = 0.05
pairs = [(4,2,4,1),(6,3,6,1),(4,1,2,2),(8,2,4,2),(6,1,2,3),(8,1,2,4)]
betas = sorted({r['beta'] for r in rows})
print("| n | d | 2d | aspect n/(2d) | beta | H(d) | H(2d) | H(d)-H(2d) | c0*min(H(d),1) | verdict |")
print("|---|---|---|---|---|---|---|---|---|---|")
for (n,d,d2,asp) in pairs:
    for b in betas:
        if (n,d,b) not in H or (n,d2,b) not in H: continue
        h1,e1 = H[(n,d,b)]; h2,e2 = H[(n,d2,b)]
        if h1 > 4: verdict = "outside H(d)<=4"
        else:
            stat = h2 - h1 + c0*min(max(h1,0),1); se = math.hypot(e1,e2)
            verdict = "VIOLATED" if stat > 3*se else ("SATISFIED" if stat < -3*se else "UNRESOLVED")
        print(f"| {n} | {d} | {d2} | {asp} | {b} | {h1:.4f}({e1:.4f}) | {h2:.4f}({e2:.4f}) | {h1-h2:.4f} | {c0*min(max(h1,0),1):.4f} | {verdict} |")
print()
print("| beta | n | " + " | ".join(f"H(d={d})" for d in [1,2,3,4,6,8,16]) + " |")
print("|---|---|" + "---|"*7)
for b in betas:
    for n in sorted({r['n'] for r in rows}):
        cells = []
        for d in [1,2,3,4,6,8,16]:
            cells.append(f"{H[(n,d,b)][0]:.4f}({H[(n,d,b)][1]:.4f})" if (n,d,b) in H else "")
        if any(cells): print(f"| {b} | {n} | " + " | ".join(cells) + " |")
