import RadiusClipIdentity

/-! At all times use the unweighted norm estimate. In the interior of the torus use inverse distance as well. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Board
open Columns
variable {B : ℕ}

def pay (B t : ℕ) : ℝ := if 8 ≤ t ∧ t ≤ B then (t:ℝ)-7 else 1

theorem pay_ge (B t : ℕ) : 1 ≤ pay B t := by
  unfold pay
  split_ifs with h
  · have v : 8 ≤ (t:ℝ) := by exact_mod_cast h.1
    linarith
  exact le_rfl

variable (per : N = 2*B) {g : Obs G N} (a : f ∈ oddSlab) (b : g ∈ oddSlab)
include per a

theorem weighted (t : ℕ) :
    pay B t * |V β f t| ≤ 8 * Q β f := by
  unfold pay
  split_ifs with h
  · have p : 0 ≤ chi β B 2 f := div_nonneg (Columns.nonneg β _) (Nat.cast_nonneg _)
    linarith only [p,Shear.distance β per a h.1 h.2]
  have r := Columns.contact β 2 (t:ZMod N) f f
  rw [one_mul,V,abs_neg,abs_le]
  constructor <;> linarith only [r,Columns.low β 2 f (t:ZMod N),Columns.nonneg β f]

include b
theorem weighted_change (t : ℕ) {z : ℝ} (zp : 0 < z) :
    z * (pay B t * |V β f t - V β g t|) ≤
      4 * (Q β (f+g) + z^2 * Q β (f-g)) := by
  let x := f+g
  let y := f-g
  have k (w : ℝ) := weighted β per
    (oddSlab.add_mem (oddSlab.add_mem a b) (oddSlab.smul_mem w (oddSlab.sub_mem a b))) t
  have u := (mul_le_mul_of_nonneg_left
    (abs_sub (V β (x + z • y) t) (V β (x + (-z) • y) t))
    (zero_le_one.trans (pay_ge B t)))
  unfold x y at u
  rw [V_difference,abs_mul,abs_of_pos (by positivity : 0 < 4*z),mul_add] at u
  linarith only [u,k z,k (-z),Q_both β (f+g) (f-g) z]

#print axioms pay_ge
#print axioms weighted
#print axioms weighted_change
end Board
end ObliqueWilson.Time.Staple.Radius
