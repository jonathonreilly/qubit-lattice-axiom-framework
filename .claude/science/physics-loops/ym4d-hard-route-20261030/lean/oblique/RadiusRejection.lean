import RadiusManyScales

/-! The neighborhood in the one-site update has
depth spread at most one relative to its center. Record the
acceptance error before imposing any smallness bound. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace ReturnPath
open Local

omit [NeZero N] in
theorem step (D : Depth N) (i j : Site N) (h : j ∈ nbr i) : D.r i ≤ D.r j + 1 := by
  obtain ⟨x,a,b⟩ := mem_biUnion.mp h
  rcases mem_insert.mp a with ax|a
  · subst x
    rcases mem_insert.mp b with rfl|b
    · omega
    obtain ⟨k,_,rfl⟩ := mem_image.mp b
    exact (D.near i k).2
  obtain ⟨k,_,rfl⟩ := mem_image.mp a
  have e : i = i - Pi.single k 1 + Pi.single k 1 := (sub_add_cancel _ _).symm
  rcases mem_insert.mp b with rfl|b
  · exact (congrArg D.r e).le.trans (D.near (i - Pi.single k 1) k).1
  obtain ⟨l,_,rfl⟩ := mem_image.mp b
  exact (congrArg D.r e).le.trans (D.face (i - Pi.single k 1) k l)

theorem reject (i : Site N) (U V : Field G N) :
    0 ≤ 1 - accept i β U V ∧ 1 - accept i β U V ≤ 160*|β| := by
  have a := mul_le_mul_of_nonneg_left (delta_max (su_bound 2 (by decide)) i U V) (abs_nonneg β)
  rw [← abs_mul,abs_le] at a
  unfold accept
  constructor
  · exact sub_nonneg.mpr (Real.exp_le_one_iff.mpr (by linarith only [a.2]))
  linarith only [a.1,Real.add_one_le_exp (β * Local.delta i U V / 2 - 80*|β|)]

variable {c : Site N → ℝ}

theorem err (o : Osc f c) (i : Site N) (U V : Field G N) :
    |f U + addMove i β f U V - f (put i U V)| ≤ 160*|β| * c i := by
  have h := reject β i U V
  rw [addMove,show f U + accept i β U V * (f (put i U V) - f U) - f (put i U V)
    = (1-accept i β U V) * (f U - f (put i U V)) by ring,abs_mul,abs_of_nonneg h.1]
  exact mul_le_mul h.2 (o.change i _ _ (put_off i U V)) (abs_nonneg _) (by positivity)

#print axioms step
#print axioms reject
#print axioms err
end ReturnPath
end ObliqueWilson.Time.Staple.Radius
