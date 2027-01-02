import Thermal.RotatePoincare
import Thermal.TurnFit

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
open Filter ShortSteps Wilson.Assembly SeparatedTuples LimitTheorem
open scoped Topology

def rotateConst (A : ℝ) (d : ℕ) : ℝ := 1 + 18*(2*(1+24*A*d))^2

theorem rotate_power {A k β : ℝ} (ha : 0 ≤ A) (hk : 1 ≤ k) (hb : 0 ≤ β)
    (hu : β ≤ A*k) (d : ℕ) :
    ∃ p : ℕ, 24*β*d ≤ 2^p ∧
      ∀ n : ℕ, rotatePrice n p ≤ (1+n)*rotateConst A d*k^2 := by
  have hs : (1:ℝ) ≤ 1+24*β*d := le_add_of_nonneg_right (by positivity)
  obtain ⟨j,hj,hj'⟩ := exists_nat_pow_near hs (by norm_num : (1:ℝ) < 2)
  refine ⟨j+1,by linarith only [hj'],fun n => ?_⟩
  have ht : (2:ℝ)^(j+1) ≤ 2*(1+24*A*d)*k := by
    rw [pow_succ]
    linarith only [hk,hj,mul_le_mul_of_nonneg_right hu (Nat.cast_nonneg d)]
  have hw : (4:ℝ)^(j+1) ≤ (2*(1+24*A*d))^2*k^2 := by
    rw [show (4:ℝ) = 2^2 by norm_num,← pow_mul,Nat.mul_comm,pow_mul,← mul_pow]
    exact pow_le_pow_left₀ (by positivity) ht _
  have hx : 1 ≤ k^2 := one_le_pow₀ hk
  unfold rotateConst rotatePrice
  have hm : 0 ≤ (n:ℝ)*k^2 := by positivity
  have hh : 0 ≤ (2*(1+24*A*d))^2*k^2 := by positivity
  linarith only [hx,hm,hh,mul_le_mul_of_nonneg_left hw (Nat.cast_nonneg n)]

theorem rotate_decay {L : ℕ} {K : ℕ → ℕ+} (hl : 1 < L)
    (hk : StrictMono fun j => (K j : ℕ)) (t : ℕ) (c : ℝ) :
    ∀ᶠ j in atTop, mesh L K j * (K j:ℝ)^t * c ≤ 1 := by
  have h : Tendsto (fun k : ℕ => (k:ℝ)^t / (L:ℝ)^k * c) atTop (𝓝 0) := by
    simpa only [zero_mul] using
      (tendsto_pow_const_div_const_pow_of_one_lt t (by exact_mod_cast hl : (1:ℝ) < L)).mul_const c
  filter_upwards [hk.tendsto_atTop (h.eventually_lt_const zero_lt_one)] with j hj
  change (K j:ℝ)^t / (L:ℝ)^(K j:ℕ) * c < 1 at hj
  simpa only [mesh,PeriodicLattice.meshSize,zpow_neg,zpow_natCast,div_eq_inv_mul] using hj.le

theorem rotate_exp {x : ℝ} (hx : 0 ≤ x) (ht : 4*x ≤ 1) :
    Real.exp (2*x)-1 ≤ 4*x := by
  have he := Real.add_one_le_exp (-(2*x))
  rw [Real.exp_neg,← one_div,le_div_iff₀ (Real.exp_pos _)] at he
  have h : 0 ≤ Real.exp (2*x)-1 := sub_nonneg.mpr (Real.one_le_exp_iff.mpr (by positivity))
  linarith only [he,mul_le_mul_of_nonneg_right ht h]

#print axioms rotate_power
#print axioms rotate_decay
#print axioms rotate_exp
end
end GapChain.Thermal
