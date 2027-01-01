import Thermal.ChainRow
import Thermal.CrossRatio

/-! The best reference row loses at most a linear factor in the
number of edges relative to the thermal sum. -/

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}
open Wilson.Assembly
variable {β : ℝ} {t : ℕ}

theorem overlap_top (hb : 0 < β) (hv : R.Valid) (hn : 3 ≤ 2*(t+1)) :
    (‖transfer β R‖^(2*(t+1)))^2 ≤
      mass2 (sliceHaar R) (overlap (sliceHaar R) (cylinder β R t)) := by
  rw [overlap_operator hb.le,← torusData_weight β hb R hv (by omega),
    BoxSpectrum.weight,torusData_spectrum β hb R hv,
    (transfer_boxSpectrum β hb R hv).choose_spec.1,Nat.mul_comm 2 (2*(t+1)),← pow_mul]
  exact le_mul_of_one_le_right (by positivity) (le_add_of_nonneg_right
    (BoxSpectrum.thermal_nonneg _ _))

theorem deficit_bound {M a S W : ℝ} (hs : 0 ≤ S)
    (hw : a^2 ≤ W) (he : M = a*(1+S)) : 2*(M^2-W) ≤ 4*S*M*M := by
  subst M
  linarith only [hw,mul_nonneg (sq_nonneg a) (sq_nonneg S),
    mul_nonneg (sq_nonneg a) (pow_nonneg hs 3)]

def edgeLoss (β : ℝ) (R : Box) : ℝ := 32*β*Fintype.card (Edge R) + 12

theorem chain_thermal (hb : 0 < β) (hv : R.Valid) (hn : 3 ≤ 2*(t+1)) :
    ∃ x, ∀ s, chainCost s (cylinder β R t) (lastWeight (rowAt (cylinder β R t) x)) ≤
      edgeLoss β R * ((torusData β hb).spectrum R).thermal (2*(t+1)) * Z β (2*(t+1)) R := by
  have hi := deficit_bound (BoxSpectrum.thermal_nonneg _ _)
    (overlap_top hb hv hn) (mass_thermal hb hv hn)
  rw [← cost_eq_Z hb]
  apply chain_row (cylinder_strict β R t) (by positivity) (cross_ratio hb hv t)
  refine (mul_le_mul_of_nonneg_left hi (by positivity :
    0 ≤ 4*(2*β*Fintype.card (Edge R))+3)).trans_eq ?_
  unfold edgeLoss
  ring

#print axioms overlap_top
#print axioms deficit_bound
#print axioms chain_thermal
end
end GapChain.Thermal
