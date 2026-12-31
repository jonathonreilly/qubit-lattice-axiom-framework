import WilsonPlaneLocalLags
import WilsonPlaneCriterion

/-! Fix a single radius for the full grid before increasing
the volume. The spacing, grid length and scale are fixed. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.LocalTrial
open Fold Wave ObliqueWilson.Time.Dyadic Curvature Response
open StressCharge Wave.Band.Transverse
attribute [local instance] Response.countable Response.prob

variable (c : Cutoff) (q m : ℕ)

def patchTrials (i : ℕ) :=
  trialAt c.beta (periodN c) q (atTime c (i-1)) (atTime c (i+1))

def lossOnGrid :=
  measured (diff (sample c G)) (2^m) - measured (probeAt c (patchTrials c q)) (2^m)

theorem patch_walls (i : ℕ) : wall (patchTrials c q i) := (admissible _ _ _ _).2.2

theorem loss_order (h : room c (m+1)) :
    0 ≤ missed c ct m ∧ missed c ct m ≤ lossOnGrid c q m := by
  refine ⟨missed_nn c ct (su_symm 2 (by decide)) (su_cyclic 2 (by decide)) h,?_⟩
  apply sub_le_sub_left
  apply sum_le_sum
  intro i hi
  exact mul_le_mul_of_nonneg_left (Curvature.optimal ct c.beta (patch_walls c q i))
    (U_nn (le_trans (by decide : 4 ≤ 5) (mem_Ico.mp hi).1))

theorem local_grid (grow : 1 < c.L) (bp : 0 < c.beta) (w : ℝ)
    {ε : ℝ} (ep : 0 < ε) : ∀ᶠ q : ℕ in atTop, ∀ᶠ j : ℕ in atTop,
      w^2 * lossOnGrid (enlarge c j) q m < ε := by
  have p := mass_nn m
  let δ := ε/(mass m+1)
  have dp : 0 < δ := by unfold δ; positivity
  filter_upwards [local_lags c.beta bp w (4*shell c m) dp] with q u
  filter_upwards [long_box c grow q] with j h
  let y := u (N:=periodN (enlarge c j)) ⟨_,period_eq _,h⟩
  have e : δ*(mass m+1) = ε := div_mul_cancel₀ _ (by positivity)
  refine lt_of_le_of_lt (b:=mass m * δ) ?_ (by linarith only [dp,e])
  unfold lossOnGrid measured mass
  rw [← sum_sub_distrib,mul_sum,sum_mul]
  apply sum_le_sum
  intro i hi
  obtain ⟨lo,up⟩ := mem_Ico.mp hi
  let d := enlarge c j
  obtain ⟨la,ua⟩ := margin d (by omega : 2 ≤ i-1) (by omega : i-1 ≤ 2^m+1)
  obtain ⟨lb,ub⟩ := margin d (by omega : 2 ≤ i+1) (by omega : i+1 ≤ 2^m+1)
  have mid : atTime d (i-1) + atTime d (i+1) = 2*atTime d i := by
    unfold atTime
    rw [← Nat.add_mul,show i-1+(i+1)=2*i by omega,Nat.mul_assoc]
  have z := y (atTime d (i-1)) (atTime d (i+1)) (by omega)
    (show atTime d (i-1) ≤ 4*shell d m by omega) (by omega)
    (show atTime d (i+1) ≤ 4*shell d m by omega)
  rw [mid] at z
  rw [← mul_sub,mul_left_comm]
  exact mul_le_mul_of_nonneg_left z.le (U_nn (by omega))

#print axioms loss_order
#print axioms local_grid
end ObliqueWilson.Time.LocalTrial
