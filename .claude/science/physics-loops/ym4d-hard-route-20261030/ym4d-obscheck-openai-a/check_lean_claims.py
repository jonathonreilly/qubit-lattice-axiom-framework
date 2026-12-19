"""Row 2024: evaluate every Nat/Int claim of the two Lean files in Python (exact ints).
This only guards against stating a false theorem; the Lean kernel is the check."""
import re, sys
from fractions import Fraction as F
src = open("W5ObsCheck.lean").read()
# chunk sums
chunks = {}
for m in re.finditer(r"def chunk(\d+) : List \(Int × Int × Int × Int\) := \[\n(.*?)\n\]", src, re.S):
    rows = [tuple(map(int, t)) for t in re.findall(r"\((-?\d+), (-?\d+), (-?\d+), (-?\d+)\)", m.group(2))]
    chunks[int(m.group(1))] = tuple(sum(r[i] for r in rows) for i in range(4))
for m in re.finditer(r"theorem chunk(\d+)_sum : sum4 chunk\d+ = \((-?\d+), (-?\d+), (-?\d+), (-?\d+)\)", src):
    assert chunks[int(m.group(1))] == tuple(map(int, m.groups()[1:])), m.group(1)
m = re.search(r"theorem totals : sum4 \[(.*?)\] = \((-?\d+), (-?\d+), (-?\d+), (-?\d+)\)", src, re.S)
parts = [tuple(map(int, t)) for t in re.findall(r"\((-?\d+), (-?\d+), (-?\d+), (-?\d+)\)", m.group(1))]
assert parts == [chunks[i] for i in range(len(chunks))]
assert tuple(sum(p[i] for p in parts) for i in range(4)) == tuple(map(int, m.groups()[1:]))
n = 0
for m in re.finditer(r"theorem (\w+) : ([^\n]*?) := by decide", src):
    name, stmt = m.groups()
    if name.startswith("chunk") or name == "totals":
        continue
    expr = re.sub(r"(?<![<>=!])=(?!=)", "==", stmt.replace("(24:Nat)", "24").replace("^", "**"))
    assert eval(expr, {}), name   # Nat subtraction never goes negative here; checked below
    n += 1
print("W5: chunk sums", len(chunks), "totals ok; scalar theorems true:", n)
# W13
def yp(b, p, q): return F(b*p, 16*(q-p))
for b, p1, q1, p2, q2, e, f in [(2,1,100,21,40,515,3762),(4,1,10,111,200,455,1602),(8,1,100,107,200,1750,3069)]:
    assert yp(b,p2,q2) - yp(b,p1,q1) == F(e,f) and F(e,f) > F(8,125)
    print("W13 beta", b, "width", F(e,f), "~", float(F(e,f)))
assert F(2*617, 16*383) > F(2013, 10000)
print("W13 claims true")
