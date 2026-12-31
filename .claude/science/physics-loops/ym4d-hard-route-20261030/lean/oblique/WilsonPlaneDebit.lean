import WilsonPlaneOriented

/-! Collect all remaining nonzero changes of face energy.
The sign cancels the other factors of the forward ratio. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Cylinder
open Fold Wave Information Information.Junction Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob
open Temporal
attribute [local instance] suCompact

open Split
variable {N : ℕ} [NeZero N] (L : Slab N) (x : Site N) {i : Fin 4} (hi : i ≠ 2)
  (hx : L.a ≤ (x 2).val) (fit : (x 2).val+1 < L.b)
variable (β : ℝ) (r : SU)
open scoped Classical in
def others : Finset (Face N) := (Local.affected x).filter (fun p =>
  p ≠ pla x hi ∧ Temporal.hit x i p ∧ whole L.depth true p)

theorem mem_others {p : Face N} : p ∈ others L x hi ↔
    p ∈ Local.affected x ∧ p ≠ pla x hi ∧ Temporal.hit x i p ∧ whole L.depth true p := by
  classical
  exact mem_filter

theorem debit (U : Field G N) :
    ∑ p ∈ univ.erase (pla x hi), effect L x (i:=i) r p U =
      ∑ p ∈ others L x hi, effect L x (i:=i) r p U := by
  symm
  refine sum_subset (fun p h => mem_erase.mpr ⟨((mem_others L x hi).mp h).2.1,mem_univ _⟩) ?_
  intro p hp hn
  by_cases a : p ∈ Local.affected x
  · by_cases b : Temporal.hit x i p
    · have c : ¬whole L.depth true p := fun e =>
        hn ((mem_others L x hi).mpr ⟨a,(mem_erase.mp hp).1,b,e⟩)
      simp [effect,fraction,c]
    simp only [effect,unchanged x r b,sub_self,mul_zero]
  have v : p.val.1 ∉ Local.src x := fun k => a (mem_filter.mpr ⟨mem_univ _,k⟩)
  rw [effect,Local.far_face _ _ v (Junction.fixed (Temporal.leg i r) x U),sub_self,mul_zero]

def repair (U : Field G N) := Real.exp
  (-β * ∑ p ∈ others L x hi, effect L x (i:=i) r p U)

include hx fit in
theorem corrected (U : Field G N) :
    halfRatio ct β (Temporal.leg i r) x L true U * repair L x hi β r U =
      TraceApprox.shifted β r (hol x i U) := by
  let V := changeLinks (Temporal.leg i r) x U
  let A (W : Field G N) := ∑ p : Face N, fraction L.depth true p *
    YangMills.Wilson.energy G W p
  have e : A U - A V = (∑ p ∈ others L x hi, effect L x (i:=i) r p U) +
      effect L x (i:=i) r (pla x hi) U := by
    unfold A
    rw [← debit,← sum_sub_distrib]
    simp only [← mul_sub]
    exact (sum_erase_add (s:=univ) (fun p => effect L x (i:=i) r p U) (mem_univ _)).symm
  have t : effect L x (i:=i) r (pla x hi) U = τ (r * hol x i U) - τ (hol x i U) := by
    have := L.right
    rw [effect,face_weight L x hi hx fit,energy_hol,energy_hol,rotate_hol x hi (by omega)]
    ring
  rw [t] at e
  change Real.exp (-β * A V) / Real.exp (-β * A U) * Real.exp (-β * _) =
    Real.exp (β * (τ (r * hol x i U) - τ (hol x i U)))
  rw [← Real.exp_sub,← Real.exp_add]
  congr 1
  linarith only [congrArg (fun z => β*z) e]

#print axioms debit
#print axioms corrected
end ObliqueWilson.Time.Cylinder
