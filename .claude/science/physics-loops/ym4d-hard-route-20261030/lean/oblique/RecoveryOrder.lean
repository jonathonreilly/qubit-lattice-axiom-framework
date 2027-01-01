import RecoveryMode
import WilsonShearSpectral

/-! One grid of width 2R⁴ and tick 1/(2R⁵) reaches a fixed
additional physical time k using degree 2kR³. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial
namespace Recovery
open Moments

def steps (j k : ℕ) := 2*before j*k
def short (j k : ℕ) := bend (2*j) ^ (2*k*2^j : ℕ)
def cost (j k : ℕ) (J : ℝ) := J * (2*k*R j^9)

theorem degree (j k : ℕ) (fit : k ≤ 2^j) :
    (short j k).natDegree ≤ 2*width j := by
  rw [short,natDegree_pow]
  apply (Nat.mul_le_mul (Nat.mul_le_mul_right _ (Nat.mul_le_mul_left 2 fit)) (deg (2*j))).trans
  rw [mul_comm 2 j,pow_mul,width]
  exact le_of_eq (by ring)

theorem room (j k : ℕ) (hk : 1 ≤ k) : 2*width j ≤ steps j k := by
  refine le_trans ?_ (Nat.le_mul_of_pos_right _ hk)
  exact Nat.mul_le_mul_left _ (pow_le_pow_right₀ (one_le_pow₀ (by decide : 1 ≤ (2:ℕ)))
    (by decide : 4 ≤ 5))

theorem time_step (j k : ℕ) : (steps j k:ℝ)*tick j = k := by
  have r := R_pos j
  simp only [steps,before,tick,Nat.cast_mul,Nat.cast_pow,Nat.cast_ofNat,← show R j = 2^j from rfl]
  field_simp

theorem count_steps (j k : ℕ) : (4:ℕ)^(2*j)*(2*k*2^j) = steps j k := by
    rw [show (4:ℕ) = 2^2 by decide,← pow_mul (2:ℕ) 2 (2*j),show 2*(2*j) = j*4 by ring,pow_mul 2 j 4]
    unfold steps before
    ring

theorem count_cost (j k : ℕ) : ((2*k*2^j:ℕ):ℝ)*(4^(2*j):ℝ)^2 = 2*k*R j^9 := by
    rw [show (4:ℝ) = 2^2 by norm_num,← pow_mul (2:ℝ) 2 (2*j),show 2*(2*j) = j*4 by ring,pow_mul (2:ℝ) j 4]
    unfold R
    push_cast
    ring

theorem price (j k : ℕ) {x J : ℝ} (hx : 0 ≤ x) (hJ : 1 ≤ J) :
    |x^(steps j k) - (short j k).eval x| ≤
      cost j k J*(x-1)^2 + (1/J)*x^(2*steps j k) := by
  rw [short,eval_pow,cost,← count_cost,← count_steps]
  exact mode_error hx hJ _ _

#print axioms degree
#print axioms time_step
#print axioms price
end Recovery
end ObliqueWilson.Time.Shear.Probe.LocalTime
