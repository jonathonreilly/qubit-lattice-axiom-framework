import WilsonPlaneTerritory

/-! A common trial for all junctions in the cube. Each cut
retains old tests and preserves the true adjacent-layer data. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Patch
open Fold Wave Split Strip Junction

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
variable {ct : Continuous G.normalizedRealTrace} {β : ℝ}
  [IsProbabilityMeasure (law G N β)] (Q : Plan ct N β)

def intact (s : ℕ) (f : Obs G N) :=
  ∀ j, (seam N s j).D.reads f ∨ (seam N s j).A.reads f

def captures (s j : ℕ) :=
  ∀ f g : Obs G N, (seam N s j).D.reads f → (seam N s (j-1)).A.reads f →
    (seam N s j).A.reads g → (seam N s (j+1)).D.reads g →
    Q.val (f*g) = trial (seam N s j) ct β (f*g)

structure Swept (s n : ℕ) : Prop where
  tail : correct Q (seam N s n).A
  stable : ∀ f, intact s f → Q.val f = expect β f
  hit : ∀ j, 1 ≤ j → j ≤ n → captures Q s j

theorem sweep (ct : Continuous G.normalizedRealTrace) (β : ℝ)
    [IsProbabilityMeasure (law G N β)] (s n : ℕ) :
    ∃ P : Plan ct N β, Swept P s n := by
  induction n with
  | zero =>
    refine ⟨original ct β,fun _ _ => rfl,fun _ _ => rfl,fun j hj b => ?_⟩
    omega
  | succ n ih =>
    obtain ⟨P,t⟩ := ih
    let m := seam N s (n+1)
    have c : correct P m.A := smaller P t.tail (future s (by omega))
    let R := redraw P m c
    refine ⟨R,right_correct P m c,?_,?_⟩
    · intro f hf
      rcases hf (n+1) with h|h
      · exact (kept P m c h).trans (t.stable f hf)
      exact right_correct P m c f h
    intro j lo hi f g a b d e
    rcases hi.eq_or_lt with rfl|w
    · apply pair P _ c a d
      exact t.tail _ (product b (m.E.reads_mono _ (fun x hx =>
        future s (by omega : n ≤ n+1) x (m.ea x hx)) (project_kept _ _ _ _ _)))
    have v : m.D.reads (f*g) :=
      product (Region.reads_mono _ _ (past s hi) a)
        (Region.reads_mono _ _ (past s (by omega : j+1 ≤ n+1)) e)
    exact (kept P m c v).trans (t.hit j lo (by omega) f g a b d e)

#print axioms sweep
end ObliqueWilson.Time.Information.Patch
