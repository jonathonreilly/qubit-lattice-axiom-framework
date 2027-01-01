import RecoveryOrder

/-! Two-sided comparison under the finite moment functional. The
argument needs neither a transfer matrix nor its diagonalization. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial
namespace Recovery
open Moments

def estimate (j k : ℕ) (f : ℕ → ℝ) :=
  ∑ i ∈ range (2*width j+1), (short j k).coeff i * f i

def second (f : ℕ → ℝ) := f 2 - 2*f 1 + f 0

theorem absolute {d : ℕ} {φ : ℝ[X] →ₗ[ℝ] ℝ} (pos : Positive φ d)
    (a b : ℝ[X]) (da : a.natDegree ≤ 2*d) (db : b.natDegree ≤ 2*d)
    (h : ∀ x, |a.eval x| ≤ b.eval x) : |φ a| ≤ φ b := by
  have v := Moments.positive φ pos ((natDegree_sub_le b a).trans (max_le db da)) (fun x => by
    rw [eval_sub]; exact sub_nonneg.mpr (abs_le.mp (h x)).2)
  have u := Moments.positive φ pos ((natDegree_add_le b a).trans (max_le db da)) (fun x => by
    rw [eval_add]; linarith only [(abs_le.mp (h x)).1])
  rw [map_add] at u
  rw [map_sub] at v
  rw [abs_le]
  constructor <;> linarith only [u,v]

theorem compare {j k : ℕ} {J : ℝ} (hJ : 1 ≤ J) (hk : 1 ≤ k) (fit : k ≤ 2^j)
    (g : ℕ → ℝ) (pos : Positive (functional g) (2*steps j k)) :
    |g (2*steps j k) - estimate j k (fun i => g (2*i))| ≤
      cost j k J * second (fun i => g (2*i)) + (1/J)*g (2*(2*steps j k)) := by
  let a := (X:ℝ[X])^(2*steps j k) - (short j k).comp (X^2)
  let b := C (cost j k J) * (X^4 - C 2 * X^2 + X^0) + C (1/J) * X^(2*(2*steps j k))
  have h := degree j k fit
  have r := room j k hk
  have w : 1 ≤ width j := by unfold width; exact one_le_pow₀ (one_le_pow₀ (by decide))
  have da : a.natDegree ≤ 2*(2*steps j k) := by
    apply (natDegree_sub_le _ _).trans
    rw [natDegree_comp,natDegree_pow,natDegree_pow,natDegree_X]
    omega
  have db : b.natDegree ≤ 2*(2*steps j k) := by
    apply (natDegree_add_le _ _).trans
    refine max_le ((natDegree_C_mul_le _ _).trans ?_) ((natDegree_C_mul_le _ _).trans (by simp))
    apply (natDegree_add_le _ _).trans
    refine max_le ((natDegree_sub_le _ _).trans (max_le ?_ ((natDegree_C_mul_le _ _).trans ?_))) ?_
    all_goals simp only [natDegree_pow,natDegree_X]; omega
  have t := absolute pos a b da db (fun x => by
    simp only [a,b,eval_sub,eval_add,eval_mul,eval_pow,eval_C,eval_X,eval_comp]
    rw [pow_mul x 2 (steps j k),pow_mul x 2 (2*steps j k),
      show x^4-2*x^2+x^0=(x^2-1)^2 by ring]
    exact price _ _ (sq_nonneg _) hJ)
  have p : functional g ((short j k).comp (X^2)) =
      estimate j k (fun i => g (2*i)) := by
    rw [representation _ 2 h,map_sum,estimate]
    exact sum_congr rfl fun i _ => on_monomial _ _ _
  rw [show a = _ from (rfl : a = X^(2*steps j k) - (short j k).comp (X^2)),
    map_sub,on_power,p] at t
  unfold b at t
  rw [map_add,← smul_eq_C_mul,map_smul,smul_eq_mul,map_add,map_sub,
    on_power,on_monomial,on_power,on_monomial] at t
  exact t

#print axioms absolute
#print axioms compare
end Recovery
end ObliqueWilson.Time.Shear.Probe.LocalTime
