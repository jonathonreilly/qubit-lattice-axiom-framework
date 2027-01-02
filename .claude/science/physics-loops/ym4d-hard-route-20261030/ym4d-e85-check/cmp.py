import ast, os
R = os.path.expanduser("~/ym4d-lead/clone/.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-e85/returns.tsv")
rows = [l.split("\t") for l in open(R).read().split("\n")[1:] if l.strip()]
tsv = {name: {int(r[0]): (None if r[c].strip()=="NA" else int(r[c])) for r in rows} for name, c in (("O",1),("M",2),("C",3))}
def load(f): return ast.literal_eval(open(f).read().split(" ",1)[1])
O, C, Mu, Mf = load("O.out"), load("C.out"), load("Mu.out"), load("Mf.out")
M = []
for u, f in zip(Mu, Mf):
    k = round((f - u) / 2**64)
    M.append(u + k * 2**64)
    assert abs(M[-1] - f) <= max(1, f) * 1e-12, (u, f)
mine = {"O": O, "M": M, "C": C}
ok = True
for name in "OMC":
    for n, v in tsv[name].items():
        if v is None: continue
        if mine[name][n] != v: ok = False; print("MISMATCH", name, n, v, mine[name][n])
    print(name, "odd lengths all zero:", all(mine[name][n] == 0 for n in range(1, len(mine[name]), 2)), " lengths:", len(mine[name]) - 1)
print("returns.tsv matches own DP entrywise:", ok)
import json; json.dump(mine, open("tables.json", "w"))
