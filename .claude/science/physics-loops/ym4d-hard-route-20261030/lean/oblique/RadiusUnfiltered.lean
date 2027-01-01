import RadiusAllTimes

/-! Monotonicity down to the middle of the box,
including both parities. Compare a central maximum to the
boundary by reflection without dividing by a reading. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace LinkMirror
open Overlap.Two

variable {B a b : ℕ} (per : N = 2*B) (bp : 0 ≤ β) (inv : Band.invariant f)
  (h : f ∈ oddSlab)

theorem reverse_value (f : Obs G N) (t : ℕ) (le : t ≤ N) :
    V β f (N-t) = V β f t := by
  have u := slide_pair β f (t:ZMod N) 0
  rw [slide_zero,Columns.sym,zero_sub] at u
  rw [V,Nat.cast_sub le,ZMod.natCast_self,zero_sub,← u]
  rfl

include per bp inv h in
theorem down (lo : 8 ≤ a) (le : a ≤ b) (hi : a+b ≤ N) : V β f b ≤ V β f a := by
  let D := Icc a (N-a)
  have v : b ∈ D := mem_Icc.mpr ⟨le,by omega⟩
  obtain ⟨t,m,w⟩ := exists_max_image D (V β f) ⟨b,v⟩
  obtain ⟨l,u⟩ := mem_Icc.mp m
  let r := min t (N-t)
  have e : V β f t = V β f r := by
    unfold r
    rcases le_total t (N-t) with p|p
    · rw [min_eq_left p]
    rw [min_eq_right p,reverse_value β _ _ (by omega)]
  have k : a ≤ r := by omega
  have d : 2*r-a ∈ D := mem_Icc.mpr ⟨by omega,by omega⟩
  have z := sign_all β per bp inv h lo (by omega)
  have y : V β f r ^ 2 ≤ V β f a * V β f r :=
    (midpoint β per bp inv h lo k (by omega)).trans
      (mul_le_mul_of_nonneg_left ((w _ d).trans_eq e) z)
  refine (w _ v).trans (e.le.trans ?_)
  by_contra! g
  exact (not_lt_of_ge y) (by rw [sq]; exact mul_lt_mul_of_pos_right g (z.trans_lt g))

theorem clover_down (per : N = 2*B) (bp : 0 ≤ β) (lo : 8 ≤ a) (le : a ≤ b)
    (hi : a+b ≤ N) : V β (clover N) b ≤ V β (clover N) a :=
  down β per bp Shear.gauge_invariant Shear.odd lo le hi

#print axioms reverse_value
#print axioms down
#print axioms clover_down
end LinkMirror
end ObliqueWilson.Time.Staple.Radius
