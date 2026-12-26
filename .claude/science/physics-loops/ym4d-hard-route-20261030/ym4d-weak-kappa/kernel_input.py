"""Emit link jets as proof hints. Kernel.lean interprets their physical geometry."""

import itertools
import math
from pathlib import Path

import certificate as c

J0 = (c.ZERO,) * 4
PLANES = tuple(itertools.combinations(range(4), 2))


def jet_sum(a, b):
    return tuple(c.add(x, y) for x, y in zip(a, b))


def jet_scale(k, a):
    return tuple(c.scale(k, row) for row in a)


def jet_product(a, b):
    x, u, xu, uu = jet_sum(a, b)
    xu = c.add(xu, c.add(c.cross(a[0], b[1]), c.cross(a[1], b[0])))
    uu = c.add(uu, c.cross(a[1], b[1]))
    return x, u, xu, uu


def field_from_rays(stencil, x, u):
    rays = (x, u, tuple(c.add(a, b) for a, b in zip(x, u)))
    tables = []
    for ray in rays:
        letters = c.scaled_letters(stencil, ray)
        tables.append({key: c.read_word(word, letters) for key, word in stencil.edges.items()})
    field = {}
    for key, (a, b) in tables[0].items():
        au, bu = tables[1][key]
        asum, bsum = tables[2][key]
        assert asum == c.add(a, au)
        mix = c.add(bsum, c.scale(-1, c.add(b, bu)))
        field[key] = a, au, mix, bu
    return field


def path(field, phase, site, steps):
    jet = J0
    for axis, sign in steps:
        end = c.move(site, axis, sign)
        p, t = c.localize(site if sign == 1 else end, phase)
        val = field[p, t, axis]
        jet = jet_product(jet, val if sign == 1 else jet_scale(-1, val))
        site = end
    return jet


def check_chart_input(field, left, x, u):
    """Read the stored coordinate columns back from physical links."""
    ordered = []
    for count in (1, 2, 3):
        for site in c.OFFSETS:
            for axis in c.AXES:
                higher = [i for i in c.AXES if i > axis and site[i]]
                if site[axis] < 1 and len(higher) == count:
                    ordered.append((site, axis, higher[-1]))
    for axis in c.AXES:
        for count in (1, 2, 3):
            for site in c.OFFSETS:
                tr = [i for i in c.AXES if i != axis and site[i]]
                if site[axis] == 1 and len(tr) == count:
                    ordered.append((site, axis, tr[-1]))
    assert len(ordered) == c.COORDS
    for phase in range(3):
        transported = {}
        for site in c.OFFSETS:
            for axis in c.AXES:
                child = field[phase, site, axis]
                if site[axis] < 1:
                    if not any(site[axis+1:]):
                        assert child == J0
                    continue
                tr = tuple((i, site[i]) for i in c.AXES if i != axis and site[i])
                near = path(field, phase, c.ORIGIN, ((axis, 1),) + tr)
                far_phase = (phase + (axis >= 2)) % 3
                far = path(field, far_phase, c.ORIGIN, ((axis, -1),) + tr)
                transported[site, axis] = jet_product(jet_product(near, child), jet_scale(-1, far))
        for i, (site, axis, last) in enumerate(ordered):
            parent = c.move(site, last, -site[last])
            if site[axis] == 1:
                par = jet_scale(-1, transported[parent, axis])
                delta = jet_product(par, transported[site, axis])
            else:
                par = jet_scale(-1, field[phase, parent, axis])
                val = field[phase, site, axis]
                delta = jet_product(val, par) if left else jet_product(par, val)
            index = phase * c.COORDS + i
            assert delta == (c.scale(c.D, x[index]), c.scale(c.D, u[index]), c.ZERO, c.ZERO)


def physical_sums(field):
    """Bivariate physical-link walk, separate from chart-word polarization."""
    blocks, planes = {}, {}
    for phase in range(3):
        for axis in range(4):
            for i, offset in enumerate(c.OFFSETS):
                moves = [(a, v) for a, v in enumerate(offset) if v]
                weight = (24, 24, 12, 4, 1)[len(moves)]
                part = phase, axis, i // 9
                total = blocks.get(part, J0)
                for perm in itertools.permutations(moves):
                    back = tuple((a, -v) for a, v in reversed(perm))
                    word = perm + ((axis, 1),) * 3 + back
                    jet = path(field, phase, c.ORIGIN, word)
                    total = jet_sum(total, jet_scale(weight, jet))
                blocks[part] = total
            total = J0
            for group in range(9):
                total = jet_sum(total, blocks[phase, axis, group])
            assert total == J0, "physical mean has a nonzero coefficient"
        for mu, nu in PLANES:
            peak = energy = deficit = 0
            steps = ((mu, 1), (nu, 1), (mu, -1), (nu, -1))
            for site in c.OFFSETS:
                a, u, xu, uu = path(field, phase, site, steps)
                peak = max(peak, c.dot(a, a))
                energy += c.dot(u, u)
                deficit -= 2 * (c.dot(a, uu) + c.dot(u, xu))
            planes[phase, mu, nu] = (peak, energy, deficit)
    return blocks, planes


def lean_vec(v):
    return "⟨" + ",".join(map(str, v)) + "⟩"


def lean_jet(j):
    return "⟨" + ",".join(map(lean_vec, j)) + "⟩"


def fold_expression(operation, terms, start):
    result = start
    for term in terms:
        result = f"{operation} ({result}) ({term})"
    return result


