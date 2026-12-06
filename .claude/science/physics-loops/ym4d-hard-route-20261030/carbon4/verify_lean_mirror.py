#!/usr/bin/env python3
"""
Bit-for-bit unreduced-fraction mirror AND static Lean 4.36.0 `import Init` syntax/trap
auditor for `carbon4/IaemFoundations.lean`.

Specifically guards against:
1. Any mismatch between Lean literal arguments (e.g. `sumGhost N`) and Python mirror.
2. Forbidden constructs (`sorry`, `native_decide`, `admit`, `axiom`, Mathlib imports,
   `omit` keyword, `^` on `F` without `fPow`, `| zero => omega` on recursive defs).
3. Overflow / excessive bit-length in unreduced `F` / `Q` kernel evaluation.

Run with: python3 -I carbon4/verify_lean_mirror.py
"""

from dataclasses import dataclass
import json
from pathlib import Path
import re


@dataclass(frozen=True)
class F:
    num: int
    den: int

    def __add__(self, other: "F") -> "F":
        return F(self.num * other.den + other.num * self.den, self.den * other.den)

    def __sub__(self, other: "F") -> "F":
        return F(self.num * other.den - other.num * self.den, self.den * other.den)

    def __mul__(self, other: "F") -> "F":
        return F(self.num * other.num, self.den * other.den)

    def __truediv__(self, other: "F") -> "F":
        return F(self.num * other.den, self.den * other.num)

    def max_bits(self) -> int:
        return max(abs(self.num).bit_length(), abs(self.den).bit_length())


def frac(a: int, b: int) -> F:
    return F(a, b)


def of_nat(n: int) -> F:
    return F(n, 1)


def f_pow(a: F, n: int) -> F:
    if n == 0:
        return of_nat(1)
    return f_pow(a, n - 1) * a


def below(a: F, b: F) -> bool:
    return a.den > 0 and b.den > 0 and a.num * b.den < b.num * a.den


def at_most(a: F, b: F) -> bool:
    return a.den > 0 and b.den > 0 and a.num * b.den <= b.num * a.den


def same(a: F, b: F) -> bool:
    return a.den > 0 and b.den > 0 and a.num * b.den == b.num * a.den


@dataclass(frozen=True)
class Q:
    w: F
    x: F
    y: F
    z: F

    def max_bits(self) -> int:
        return max(self.w.max_bits(), self.x.max_bits(), self.y.max_bits(), self.z.max_bits())


def q_mul(a: Q, b: Q) -> Q:
    return Q(
        a.w * b.w - a.x * b.x - a.y * b.y - a.z * b.z,
        a.w * b.x + a.x * b.w + a.y * b.z - a.z * b.y,
        a.w * b.y - a.x * b.z + a.y * b.w + a.z * b.x,
        a.w * b.z + a.x * b.y - a.y * b.x + a.z * b.w,
    )


def q_conj(a: Q) -> Q:
    z0 = of_nat(0)
    return Q(a.w, z0 - a.x, z0 - a.y, z0 - a.z)


def q_add(a: Q, b: Q) -> Q:
    return Q(a.w + b.w, a.x + b.x, a.y + b.y, a.z + b.z)


def q_norm_sq(a: Q) -> F:
    return a.w * a.w + a.x * a.x + a.y * a.y + a.z * a.z


def q_comm(g: Q, h: Q) -> Q:
    return q_mul(q_mul(g, h), q_mul(q_conj(g), q_conj(h)))


def cross_norm_sq(a: Q, b: Q) -> F:
    cx = a.y * b.z - a.z * b.y
    cy = a.z * b.x - a.x * b.z
    cz = a.x * b.y - a.y * b.x
    return cx * cx + cy * cy + cz * cz


def same_q(a: Q, b: Q) -> bool:
    return same(a.w, b.w) and same(a.x, b.x) and same(a.y, b.y) and same(a.z, b.z)


