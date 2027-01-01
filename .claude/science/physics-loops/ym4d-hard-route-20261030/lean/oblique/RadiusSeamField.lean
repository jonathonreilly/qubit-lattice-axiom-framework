import RadiusCrossings

/-! For each crossing face take the spatial link
on the first side, whichever end of the temporal link it
is. All other faces contribute zero to the coupling. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace LinkMirror
open Overlap.Two

variable {B : ℕ}
def first (B : ℕ) (x : Site N) :=
  if (x 2).val < B then x else flipSite x

theorem in_first (per : N = 2*B) (x : Site N) : (first B x 2).val < B := by
  unfold first
  split
  · assumption
  rw [time_val]
  have := (x 2).val_lt
  omega

open scoped Classical in
def X (B : ℕ) (q : Face N × Fin 4) (U : Field G N) :=
  if crosses B q.1 then coord (U (first B q.1.val.1) (lateral q.1)) q.2 else 0

omit [NeZero N] in
theorem X_cont (B : ℕ) (q : Face N × Fin 4) : Continuous (X B q) := by
  have c (j : Fin 4) : Continuous (fun t : G.Carrier => coord t j) := by
    let A : G.Carrier := axes j true
    have a : (fun t : G.Carrier => coord t j) =
        (fun t : G.Carrier => G.normalizedRealTrace (A * t)) :=
      funext fun t => (evaluate t j true).symm
    rw [a]
    exact ct.comp (continuous_const.mul continuous_id)
  unfold X
  split
  · exact (c _).comp (by fun_prop)
  exact continuous_const

theorem X_reads (per : N = 2*B) (q : Face N × Fin 4) : reads B (X B q) := by
  intro U V e
  have a : active B (first B q.1.val.1) (lateral q.1) :=
    ⟨in_first per _,fun k => (spatial q.1 k).elim⟩
  simp only [X,e _ _ a]

omit [NeZero N] in
theorem dot_first (B : ℕ) (x : Site N) (i : Fin 4) (h : i ≠ 2) (U : Field G N) :
    TraceApprox.inner (U x i) (U (flipSite x) i) =
      ∑ j, coord (U (first B x) i) j * coord (J U (first B x) i) j := by
  simp only [at_link,h,↓reduceIte]
  unfold first
  split
  · exact TraceApprox.dot _ _
  rw [flip_twice]
  exact (TraceApprox.symmetric _ _).trans (TraceApprox.dot _ _)

#print axioms in_first
#print axioms X_cont
#print axioms X_reads
#print axioms dot_first
end LinkMirror
end ObliqueWilson.Time.Staple.Radius
