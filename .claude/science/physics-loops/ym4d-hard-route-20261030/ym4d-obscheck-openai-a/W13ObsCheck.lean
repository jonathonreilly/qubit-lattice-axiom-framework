/-! Row 2024 (gap-obscheck-openai-a-opus), item W13 (row 1835 part).
Kernel check of the width arithmetic only: y'(r) = s r/(16(1-r)), s = beta,
width >= y'(r_hi) - y'(r_lo) = stated fraction > 0.064 = 8/125.
NOT covered: feasibility of the two witness vectors (50,740 equalities and
394 PSD blocks in 328,493 coordinates per point) and the correctness of the
constraint generator. Init only; `decide`; no `native_decide`. -/

namespace ObsCheckW13

/-- y'(p/q) at s = b, as a pair (numerator, denominator) over Int. -/
def yp (b p q : Int) : Int × Int := (b * p, 16 * (q - p))
/-- a/b - c/d = e/f, cross-multiplied, all denominators positive here. -/
def diffEq (x y : Int × Int) (e f : Int) : Bool :=
  (x.1 * y.2 - y.1 * x.2) * f == e * (x.2 * y.2)
def gtFrac (e f g h : Int) : Bool := decide (e * h > g * f)

theorem width_b2 : diffEq (yp 2 21 40) (yp 2 1 100) 515 3762 = true := by decide
theorem width_b2_gt : gtFrac 515 3762 8 125 = true := by decide
theorem width_b4 : diffEq (yp 4 111 200) (yp 4 1 10) 455 1602 = true := by decide
theorem width_b4_gt : gtFrac 455 1602 8 125 = true := by decide
theorem width_b8 : diffEq (yp 8 107 200) (yp 8 1 100) 1750 3069 = true := by decide
theorem width_b8_gt : gtFrac 1750 3069 8 125 = true := by decide
/-- First table, cutoff 16, beta 2: r = 0 and r = 617/1000 give width > 0.2013. -/
theorem width16_b2 : gtFrac (2*617) (16*(1000-617)) 2013 10000 = true := by decide

end ObsCheckW13

#print axioms ObsCheckW13.width_b2
#print axioms ObsCheckW13.width_b8_gt
