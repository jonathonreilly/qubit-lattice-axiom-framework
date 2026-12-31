import WilsonPlaneConfined

/-! Remove a latest spatial link while growing the spatial
radius by one. A latest temporal link only needs averaging. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.LocalTrial
open Fold Wave Information Information.Junction Information.Patch Overlap.Two
open Response Cylinder
attribute [local instance] Response.countable Response.prob Cylinder.suCompact

variable {N : ℕ} [NeZero N]
open Temporal
open scoped Classical

variable (L : Slab N) (β : ℝ) {t k d : ℕ} {S : Finset (Link N)}
  {R : Reader ℝ} {f : Obs G N} {ι : Type} [Fintype ι]

theorem spatial (l : L.a = 5) (x : Site N) {i : Fin 4} (hi : i ≠ 2) (hx : L.a ≤ (x 2).val)
    (fit : (x 2).val+1 < L.b) (r : ι → SU) (A : ι → Reader ℝ)
    (b : Box t (k+1) d S) (m : nextLink x i ∈ layer t S) (u : R.uses S f)
    (ax : (x 2).val+1 = t) {a : ℝ} (h : expands β (earlier R) r A a) :
    withinRange d x ∧ ∃ T, Box t k (d+1) T ∧ ∃ w : ι → Obs G N,
      (∀ j, (combineReader β (A j)).uses T (w j)) ∧
      ∀ U, |f U - ∑ j, sendUp L β (Temporal.leg i (r j)) x (w j) U| ≤ a := by
  have v : withinRange d x := by
    intro j hj
    simpa only [nextLink,Pi.add_apply,Pi.single_eq_of_ne hj,add_zero] using
      b.near _ (mem_filter.mp m).1 j hj
  obtain ⟨T,c,e⟩ := fill b
  have p := e.remove (x:=nextLink x i)
    (mem_filter.mpr ⟨c (mem_filter.mp m).1,(mem_filter.mp m).2⟩)
  obtain ⟨w,z,y⟩ := eliminate L x hi hx fit β r A (u.increase c)
    (fun j e k => p.full j (by omega) (by omega)) h
  let W := fun j => (⟨_,(freeze_reader (d+1) (z j)).cont⟩ : Obs G N)
  refine ⟨v,_,restrict_level p (d+1),W,fun j => freeze_reader (d+1) (z j),fun U => ?_⟩
  have o := y (freeze (d+1) U)
  rw [truncate_reader _ u (fun e a => enlarge_range (b.near _ a) (Nat.le_succ _))] at o
  have g (j) := send_frozen L β (Temporal.leg i (r j)) x v (w j) (W j) (fun _ => rfl) U
  simp_rw [g] at o
  exact o

theorem temporal (x : Site N) (hx : L.a < (x 2).val) (fit : (x 2).val+1 < L.b)
    (u : R.uses S f) (last : ∀ y ∈ S, (y.1 2).val ≤ (x 2).val) :
    ∃ g : Obs G N, (R.openAt.post meanLink).uses (S.erase (x,2)) g ∧
      ∀ q, err L β q f = err L β q g := by
  obtain ⟨v,k,e⟩ := expose u (x,2)
  let g : Obs G N := ⟨fun U => meanLink (v U),meanLink.continuous.comp k.cont⟩
  have := L.right
  have a : (both L).given ct β f = (both L).given ct β g := by
    refine average_keep _ β x u last (by omega) ?_ v k.cont e
    intro y hy
    rw [at_both] at hy
    omega
  exact ⟨g,k.post meanLink,fun q => by simp only [err,Tangent.residue_apply,a]⟩

#print axioms spatial
#print axioms temporal
end ObliqueWilson.Time.LocalTrial