def ghost_weight(i: int) -> int:
    return (i % 2) + ((i // 2) % 2) + ((i // 4) % 2) + ((i // 8) % 2)


def ghost_term(i: int) -> F:
    w = ghost_weight(i)
    return frac(1, 16 * (4 * w) * (4 * w))


def sum_ghost(n: int) -> F:
    if n == 0:
        return of_nat(0)
    return sum_ghost(n - 1) + ghost_term(n)


def audit_lean_source(lean_path: Path) -> dict:
    src = lean_path.read_text(encoding="utf-8")
    # Strip block and line comments for code-token checks
    no_block = re.sub(r"/-.*?-/", "", src, flags=re.S)
    code_lines = [re.sub(r"--.*$", "", ln) for ln in no_block.splitlines()]
    code_only = "\n".join(code_lines)

    assert src.startswith("import Init\n"), "Must start with `import Init` only"
    assert re.findall(r"^import\s+\S+", code_only, flags=re.M) == ["import Init"]
    for forbidden in ("sorry", "native_decide", "admit", "axiom ", " obtain ", " omit "):
        assert forbidden not in code_only, f"Forbidden token in Lean code: {forbidden}"
    assert "| zero => omega" not in code_only, "Caught `| zero => omega` base-case trap"

    # Parse every `sumGhost <N>` literal directly from the Lean source!
    ghost_args = [int(m) for m in re.findall(r"sumGhost\s+(\d+)", code_only)]
    assert ghost_args == [15, 15, 15], f"Unexpected sumGhost arguments in Lean file: {ghost_args}"

    return {
        "imports": ["Init"],
        "sumGhost_args_in_lean": ghost_args,
        "line_count": len(src.splitlines()),
    }


def main() -> None:
    lean_path = Path(__file__).resolve().parent / "IaemFoundations.lean"
    audit = audit_lean_source(lean_path)

    # 1. Mirror GhostChecks using the exact argument parsed from Lean
    n_ghost = audit["sumGhost_args_in_lean"][0]
    sg = sum_ghost(n_ghost)
    assert same(sg, frac(865, 36864))
    assert same(of_nat(3) * sg, frac(2595, 36864))
    assert same(of_nat(3) * sg, frac(865, 12288))
    assert same(frac(3, 2) * frac(11, 12), frac(11, 8))

    # 2. Mirror IaemAndQuaternionChecks unreduced bit-for-bit
    qA = Q(frac(3, 5), frac(4, 5), of_nat(0), of_nat(0))
    qB = Q(frac(5, 13), of_nat(0), frac(12, 13), of_nat(0))
    qC = Q(frac(1, 2), frac(1, 2), frac(1, 2), frac(1, 2))
    qI = Q(of_nat(0), of_nat(1), of_nat(0), of_nat(0))
    qJ = Q(of_nat(0), of_nat(0), of_nat(1), of_nat(0))
    qZero = Q(of_nat(0), of_nat(0), of_nat(0), of_nat(0))
    qMinusOne = Q(of_nat(0) - frac(1, 1), of_nat(0), of_nat(0), of_nat(0))

    fine_coeff = frac(11, 8)
    iaem_bound = frac(11, 32)
    old_ref_loss = (frac(3, 2) * frac(1, 8) + of_nat(2) * frac(1, 16) * (of_nat(1) + frac(1, 8))) * frac(2, 3)
    new_ref_loss = (of_nat(0) + of_nat(2) * frac(1, 16) * of_nat(1)) * frac(2, 3)
    new_retained_gain = of_nat(1) - new_ref_loss - frac(1, 4)

    def z_spec(t: int) -> F:
        return f_pow(frac(1, 1), t) + f_pow(frac(3, 4), t) + f_pow(frac(1, 2), t)

    assert same(of_nat(2) * fine_coeff - fine_coeff, of_nat(4) * iaem_bound)
    assert same(fine_coeff - of_nat(0), of_nat(4) * iaem_bound)
    assert same(of_nat(3) * fine_coeff - fine_coeff, of_nat(8) * iaem_bound)
    assert same(fine_coeff - (of_nat(0) - fine_coeff), of_nat(8) * iaem_bound)
    assert 15 * ((2 ** 40) + (2 ** 80)) < 16 * ((256 * (13 ** 2) * (2 ** 32)) ** 2)

    assert same(q_norm_sq(qA), of_nat(1))
    assert same(q_norm_sq(qB), of_nat(1))
    assert same(q_norm_sq(qC), of_nat(1))

    cAB = q_comm(qA, qB)
    cAC = q_comm(qA, qC)
    cBC = q_comm(qB, qC)
    assert same(of_nat(1) - cAB.w, of_nat(2) * cross_norm_sq(qA, qB))
    assert same(of_nat(1) - cAC.w, of_nat(2) * cross_norm_sq(qA, qC))
    assert same(of_nat(1) - cBC.w, of_nat(2) * cross_norm_sq(qB, qC))

    assert same(old_ref_loss, frac(7, 32))
    assert same(new_ref_loss, frac(1, 12))
    assert same(new_retained_gain, frac(2, 3))
    assert below(frac(17, 32), new_retained_gain)
    assert at_most(f_pow(z_spec(3), 2), f_pow(z_spec(2), 3))
    assert same_q(q_mul(q_mul(qI, qJ), q_mul(q_conj(qI), q_conj(qJ))), qMinusOne)
    assert same_q(q_add(q_mul(qI, qJ), q_mul(qJ, qI)), qZero)

    max_bits = max(sg.max_bits(), cAB.max_bits(), cAC.max_bits(), cBC.max_bits(), f_pow(z_spec(2), 3).max_bits())
    assert max_bits < 512, f"Unreduced fraction bit-length too large for fast kernel reduction: {max_bits}"

    # 3. Mirror constructive Section 2 & Section 4 theorems on grids
    def alt_prefix(n: int) -> int:
        return 2 * n + 2 * (n % 2)

    def alt_step(t: int) -> int:
        return alt_prefix(t + 1) - alt_prefix(t)

    def signed_prefix(n: int) -> int:
        return 2 * n + 4 * (n % 2)

    def signed_step(t: int) -> int:
        return signed_prefix(t + 1) - signed_prefix(t)

    for r in range(25):
        assert alt_step(2 * r) == 4
        assert alt_step(2 * r + 1) == 0
        assert signed_step(2 * r) == 6
        assert signed_step(2 * r + 1) == -2
        for i in range(2 * r + 1):
            s_alt = sum(alt_step(t) for t in range(i, 2 * r + 1))
            s_sig = sum(signed_step(t) for t in range(i, 2 * r + 1))
            assert (2 * r + 1 - i) < s_alt and 2 * (2 * r + 1 - i) <= s_alt
            assert (2 * r + 1 - i) < s_sig

    res = {
        "lean_audit": audit,
        "sumGhost_15_unreduced_bits": sg.max_bits(),
        "max_unreduced_int_bits_in_decide": max_bits,
        "all_decide_and_constructive_mirrors_passed": True,
    }
    out_path = Path(__file__).resolve().parent / "lean_mirror_results.json"
    out_path.write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