def table_lookup(values, names):
    # At most ten integer comparisons for the 972-link table.
    def branch(lo, hi):
        if hi - lo == 1:
            return names[values[lo]]
        mid = (hi + lo) // 2
        a, b = branch(lo, mid), branch(mid, hi)
        return a if a == b else f"(if n < {mid} then {a} else {b})"

    return branch(0, len(values))


def table_code(field, x, u):
    values = [field[r, o, a] for r in range(3) for o in c.OFFSETS for a in range(4)]
    names = {jet: f"j{i}" for i, jet in enumerate(dict.fromkeys(values))}
    lines = [f"def {name} : J := {lean_jet(j)}" for j, name in names.items()]
    lines.append("def field (p o mu : Nat) : J :=\n  let n := 324*p+4*o+mu\n  "
                 + table_lookup(values, names))
    rows = [(x[i], u[i], u[i + c.COORDS]) for i in range(c.COORDS)]
    entries = {row: f"row{i}" for i, row in enumerate(dict.fromkeys(rows))}
    lines.extend(f"def {name} : RawRow := {lean_jet(row)}" for row, name in entries.items())
    lines.append("def raw (n : Nat) : RawRow :=\n  " + table_lookup(rows, entries))
    return lines


def make_certificate(left, x, u, polarization, output):
    field = field_from_rays(c.Stencil(left), x, u)
    check_chart_input(field, left, x, u)
    blocks, planes = physical_sums(field)
    peak = max(s[0] for s in planes.values())
    energy = sum(s[1] for s in planes.values())
    deficit = sum(s[2] for s in planes.values())
    m, e, c0, cp, cm = polarization
    assert (peak, energy, deficit) == (m, e, 2*c0-cp-cm)
    order = "Left" if left else "Right"
    flag = "true" if left else "false"
    lines = [(c.HERE / "Kernel.lean").read_text(), "namespace Cubic1922",
             f"namespace {order}"]
    lines.extend(table_code(field, x, u))

    def lemma(name, claim):
        lines.append(f"theorem {name} : {claim} := by decide +kernel")
        return name

    claims, proofs = [], []
    for phase in range(3):
        claim = f"chartPhase field {flag} {phase} = true"
        proofs.append(lemma(f"chart{phase}", claim))
        claims.append(claim)
        claim = f"inputPhase field raw {flag} {phase} = true"
        proofs.append(lemma(f"readBack{phase}", claim))
        claims.append(claim)

    for phase, axis in itertools.product(range(3), range(4)):
        names, terms = [], []
        for i in range(9):
            term = f"blockPart field {phase} {axis} {i}"
            terms.append(term)
            names.append(lemma(f"b{phase}_{axis}_{i}", term + " = " + lean_jet(blocks[phase, axis, i])))
        name = f"block{phase}_{axis}"
        claim = fold_expression("addJ", terms, "one") + " = one"
        lines.append(f"theorem {name} : {claim} := by\n  simp only [{', '.join(names)}] <;> decide +kernel")
        claims.append(claim)
        proofs.append(name)

    names, terms = [], []
    for phase, mu, nu in planes:
        term = f"planeStats field {phase} {mu} {nu}"
        terms.append(term)
        names.append(lemma(f"s{phase}_{mu}_{nu}", term + " = " + lean_vec(planes[phase, mu, nu])))
    lines.append("def allStats : Stats := " + fold_expression("mergeStats", terms, "noStats"))
    lines.append(f"theorem totals : allStats = {lean_vec((peak,energy,deficit))} := by\n"
                 f"  unfold allStats\n  simp only [{', '.join(names)}] <;> decide +kernel")
    passed = peak <= (114 * c.D) ** 2 and energy > 0 and deficit > 43 * 114 * c.D * energy
    claim = "statsPass allStats = " + ("true" if passed else "false")
    lines.append(f"theorem threshold : {claim} := by\n  rw [totals] <;> decide +kernel")
    claims.append(claim)
    proofs.append("threshold")
    ray_passed = peak > 0 and energy > 0 and deficit > 0 and deficit**2 > 43**2 * peak * energy**2
    ray_claim = "rayPass allStats = " + ("true" if ray_passed else "false")
    lines.append(f"theorem normalized : {ray_claim} := by\n  rw [totals] <;> decide +kernel")
    claims.append(ray_claim)
    proofs.append("normalized")
    boundary_den = math.isqrt(peak - 1) + 1
    near = (f"({boundary_den-1}:Int)^2 < allStats.peak ∧ "
            f"allStats.peak ≤ ({boundary_den}:Int)^2 ∧ 0 < allStats.energy")
    lines.append(f"theorem boundaryDen : {near} := by\n  rw [totals] <;> decide +kernel")
    claims.append("(" + near + ")")
    proofs.append("boundaryDen")
    if 4 * peak <= (225 * c.D) ** 2 and 2 * deficit > 44 * 225 * c.D * energy:
        stronger = ("4*allStats.peak ≤ (225*1944:Int)^2 ∧ "
                    "44*225*1944*allStats.energy < 2*allStats.deficit")
        lines.append(f"theorem rescaled : {stronger} := by\n  rw [totals] <;> decide +kernel")
        claims.append("(" + stronger + ")")
        proofs.append("rescaled")
    lines.append("theorem certificate :\n  " + " ∧\n  ".join(claims) + " :=\n  ⟨" +
                 ", ".join(proofs) + "⟩")
    lines.extend(["#print axioms certificate", "#print axioms totals", f"end {order}",
                  "end Cubic1922", ""])
    target = Path(output) / (order + ".lean")
    target.write_text("\n".join(lines))
    print("physical mixed-jet replay agrees; generated", target.name,
          "with", len(field), "link jets", flush=True)
    c.check_memory()
    return target
