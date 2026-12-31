import WilsonPlaneExpand

/-! Eliminate a latest spatial link. Each new observable reads
only the other slots and earlier links. The forward changes are
handled separately in the projection estimate. -/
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
variable (β : ℝ) {S : Finset (Link N)}
  (all : ∀ y : Site N, L.a ≤ (y 2).val → (y 2).val ≤ (x 2).val → ∀ j, (y,j) ∈ S)

include hi hx fit all in
theorem compensated_term (u : SU) (A : Reader ℝ) (g : Obs G N) (h : A.uses S g) :
    ∃ w : Obs G N, (combineReader β A).uses S w ∧
      ∀ U, g U * TraceApprox.shifted β u (hol x i U) =
        sendUp L β (Temporal.leg i u) x w U := by
  let m := Temporal.leg i u
  let c := fun U => g U * repair L x hi β u U
  have p : (combineReader β A).uses S (fun U => c (changeLinks m⁻¹ x U)) :=
    (Reader.uses.post (⟨fun z => z.1*z.2,by fun_prop⟩ : C(ℝ × ℝ,ℝ))
      (h.pair (see_repair L x hi fit β u all))).turn m⁻¹ x
  refine ⟨⟨_,p.cont⟩,p,fun U => ?_⟩
  change _ = halfRatio ct β m x L true U * c (changeLinks m⁻¹ x (changeLinks m x U))
  rw [undo_move,← corrected L x hi hx fit]
  unfold c m
  ring

variable {ι : Type} [Fintype ι] (r : ι → SU) (A : ι → Reader ℝ)
  {ε : ℝ} {R : Reader ℝ} {f : Obs G N}

include hi fit hx in
theorem eliminate (a : R.uses S f)
    (all' : ∀ y : Site N, L.a ≤ (y 2).val → (y 2).val ≤ (x 2).val →
      ∀ j, (y,j) ∈ S.erase (nextLink x i))
    (t : expands β (earlier R) r A ε) :
    ∃ w : ι → Obs G N,
      (∀ j, (combineReader β (A j)).uses (S.erase (nextLink x i)) (w j)) ∧
      ∀ U, |f U - ∑ j, sendUp L β (Temporal.leg i (r j)) x (w j) U| ≤ ε := by
  have := L.right
  have b := time_add x i (by omega)
  rw [if_neg hi] at b
  obtain ⟨v,k,l⟩ := open_loop x i a (all' x hx le_rfl _)
    (all' _ (by omega) (by omega) _) (all' x hx le_rfl _)
  obtain ⟨g,c,d⟩ := t _ v k
  choose w u p using fun j => compensated_term L x hi hx fit β all' (r j) (A j) (g j) (c j)
  refine ⟨w,u,fun U => ?_⟩
  have e := d U (hol x i U)
  simp_rw [p] at e
  rw [l]
  exact e

#print axioms compensated_term
#print axioms eliminate
end ObliqueWilson.Time.Cylinder
