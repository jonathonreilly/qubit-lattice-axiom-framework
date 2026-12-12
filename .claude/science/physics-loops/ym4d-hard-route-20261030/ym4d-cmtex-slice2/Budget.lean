import Init
/-! Rational arithmetic behind section 2.2 of library/cmtex-slice-r2.md.
    Only these inequalities between rationals are checked by the kernel.
    The analytic steps (log(1+x) <= x, -log(1-x) <= x/(1-x), e^B - 1 <= B + B^2/(2(1-B)))
    are written steps of the note. -/
namespace SliceR2

def a : Rat := 73 / 10000
def Bsq : Rat := 1536 * a * a * (234 / 1000 + (24 / 10000) * ((16 / 9) * (15 / 4) + 51 / 100))
def Bhi : Rat := 20564 / 1000000
def d : Rat := 14416 / 100000
def c : Rat := 105 / 1000
def xi : Rat := 1096 / 100000

theorem Bsq_eq : Bsq = 502039761 / 24414062500 := by decide +kernel
#print axioms Bsq_eq
theorem Bsq_lt : Bsq < Bhi := by decide +kernel
#print axioms Bsq_lt
/-- d^2 dominates the bound B + B^2/(2(1-B)) of e^B - 1 at B = Bhi. -/
theorem d_ok : Bhi + Bhi * Bhi / (2 * (1 - Bhi)) ≤ d * d := by decide +kernel
#print axioms d_ok
/-- c^2 + 2cd/(1-cd) < 1/16 - Bhi: the right side of round 1's (30) fits the budget at c = 0.105. -/
theorem budget : c * c + 2 * c * d / (1 - c * d) < 1 / 16 - Bhi := by decide +kernel
#print axioms budget
/-- Xi <= 0.01096 gives e^Xi - 1 <= c^2. -/
theorem xi_ok : xi + xi * xi / (2 * (1 - xi)) ≤ c * c := by decide +kernel
#print axioms xi_ok

end SliceR2
