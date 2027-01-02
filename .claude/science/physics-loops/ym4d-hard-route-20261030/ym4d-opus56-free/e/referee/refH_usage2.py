# For every October line range listed in refH_check.py: which declarations start in that range,
# and are they "used" (kernel replay) or "outside"? Prints only the ones that are not "used"
# plus counts. Reads files only.
# Usage: python3 -I refH_usage2.py "<folder opus-free-e>" "<path of refH_check.py>"
import sys, os, re, ast
root, chk = sys.argv[1], sys.argv[2]
src = open(chk, encoding="utf-8").read()
# take the literal lines "(OCT, "file", a, b, [...])" without executing the script
refs = []
for m in re.finditer(r'^ \(OCT, ("(?:[^"\\]|\\.)*"), (\d+), (\d+), (\[.*\])\),$', src, re.M):
    refs.append((ast.literal_eval(m.group(1)), int(m.group(2)), int(m.group(3)), ast.literal_eval(m.group(4))))
tsv = os.path.join(root, "_releases/OpenAI-YM-20261028/verification/declaration-usage.tsv")
rows = {}
with open(tsv, encoding="utf-8", errors="replace") as h:
    next(h)
    for line in h:
        c = line.rstrip("\n").split("\t")
        if len(c) < 6 or not c[5].isdigit(): continue
        rows.setdefault(c[0], []).append((int(c[5]), c[1], c[2]))
auto = re.compile(r'\.(mk|rec|recOn|casesOn|noConfusion|noConfusionType|ctorIdx|brecOn|below|_flat_ctor|_.*|eq_\d+|injEq|inj|sizeOf_spec)(\.|$)')
tot = {}
for f, a, b, ids in refs:
    mod = f[:-5].replace("/", ".")
    hits = [r for r in rows.get(mod, []) if a <= r[0] <= b and not auto.search(r[1])]
    for ln, n, st in hits: tot[st] = tot.get(st, 0) + 1
    out = [f"{n} ({ln})" for ln, n, st in hits if st == "outside"]
    if not hits: print(f"-- {f} {a}-{b}: no declaration starts here (fields or continuation of a statement)")
    if out: print(f"outside in {f} {a}-{b}: " + "; ".join(out))
print("October ranges:", len(refs), "status counts:", tot)
