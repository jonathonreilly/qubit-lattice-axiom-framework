import WilsonSliceCap

/-!
Use one lower path of width 2R-4 or 2R-3, with the bulk removed.
The half period H may be odd.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Transfer
open Fold Wave Split Information

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (w : Shift N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)

def scale (G : GaugeModel) (N : ℕ) [NeZero N] (β : ℝ) (H : ℕ) :=
  Real.exp (Real.log ((Z G N β)⁻¹) / H)

omit [SecondCountableTopology G.Carrier] in
theorem scale_pos (G : GaugeModel) (N : ℕ) [NeZero N] (β : ℝ) (H : ℕ) :
    0 < scale G N β H := Real.exp_pos _

include ct in
theorem scale_eq : scale G N β w.H ^ w.H = (Z G N β)⁻¹ := by
  have h : 0 < (w.H:ℝ) := by exact_mod_cast (by have := w.room; omega : 0 < w.H)
  rw [scale,← Real.exp_nat_mul,mul_div_cancel₀ _ h.ne',Real.exp_log (inv_pos.mpr (Z_pos G ct N β))]

def endpoint (j R : ℕ) := w.H/2+j+2-R

def thermal (j R : ℕ) :=
  mass β (profile ct β w.inner (scale G N β w.H) j false (endpoint w j R))

structure Fits (j R n : ℕ) : Prop where
  shift : w.a + 2*j = w.b
  start : 0 < j
  small : w.b+7 ≤ R
  large : (6*n+6)*R ≤ w.H
  pos : 0 < n

namespace Fits
variable {w} {j R n : ℕ} (h : Fits w j R n)
include h
omit [NeZero N]

theorem basic : 3 ≤ R ∧ j ≤ R ∧ 12*R ≤ w.H ∧ 6*(n*R)+6*R ≤ w.H := by
  have := h.shift
  have := h.small
  have t := h.large
  rw [Nat.add_mul, Nat.mul_assoc] at t
  have u := Nat.mul_le_mul_right R h.pos
  rw [Nat.one_mul] at u
  omega

theorem limit :
    space w.inner (endpoint w j R) ∧
    n*(2*R+j)+2*j ≤ endpoint w j R ∧ R+2*j ≤ endpoint w j R ∧
    w.H+2*j+3 ≤ 2*R+2*endpoint w j R := by
  have a := h.basic
  have := h.shift
  have := h.small
  have := w.per
  have q := Nat.mul_le_mul_left n a.2.1
  rw [Nat.mul_add,Nat.mul_left_comm]
  simp only [space,Shift.inner,endpoint]
  omega

theorem strip_room : space w.inner (3*R) := by
  have := h.basic
  have := h.small
  have := h.shift
  have := w.per
  simp only [space,Shift.inner]
  omega

theorem reach : j ≤ n*(2*R+j) := by
  have a := Nat.mul_le_mul_right (2*R+j) h.pos
  rw [Nat.one_mul] at a
  omega

theorem width : 2*R-4 ≤ w.H+2*j-2*endpoint w j R ∧
    w.H+2*j-2*endpoint w j R ≤ 2*R-3 := by
  have := h.basic
  unfold endpoint
  omega

end Fits
#print axioms scale_eq
#print axioms Fits.limit
#print axioms Fits.width
end ObliqueWilson.Time.Transfer
