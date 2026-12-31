import WilsonSliceSusDecay

/-! Reflection-odd sources have a negative tail on the even
sublattice. The sum of the signed correlations is a variance. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

def oddSlab : Submodule ℝ (Obs G N) where
  carrier := {f | near f ∧ ∀ u, theta u f = -slide 2 (2*u) f}
  zero_mem' := by
    refine ⟨fun _ _ _ => rfl,fun u => ?_⟩
    rw [map_zero,neg_zero]
    rfl
  add_mem' := by
    rintro f g ⟨p,q⟩ ⟨s,t⟩
    refine ⟨?_,fun u => ?_⟩
    · intro U V e
      simp only [ContinuousMap.add_apply,p U V e,s U V e]
    rw [map_add,neg_add,← q u,← t u]
    rfl
  smul_mem' := by
    rintro c f ⟨p,q⟩
    refine ⟨?_,fun u => ?_⟩
    · intro U V e
      simp only [ContinuousMap.smul_apply,p U V e]
    rw [map_smul,← smul_neg,← q u]
    rfl

variable {B : ℕ} (per : N = 2*B) {j : Fin 4} {f g : Obs G N}
include per

theorem sign (h : rotate j f ∈ oddSlab) {d : ℕ} (lo : 4 ≤ d) (hi : d+4 ≤ B) :
    cross β j f f (2*d) ≤ 0 := by
  have p := Columns.positive β per lo hi h.1
  rw [h.2 d,map_neg] at p
  rw [rotate_cross]
  exact neg_nonneg.mp p

theorem pair (h : rotate j f ∈ oddSlab) (k : rotate j g ∈ oddSlab)
    {d : ℕ} (lo : 4 ≤ d) (hi : d+4 ≤ B) :
    2 * cross β j f g (2*d) ≤ -cross β j f f (2*d) - cross β j g g (2*d) := by
  have a := oddSlab.neg_mem k
  have m := Columns.mirror β per lo hi h.1 a.1
  rw [a.2 d,h.2 d,map_neg (slide 2 _),neg_neg,map_neg,sym β (-rotate j g),map_neg,
    sym β _ (rotate j g)] at m
  rw [rotate_cross β j f g,rotate_cross β j f f,rotate_cross β j g g]
  exact m

theorem summed (h : rotate j f ∈ oddSlab) :
    (∑ d ∈ range B, |cross β j f f (2*d)|) + chi β B j f ≤ 16 * Q β f := by
  rw [← total β per,← sum_add_distrib]
  have p : ∀ d ∈ range B, |cross β j f f (2*d)| + cross β j f f (2*d) ≤
      if d ∈ fringe B then 2 * Q β f else 0 := by
    intro d hd
    split_ifs with k
    · have t := contact β j (2*(d:ZMod N)) f f
      have u := low β j f (2*d)
      have r : |cross β j f f (2*d)| ≤ Q β f := abs_le.mpr ⟨u,by linarith⟩
      linarith
    simp only [fringe,mem_filter,hd,true_and,not_not] at k
    rw [abs_of_nonpos (sign β per h k.1 k.2),neg_add_cancel]
  refine (sum_le_sum p).trans ?_
  rw [← sum_filter,show (range B).filter (· ∈ fringe B) = fringe B by
    ext i; simp only [fringe,mem_filter,and_self_left],sum_const,nsmul_eq_mul]
  have n : ((fringe B).card:ℝ) ≤ 8 := by exact_mod_cast width B
  linarith only [mul_le_mul_of_nonneg_right n (nonneg β f)]

#print axioms sign
#print axioms pair
#print axioms summed
end ObliqueWilson.Time.Shear
