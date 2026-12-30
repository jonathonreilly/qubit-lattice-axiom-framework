import WilsonClosedFace
import WilsonClosedShift

/-!
The one-site estimate fails on the class of inputs used on a
single box layer, even when both gauge invariance and oddness
are imposed. The conclusion concerns coordinate oscillation.
It does not disprove the correlation estimate between two layers.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Local.Star.Closed
open Fold Overlap.Two

variable {N : ℕ} [NeZero N]

def shiftedBill (y i : Site N) := bill (-y+i)

theorem price {r : ℕ} (size : 2 ≤ r) (fits : 2*r ≤ N) :
    let y := center N r
    (∑ i ∈ patch N, raised (nbr y) y (shiftedBill y) (y+i)) ≤ 1/4 := by
  let y := center N r
  refine patch_cost y (shiftedBill y) ?_ ?_
  · simp [shiftedBill,bill,zone_zero (show 4 ≤ N by omega),singleSite]
  · intro i hi ne
    simp [shiftedBill,bill,(mem_filter.mp hi).2,singleSite,ne]

theorem layer_obstruction {r : ℕ} (size : 2 ≤ r) (fits : 2*r ≤ N)
    {β : ℝ} (large : cutoff selectedGauge ≤ β) :
    let y := center N r
    ∃ F : Wave.Obs selectedGauge N,
      Kept (box N) (Wave.Band.layer r) F ∧ Wave.Band.invariant F ∧
      Wave.Band.antisymmetric F ∧ Osc F (shiftedBill y) ∧
      ¬ Osc (avg y β F) (raised (nbr y) y (shiftedBill y)) ∧
      ¬ Osc (update y β F) (raised (nbr y) y (shiftedBill y)) := by
  have : SecondCountableTopology selectedGauge.Carrier :=
    TopologicalSpace.secondCountableTopology_induced SU (Fin 2 → Fin 2 → ℂ) (fun g => g.val)
  have t : Continuous selectedGauge.normalizedRealTrace := su_cont 2 le_rfl
  let y := center N r
  let F : Wave.Obs selectedGauge N := ⟨fun U => input (move y U), (cont t).comp (move_cont _)⟩
  obtain ⟨_,fix,odd,init,cond,pres,_⟩ := su_two (show 4 ≤ N by omega) large
  let b := raised (nbr y) y (shiftedBill y)
  have back (f : Field selectedGauge N → ℝ) (o : Osc f b) :
      Osc (fun U => f (move (-y) U)) (fun i => b (y+i)) := by
    simpa only [neg_neg] using osc_move (-y) o
  have e (U : Field selectedGauge N) : avg y β F (move (-y) U) = avg 0 β input U := by
    change avg y β (fun V => input (move y V)) _ = _
    rw [avg_move,undo]
  refine ⟨F,supported size fits,?_,?_,osc_move y init,?_,?_⟩
  · intro h U
    have eq : move y (gauge h U) = gauge (fun x => h (y+x)) (move y U) := by
      funext x a
      simp only [move,Fold.gauge,add_assoc]
    exact (congrArg input eq).trans (fix _ _)
  · intro U
    have eq : move y (turn U) = turn (move y U) := by
      funext x a
      simp only [move,turn,mirror_add,y,center_fixed]
    exact (congrArg input eq).trans (odd _)
  · intro o
    have v := back (avg y β F) o
    have eq : (fun U => avg y β F (move (-y) U)) = avg 0 β input := funext e
    rw [eq] at v
    have l := cond _ v
    have u : (∑ i ∈ patch N, b (y+i)) ≤ 1/4 := price size fits
    linarith only [l,u]
  · intro o
    let g := update y β F
    have v : Continuous g := update_cont y β t F.continuous
    have h (U : Field selectedGauge N) : avg 0 β (fun V => g (move (-y) V)) U =
        avg 0 β input U := by
      have x := avg_move (f := fun V => g (move (-y) V)) y β (move (-y) U)
      have k (V : Field selectedGauge N) : move (-y) (move y V) = V := by
        simpa using undo (-y) V
      simp only [k,undo] at x
      exact x.symm.trans ((preserved t y β F.continuous _).trans (e U))
    have l := pres _ (v.comp (move_cont _)) h _ (back g o)
    have u : (∑ i ∈ patch N, b (y+i)) ≤ 1/4 := price size fits
    linarith only [l,u]

#print axioms price
#print axioms layer_obstruction
end ObliqueWilson.Local.Star.Closed
