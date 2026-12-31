import WilsonShearRectangle

/-! The same wall pair works for the entire time interval. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)
namespace Smear
variable {t B : ℕ}

variable {a b : ℕ} (per : N = 2*B) (fit : 8 ≤ B) (f : Obs G N)

def loss (a b : ℕ) :=
  ∑ i ∈ range (b-a), ∑ j ∈ range (B-a-b),
    Q β (delta β per (d:=B-4) (by omega) (by omega) f (a+i+j))

theorem loss_eq (hf : f ∈ oddSlab) (ha : 4 ≤ a) (ab : a ≤ b) (hb : 2*b ≤ B) :
    loss β per fit f a b = 2*(V β f (2*a) - V β f (2*b)) := by
  have h := rectangle (fun i => V β f (2*i)) a (b-a) (B-a-b)
  rw [show a+(b-a) = b by omega,show a+(B-a-b) = B-b by omega,
    show B-b+(b-a) = B-a by omega,mirror_even β per f a (by omega),
    mirror_even β per f b (by omega)] at h
  refine Eq.trans ?_ (h.trans (by ring))
  apply sum_congr rfl
  intro i hi
  apply sum_congr rfl
  intro j hj
  rw [mem_range] at hi hj
  exact increment β per _ _ f hf (by omega) (by omega)

include per in
theorem time_mono (hf : f ∈ oddSlab) (ha : 4 ≤ a) (ab : a ≤ b) (hb : 2*b ≤ B) :
    V β f (2*b) ≤ V β f (2*a) := by
  have h : 0 ≤ loss β per (by omega) f a b :=
    sum_nonneg fun _ _ => sum_nonneg fun _ _ => nonneg β _
  rw [loss_eq β per _ f hf ha ab hb] at h
  linarith

#print axioms loss_eq
#print axioms time_mono
end Smear
end ObliqueWilson.Time.Shear
