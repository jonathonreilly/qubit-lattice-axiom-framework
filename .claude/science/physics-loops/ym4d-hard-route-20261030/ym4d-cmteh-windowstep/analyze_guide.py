"""Apply the reading rules recorded before the run. Run with Python 3."""

import json
from collections import defaultdict
from math import hypot, isfinite

from run_guide import arguments, parameters, raw_path, schedule


def load_estimates(followup, directory):
    expected = {job[-1]: job[:-1] for job in schedule(followup)}
    groups = defaultdict(list)
    for line in raw_path(directory, followup).read_text().splitlines():
        row = json.loads(line)
        grid, n, h, b, discard, sweeps, replica = expected.pop(row["seed"])
        actual = tuple(row[k] for k in ("grid", "n", "d", "beta", "ntherm", "nmeas", "replica"))
        if actual != (grid, n, h, b / 10, discard, sweeps, replica):
            raise ValueError("raw geometry or schedule mismatch")
        m, e = row["H"], row["err"]
        if not (isfinite(m) and isfinite(e) and e > 0):
            raise ValueError("invalid chain mean or standard error")
        groups[grid, n, h, b].append((m, e))
    if expected:
        raise ValueError("missing seeds")
    result = {}
    for key, ((m1, e1), (m2, e2)) in groups.items():
        result[key] = (m1 + m2) / 2, max(hypot(e1, e2), abs(m1 - m2)) / 2
    return result


def value(m, e):
    return f"{m:.4f} ± {e:.4f}"


def main():
    opts = arguments()
    followup = opts.followup
    estimates = load_estimates(followup, opts.output_dir)
    parent_heights, betas, floor_sides, _ = parameters(followup)
    print("| d | n | n/(2d) | β | H(d) | H(2d) | Δ | R | GUIDE |")
    print("|---:|---:|---:|---:|---:|---:|---:|---:|:---|")
    for d, sides in parent_heights.items():
        for n in sides:
            for b in betas:
                m, e = estimates["wide", n, d, b]
                m2, e2 = estimates["wide", n, 2 * d, b]
                se = hypot(e, e2)
                delta = m - m2
                r = delta - 0.05 * min(m, 1)
                if m + 3 * e < 0.05 or m - 3 * e > 3:
                    label = "outside"
                elif m - 3 * e < 0.05 or m + 3 * e > 3:
                    label = "edge"
                elif r > 3 * se:
                    label = "favorable"
                elif r < -3 * se:
                    label = "adverse"
                else:
                    label = "unresolved"
                print(f"| {d} | {n} | {n/(2*d):g} | {b/10:.1f} | {value(m,e)} | "
                      f"{value(m2,e2)} | {value(delta,se)} | {r:.4f} | {label} |")
    print()
    print("| n | Q₈ | Q₁₆ | Q₈ − Q₁₆ | Positive plateau compatible |")
    print("|---:|---:|---:|---:|:---|")
    tall = {}
    for n in floor_sides:
        pair = []
        for h in (8, 16):
            m, e = estimates["floor", n, h, 20]
            pair.append((n * m / h, n * e / h))
        (q, e), (qq, ee) = pair
        tall[n] = qq, ee
        diff, ed = q - qq, hypot(e, ee)
        label = "yes" if min(q - 3*e, qq - 3*ee) > 0 and abs(diff) <= 3*ed else "no"
        print(f"| {n} | {value(q,e)} | {value(qq,ee)} | {value(diff,ed)} | {label} |")
    print()
    for n in floor_sides[:-1]:
        m, e = tall[n]
        m2, e2 = tall[n + 1]
        delta, se = m - m2, hypot(e, e2)
        if delta > 3 * se:
            verdict = "resolved decrease"
        elif delta < -3 * se:
            verdict = "resolved increase"
        else:
            verdict = "unresolved"
        print(f"Q₁₆({n}) − Q₁₆({n+1}) = {value(delta,se)} ({verdict}).")


if __name__ == "__main__":
    main()
