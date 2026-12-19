"""Print the held-out cells for the report. Run after check.py."""
import json
import os
from pathlib import Path

root = Path(os.environ.get("TNFREE_DATA", Path(__file__).resolve().parent))
cells = [json.loads(s) for s in (root/"cells.jsonl").read_text().splitlines()]
tests = [r for r in cells if r.get("phase")=="test"]


def interval(r):
    label = "" if r["valid"] else " *"
    return f'{r["estimate"]:.3f} [{r["lo"]:.3f}, {r["hi"]:.3f}]{label}'


print("## Held-out measurements\n")
print("Each entry is the test mean on its stated scale, followed by the transformed five-SE interval. Columns flat, pattern a and rough were fixed in advance. Only the last column used training data to choose an end. An asterisk marks a failed split. The JSON lines preserve the unsquared B, its SE and both split diagnostics.\n")
for depth in (1,2,0):
    title = f"TN-a, free depth {depth}, lower test for 4α²" if depth else "TN-b, base law, lower test for b₀"
    print(f"### {title}\n")
    print("| β | Side | Flat | Pattern a | Rough | Search winner | Winner on held-out data |")
    print("|---:|---:|---|---|---|---|---|")
    for beta in (1.02,1.1,1.2):
        for side in (4,6,8):
            sub = {r["end"]:r for r in tests if (r["side"],r["beta"],r["depth"])==(side,beta,depth)}
            if len(sub)!=4:
                continue
            adv, = sub.keys()-{"flat","pattern-a","rough"}
            cols = [f"{beta:.2f}",str(side),*(interval(sub[e]) for e in ("flat","pattern-a","rough")),
                    adv, interval(sub[adv])]
            print("| "+" | ".join(cols)+" |")
    print()

print("### Independent-link null\n")
print("| Side | B, estimated | B, reference | Five SE | Outer mean | Outer reference | Five SE | Check |")
print("|---:|---:|---:|---:|---:|---:|---:|---|")
for r in cells:
    if r.get("phase")=="null":
        print(f'| {r["side"]} | {r["B"]:.5f} | {r["reference_B"]:.5f} | {5*r["se"]:.5f} | '
              f'{r["outer"]:.5f} | {r["outer_ref"]:.5f} | {5*r["outer_se"]:.5f} | '
              f'{"pass" if r["valid"] else "fail"} |')
