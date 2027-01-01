import Thermal.TurnCost
import Thermal.TurnMean
import Thermal.MarkedPair
import Thermal.EntropySpectral

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section

variable {R : Box}

def linePrice (β : ℝ) (S : Finset (Edge R)) (g : SU2) :=
  Real.exp (6 * β * S.card * (1 - halfTrace g))

def midpointBound (S : Finset (Edge R)) (g : SU2) (c : ℝ) (k : PairFn (Slice R)) :=
  ∀ x y, k (x,y)^2 ≤ c * k (x,turnLine S g * y) * k (x,turnLine S g⁻¹ * y)

theorem turn_kernel {β : ℝ} (hb : 0 ≤ β) (hv : R.Valid) {S : Finset (Edge R)} {d : Fin 3}
    (hs : straight S d) (g : SU2) :
    midpointBound S g (linePrice β S g) (transferKernel β R) := by
  intro x y
  rw [transfer_reverse β x y,transfer_reverse β x,transfer_reverse β x]
  let a := gaugeAction R
  let w := halfWeight β R
  let k := temporal β R
  have he (z) : transferKernel β R (z,x) =
      ∫ u, w z * w x * k (z,a (x,u)) ∂gaugeHaar R := by
    rw [integral_const_mul]; rfl
  rw [he,he,he]
  refine mean_mid (by fun_prop) (by fun_prop) (by fun_prop)
    (fun u => mul_pos (mul_pos (Real.exp_pos _) (Real.exp_pos _)) (Real.exp_pos _)) fun u => ?_
  simp only [w,k,temporal,halfWeight,linePrice,ContinuousMap.coe_mk,sq,
    ← Real.exp_add,Real.exp_le_exp]
  linarith only [mul_le_mul_of_nonneg_left (turn_spatial hv hs g y) hb,
    mul_le_mul_of_nonneg_left (turn_time S g y (a (x,u))) hb]

theorem turn_cylinder {β : ℝ} (hb : 0 ≤ β) (hv : R.Valid) {S : Finset (Edge R)} {d : Fin 3}
    (hs : straight S d) (g : SU2) (t : ℕ) :
    midpointBound S g (linePrice β S g) (cylinder β R t) := by
  cases t with
  | zero => exact turn_kernel hb hv hs g
  | succ t =>
    intro x y
    rw [cylinder_succ,cylinder_succ,cylinder_succ]
    refine mean_mid (by fun_prop) (by fun_prop) (by fun_prop)
      (fun u => mul_pos (cylinder_strict _ _ _ _) (transferKernel_pos _ _ _)) fun u => ?_
    rw [mul_pow]
    linarith only [mul_le_mul_of_nonneg_left (turn_kernel hb hv hs g u y)
      (sq_nonneg (cylinder β R t (x,u)))]

#print axioms turn_kernel
#print axioms turn_cylinder
end
end GapChain.Thermal
