"""Row 2024: write the two Lean files (Init only, decide, no native_decide).

W5ObsCheck.lean  : the 2592 group sums of row 1883's 48-point table, their
                   column totals, the endpoints L and H, and the rational
                   comparisons the decision uses.
W13ObsCheck.lean : the exact width floors of row 1835 from its witness r values.

Usage: python3 -I -B make_lean.py <row1883-midpoint48.tsv> <out dir>
"""
import sys
from pathlib import Path

CHUNK = 72


def w5(tsv, out):
    lines = open(tsv).read().splitlines()[1:]
    rows = [tuple(map(int, ln.split())) for ln in lines]
    assert len(rows) == 2592 and len(rows) % CHUNK == 0
    tot = [sum(r[i] for r in rows) for i in range(2, 6)]
    L = []
    L.append("/-! Row 2024 (gap-obscheck-openai-a-opus), item W5.")
    L.append("Kernel check of the FINAL arithmetic of FINISH row 1883 only:")
    L.append("the 2592 group sums of `ym4d-weak-charged/row1883-midpoint48.tsv`")
    L.append("(units 1e-8, columns: charged low, charged high, neutral low, neutral high),")
    L.append("their totals, the endpoints L and H, and the rational comparisons.")
    L.append("NOT covered: the per-node interval bounds that produced each group sum")
    L.append("(inverse witnesses, residuals, phase enclosures). Those remain an external")
    L.append("integer check. Analytic facts used only in comments: exp series lower bound")
    L.append("(gives log 3 < 11/10) and arctan x >= x - x^3/3 (gives pi > 25/8).")
    L.append("Init only; `decide`; no `native_decide`. Lean 4.36.0. -/")
    L.append("")
    L.append("set_option maxRecDepth 200000")
    L.append("set_option maxHeartbeats 0")
    L.append("")
    L.append("namespace ObsCheckW5")
    L.append("")
    L.append("def sum4 : List (Int × Int × Int × Int) → Int × Int × Int × Int")
    L.append("  | [] => (0, 0, 0, 0)")
    L.append("  | (a, b, c, d) :: t => let s := sum4 t; (a + s.1, b + s.2.1, c + s.2.2.1, d + s.2.2.2)")
    L.append("")
    partial = []
    for ci in range(len(rows) // CHUNK):
        part = rows[ci*CHUNK:(ci+1)*CHUNK]
        assert part[0][0] == ci*CHUNK*128 and part[-1][1] == (ci+1)*CHUNK*128
        L.append(f"/-- groups starting at folded nodes {part[0][0]} to {part[-1][0]} -/")
        L.append(f"def chunk{ci} : List (Int × Int × Int × Int) := [")
        body = [f"  ({r[2]}, {r[3]}, {r[4]}, {r[5]})" for r in part]
        L.append(",\n".join(body))
        L.append("]")
        s = tuple(sum(r[i] for r in part) for i in range(2, 6))
        partial.append(s)
        L.append(f"theorem chunk{ci}_sum : sum4 chunk{ci} = ({s[0]}, {s[1]}, {s[2]}, {s[3]}) := by decide")
        L.append("")
    L.append("/-- Column totals equal the four numerators of row 1883's table. -/")
    L.append("theorem totals : sum4 [" + ", ".join(f"({a}, {b}, {c}, {d})" for a, b, c, d in partial)
             + f"] = ({tot[0]}, {tot[1]}, {tot[2]}, {tot[3]}) := by decide")
    L.append("")
    assert tot == [17153852442666, 18514391278139, 7858582381347, 7863869217186]
    d48 = 33177600000000
    L.append("/-- Common denominator d48 = 24^4 * 10^8. -/")
    L.append(f"theorem d48_def : (24:Nat)^4 * 10^8 = {d48} := by decide")
    L.append("")
    L.append("/-- L = (cl + nl)/d48 - 1/625 = 8319783554671/11059200000000 (cross-multiplied). -/")
    L.append(f"theorem L_value : ((17153852442666 + 7858582381347) * 625 - {d48}) * 11059200000000"
             f" = 8319783554671 * ({d48} * 625) := by decide")
    L.append("/-- H = (cu + nu)/d48 + 1/625 = 1057253786213/1327104000000. -/")
    L.append(f"theorem H_value : ((18514391278139 + 7863869217186) * 625 + {d48}) * 1327104000000"
             f" = 1057253786213 * ({d48} * 625) := by decide")
    L.append("")
    L.append("/-- exp(11/10) > 3 by the degree-5 partial sum, so log 3 < 11/10.")
    L.append("    sum_{k<=5} (11/10)^k/k! > 3, times 10^5 * 120. -/")
    L.append("theorem exp_partial : 120*10^5 + 120*11*10^4 + 60*121*10^3 + 20*1331*10^2"
             " + 5*14641*10 + 161051 > 3 * 120 * 10^5 := by decide")
    L.append("/-- 16(1/5 - 1/375) - 4/239 > 25/8, so pi > 25/8 (row 1883 L201).")
    L.append("    Common denominator 375*239*8. -/")
    L.append("theorem machin_partial : 16*(75-1)*239*8 > 4*375*8 + 25*375*239 := by decide")
    L.append("/-- With log 3 < 11/10 and pi > 25/8: c = 11 log3/(3 pi^2) < 7744/18750.")
    L.append("    11*(11/10) / (3*(25/8)^2) = 7744/18750 exactly. -/")
    L.append("theorem c_upper_value : 11*11*64*18750 = 7744*(10*3*625) := by decide")
    L.append("/-- c < 5/12 also (used by row 1883 L201). -/")
    L.append("theorem c_lt_5_12 : 7744*12 < 5*18750 := by decide")
    L.append("/-- DECISION: L > 7744/18750 + 1/16 > c + 1/16, hence b^0 > c + 1/16")
    L.append("    (given the group sums and the hand tail 1/625). Cross-multiplied. -/")
    L.append("theorem decision : 8319783554671 * (18750*16) > (7744*16 + 18750) * 11059200000000 := by decide")
    L.append("/-- Even the 9/32 budget fails: L > 7744/18750 + 9/32. -/")
    L.append("theorem decision_9_32 : 8319783554671 * (18750*32) > (7744*32 + 9*18750) * 11059200000000 := by decide")
    L.append("/-- Sufficient finite target (row 1883 L203): 3/10 - 1/625 + 239/1296 > 5/12 + 1/16;")
    L.append("    and the charged lower total exceeds 3/10 of d48. Denominator 810000. -/")
    L.append("theorem sufficient : 3*81000 - 1296 + 239*625 > 5*67500 + 50625 := by decide")
    L.append(f"theorem charged_low_gt : 17153852442666 * 10 > 3 * {d48} := by decide")
    L.append("/-- Truncation arithmetic (row 1883 L168-L172; |g| fix of check 1903 does not touch it):")
    L.append("    8*(248*(1040000000*MX^2 + 99000*MX) + 4/9)/(2^96 - 1) < 1/625, MX = 7800000. -/")
    L.append("theorem trunc : 625*8*(9*248*(1040000000*7800000^2 + 99000*7800000) + 4) < 9*(2^96 - 1) := by decide")
    L.append("theorem bracket : (17*1650+3840)^2 + 2*1650*4480 < 1040000000 := by decide")
    L.append("")
    L.append("end ObsCheckW5")
    L.append("")
    L.append("#print axioms ObsCheckW5.totals")
    L.append("#print axioms ObsCheckW5.decision")
    L.append("#print axioms ObsCheckW5.trunc")
    (out / "W5ObsCheck.lean").write_text("\n".join(L) + "\n")


def w13(out):
    # (beta, r_low, r_high, claimed width) for the strongest system (row 1835 L226-L230)
    # and the cutoff-16 first-table pair (r = 0 and 617/1000 at beta 2).
    cases = [(2, (1, 100), (21, 40), (515, 3762)),
             (4, (1, 10), (111, 200), (455, 1602)),
             (8, (1, 100), (107, 200), (1750, 3069))]
    L = []
    L.append("/-! Row 2024 (gap-obscheck-openai-a-opus), item W13 (row 1835 part).")
    L.append("Kernel check of the width arithmetic only: y'(r) = s r/(16(1-r)), s = beta,")
    L.append("width >= y'(r_hi) - y'(r_lo) = stated fraction > 0.064 = 8/125.")
    L.append("NOT covered: feasibility of the two witness vectors (50,740 equalities and")
    L.append("394 PSD blocks in 328,493 coordinates per point) and the correctness of the")
    L.append("constraint generator. Init only; `decide`; no `native_decide`. -/")
    L.append("")
    L.append("namespace ObsCheckW13")
    L.append("")
    L.append("/-- y'(p/q) at s = b, as a pair (numerator, denominator) over Int. -/")
    L.append("def yp (b p q : Int) : Int × Int := (b * p, 16 * (q - p))")
    L.append("/-- a/b - c/d = e/f, cross-multiplied, all denominators positive here. -/")
    L.append("def diffEq (x y : Int × Int) (e f : Int) : Bool :=")
    L.append("  (x.1 * y.2 - y.1 * x.2) * f == e * (x.2 * y.2)")
    L.append("def gtFrac (e f g h : Int) : Bool := decide (e * h > g * f)")
    L.append("")
    for b, (p1, q1), (p2, q2), (e, f) in cases:
        L.append(f"theorem width_b{b} : diffEq (yp {b} {p2} {q2}) (yp {b} {p1} {q1}) {e} {f} = true := by decide")
        L.append(f"theorem width_b{b}_gt : gtFrac {e} {f} 8 125 = true := by decide")
    L.append("/-- First table, cutoff 16, beta 2: r = 0 and r = 617/1000 give width > 0.2013. -/")
    L.append("theorem width16_b2 : gtFrac (2*617) (16*(1000-617)) 2013 10000 = true := by decide")
    L.append("")
    L.append("end ObsCheckW13")
    L.append("")
    L.append("#print axioms ObsCheckW13.width_b2")
    L.append("#print axioms ObsCheckW13.width_b8_gt")
    (out / "W13ObsCheck.lean").write_text("\n".join(L) + "\n")


if __name__ == "__main__":
    out = Path(sys.argv[2])
    w5(sys.argv[1], out)
    w13(out)
    print("wrote", out / "W5ObsCheck.lean", out / "W13ObsCheck.lean")
