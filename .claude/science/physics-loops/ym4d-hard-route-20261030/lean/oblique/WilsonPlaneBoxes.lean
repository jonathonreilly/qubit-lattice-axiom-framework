import WilsonPlaneGrid
import WilsonPlaneTransverse

/-! Fix all physical and lattice scales except for the volume.
The bound uses the actual periods of the cutoff family. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Curvature
open Fold Wave ObliqueWilson.Time.Dyadic
open Response
attribute [local instance] Response.countable Response.prob

def enlarge (c : Cutoff) (j : ℕ) : Cutoff := { c with m := j }

variable (c : Cutoff) (grow : 1 < c.L) (bp : 0 < c.beta) (w : ℝ) (m : ℕ)

include grow

theorem spacious (k : ℕ) : ∀ᶠ j : ℕ in atTop, room (enlarge c j) k :=
  (tendsto_pow_atTop_atTop_of_one_lt grow).eventually (eventually_ge_atTop (5*index k+5))

theorem long_box (q : ℕ) : ∀ᶠ j : ℕ in atTop, 4*q+2 ≤ half (enlarge c j) := by
  filter_upwards [(tendsto_pow_atTop_atTop_of_one_lt grow).eventually
    (eventually_ge_atTop (4*q+2))] with j h
  exact h.trans (pow_le_pow_right₀ grow.le (Nat.le_add_right j c.K))

include bp in
theorem volume_loss : Tendsto (fun j => w^2 * missed (enlarge c j) ct m) atTop (nhds 0) := by
  apply tendsto_order.2
  constructor
  · intro a ha
    filter_upwards [spacious c grow (m+1)] with j h
    exact ha.trans_le (mul_nonneg (sq_nonneg _)
      (missed_nn _ ct (su_symm 2 (by decide)) (su_cyclic 2 (by decide)) h))
  intro ε ep
  have mp := mass_nn m
  let δ := ε/(mass m+1)
  have dp : 0 < δ := by unfold δ; positivity
  obtain ⟨q,u⟩ := (Cylinder.lags c.beta bp w (4*shell c m) dp).exists
  filter_upwards [long_box c grow q] with j h
  let d := enlarge c j
  have y := u (N:=periodN d) ⟨half d,period_eq d,h⟩
  have e : δ*(mass m+1) = ε := div_mul_cancel₀ _ (by positivity)
  refine lt_of_le_of_lt (b:=mass m * δ) ?_ (by linarith only [dp,e])
  unfold missed measured mass
  rw [← sum_sub_distrib,mul_sum,sum_mul]
  apply sum_le_sum
  intro i hi
  obtain ⟨lo,up⟩ := mem_Ico.mp hi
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

#print axioms spacious
#print axioms long_box
#print axioms volume_loss
end ObliqueWilson.Time.Curvature
