import WilsonPlaneSpatialCost

/-! A temporal ratio is the full half ratio times a bounded
multiplier on the first plane. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Temporal
open Fold Wave Information Information.Junction Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N] (L : Slab N) (x : Site N) {i : Fin 4} (hi : i < 2)
  (r : SU) (l : L.a = 5) (h : (x 2).val = 5)
variable (β : ℝ)

def correction : Obs G N :=
  ⟨fun U => Real.exp (-β * rest L x hi r U),
    Real.continuous_exp.comp (continuous_const.mul (rest_cont L x hi r))⟩

include l h in
theorem correction_read : (Strip.one N 5).reads (correction L x hi r β) := by
  intro U V
  have k : rest L x hi r ((Strip.one N 5).join U V) = rest L x hi r U := by
    apply rest_kept L x hi r l h
    intro y hy
    have e : (Strip.one N 5).has y := (Strip.has _ _).mpr hy
    unfold Region.has at e
    simp [Region.join,sew,e]
  exact congrArg (fun w => Real.exp (-β * w)) k

theorem correction_bound (U : Field G N) : |correction L x hi r β U| ≤ cap β := by
  simp only [correction,ContinuousMap.coe_mk,abs_of_pos (Real.exp_pos _),cap]
  apply Real.exp_monotone
  refine (le_abs_self _).trans ?_
  rw [abs_mul,abs_neg,mul_comm]
  exact mul_le_mul_of_nonneg_right (rest_le L x hi r U) (abs_nonneg β)

include l h in
theorem multiplier (U : Field G N) :
    (halfRatio ct β (leg i r) x L true * correction L x hi r β) U =
      TraceApprox.shifted β r (Response.loop (face x hi) U) := by
  let V := changeLinks (leg i r) x U
  let f := face x hi
  let A (W : Field G N) := ∑ p : Face N, Split.fraction L.depth true p *
    YangMills.Wilson.energy G W p
  have e : A U - A V = rest L x hi r U + effect L x (i:=i) r f U := by
    unfold A
    rw [← sum_sub_distrib]
    simp only [← mul_sub]
    exact (sum_erase_add (s:=univ) (fun p => effect L x (i:=i) r p U) (mem_univ f)).symm
  have v : effect L x (i:=i) r f U =
      τ (r * Response.loop f U) - τ (Response.loop f U) := by
    rw [effect,primary L x hi l h,one_mul]
    change (1-τ (Response.loop f U)) - (1-τ (Response.loop f V)) = _
    rw [show Response.loop f V = _ from read x hi r h U]
    ring
  rw [v] at e
  change Real.exp (-β * A V) / Real.exp (-β * A U) * Real.exp (-β * rest L x hi r U) =
    Real.exp (β * (τ (r * Response.loop f U) - τ (Response.loop f U)))
  rw [← Real.exp_sub,← Real.exp_add]
  congr 1
  linarith only [congrArg (fun z => β*z) e]

#print axioms correction_read
#print axioms correction_bound
#print axioms multiplier
end ObliqueWilson.Time.Temporal
