"""Markdown tables for section 5 from final_rows.json (written by final.py)."""
import json, math
g1 = 11 / (3 * math.pi ** 2)
rows = json.load(open("final_rows.json"))
by = {}
for b, d, n, c, dG, fl, e in rows:
    by.setdefault((b, d, n), {})[c] = (dG, fl, e)
def cell(b, v):
    dG, fl, e = v
    lb = g1 * math.log(b)
    hi = (dG - fl) / lb
    if e is None:
        return "≤ %.3f" % hi
    return "[%.3f, %.3f]" % ((dG - fl - e) / lb, hi)
def acell(b, v):
    dG, fl, e = v
    lb = g1 * math.log(b)
    if e is None:
        return "≤ %+.3f" % ((dG - fl - 2 / 3 * lb) / dG)
    return "%+.3f" % ((dG - fl - e - 2 / 3 * lb) / dG)
out = []
out.append("| $b$ | $d$ | $n$ | $\\Delta_G/(g_1\\log b)$ | $c=1$ | $c=2$ | $c=3$ | $c=4$ |")
out.append("|---|---|---|---|---|---|---|---|")
for (b, d, n), cs in by.items():
    dG = next(iter(cs.values()))[0]
    out.append("| %d | %d | %s | %.4f | %s |" % (b, d, "∞" if n is None else n, dG / (g1 * math.log(b)),
               " | ".join(cell(b, cs[c]) if c in cs else "—" for c in (1, 2, 3, 4))))
open("tab_rho.md", "w").write("\n".join(out) + "\n")
out = []
out.append("| $b$ | $d$ | $n$ | $\\Delta_G$ | $c=1$ | $c=2$ | $c=3$ | $c=4$ |")
out.append("|---|---|---|---|---|---|---|---|")
for (b, d, n), cs in by.items():
    dG = next(iter(cs.values()))[0]
    out.append("| %d | %d | %s | %.5f | %s |" % (b, d, "∞" if n is None else n, dG,
               " | ".join(acell(b, cs[c]) if c in cs else "—" for c in (1, 2, 3, 4))))
open("tab_allow.md", "w").write("\n".join(out) + "\n")
# epsilon table
import glob
E = {}
for fn in glob.glob("eps_*.json"):
    for spec, dd in json.load(open(fn)).items():
        for R, v in dd.items():
            E.setdefault(spec, {})[int(R)] = v
out = ["| $(D,n)$ | " + " | ".join("$R=%d$" % R for R in range(1, 11)) + " |", "|---|" + "---|" * 10]
for spec in sorted(E, key=lambda s: tuple(map(int, s.split(",")))):
    out.append("| (%s) | " % spec + " | ".join(("%.1e" % E[spec][R][2]) if R in E[spec] else "—" for R in range(1, 11)) + " |")
open("tab_eps.md", "w").write("\n".join(out) + "\n")
print(open("tab_rho.md").read()[:600]); print(open("tab_eps.md").read())
