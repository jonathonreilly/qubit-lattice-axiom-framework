import ChargeTime
import ChargeGrid
import Mathlib.Analysis.SpecificLimits.Basic

/-!
Finite-data exclusion of a charge carried by soft states.
The packet may vary at every test length. No eigenstate or
sign assumption on amplitudes is needed.
-/
noncomputable section
open Real Filter Topology
namespace LocalCharge

structure Packet where
  size : ℕ
  a : Fin size → ℂ
  w : Fin size → ℝ
  k : Fin size → ℝ
  band : ∀ i, π ≤ w i ∨ w i ≤ b - |k i|

namespace Packet

variable (p : Packet)

def mass : ℝ := ∑ i, ‖p.a i‖

def value (j : ℕ) (t : ℝ) : ℂ :=
  ∑ i, p.a i * Z (p.k i)^j * wave (p.w i) t

def grid (n r j : ℕ) : ℂ :=
  ∑ i, p.a i * Z (p.k i)^j * (W (p.w i) : ℂ)^n * (1-Z (p.k i))^r

theorem diff (n : ℕ) : Differences (p.grid n) := by
  intro r j
  unfold grid
  rw [← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  rw [pow_succ,pow_succ]
  ring

theorem top (n j : ℕ) : ‖p.grid n n j‖ ≤ (1/8:ℝ)^n * p.mass := by
  unfold grid mass
  rw [Finset.mul_sum]
  apply (norm_sum_le _ _).trans
  refine Finset.sum_le_sum fun i _ => ?_
  rw [mul_assoc,← mul_pow, mul_comm (W (p.w i) : ℂ),norm_mul,norm_pow,norm_mul,
    norm_pow,phase,one_pow,mul_one,mul_comm]
  exact mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (norm_nonneg _) (shrink (p.band i)) _)
    (norm_nonneg _)

theorem time {n j : ℕ} {v : ℂ} {ε : ℝ} (he : 0 ≤ ε)
    (h : ∀ t : ℝ, |t| ≤ n*2048 → ‖p.value j t - v‖ ≤ ε) :
    ‖p.grid n 0 j - v‖ ≤ cost^n * ε := by
  simpa only [grid,pow_zero,mul_one,unit,Complex.ofReal_one,one_pow] using
    repeated_window n p.w (fun i => p.a i * Z (p.k i)^j) v ε he h

/-- The right side uses no values for 0 < j < n. -/
theorem estimate {n : ℕ} {v : ℂ} {ε : ℝ} (he : 0 ≤ ε)
    (here : ∀ t : ℝ, |t| ≤ n*2048 → ‖p.value 0 t - v‖ ≤ ε)
    (there : ∀ j, n ≤ j → j ≤ n+n → ∀ t : ℝ, |t| ≤ n*2048 → ‖p.value j t‖ ≤ ε) :
    ‖v‖ ≤ (1/2:ℝ)^n * p.mass + 2 * (8*cost)^n * ε := by
  have cp := cost_pos
  have mp : 0 ≤ p.mass := Finset.sum_nonneg fun _ _ => norm_nonneg _
  have far0 (j : ℕ) (hj : n ≤ j) (hj' : j ≤ n+n) : ‖p.grid n 0 j‖ ≤ cost^n * ε := by
    simpa only [sub_zero] using p.time (n := n) (j := j) (v := 0) he
      (fun t ht => by simpa only [sub_zero] using there j hj hj' t ht)
  have bound := backward (p.diff n) far0 (fun j _ => p.top n j) (by positivity) (by positivity)
  have e := p.time he here
  rw [norm_sub_rev] at e
  have k : (1:ℝ)/2 = 4 * (1/8) := by norm_num
  rw [k,mul_pow,show (8:ℝ) = 4*2 by norm_num,mul_pow,mul_pow]
  have ec := mul_le_mul_of_nonneg_right
    (one_le_pow₀ (by norm_num : (1:ℝ) ≤ 4*2) (n := n))
    (show 0 ≤ cost^n * ε by positivity)
  rw [mul_pow] at ec
  linarith only [e, bound, ec, norm_le_norm_sub_add v (p.grid n 0 0)]

end Packet

/-- The transfer spectrum can have a small error. Each approximation
only needs a finite band of spatial measurements on a time interval. -/
def Samples (v : ℂ) (n : ℕ) (B R : ℝ) : Prop :=
  ∃ (p : Packet) (ε : ℝ), 0 ≤ ε ∧ p.mass ≤ B ∧ (8*cost)^n * ε ≤ R ∧
    (∀ t : ℝ, |t| ≤ n*2048 → ‖p.value 0 t - v‖ ≤ ε) ∧
    (∀ j, n ≤ j → j ≤ n+n → ∀ t : ℝ, |t| ≤ n*2048 → ‖p.value j t‖ ≤ ε)

theorem obstruction {v : ℂ} {n : ℕ} {B R : ℝ} (s : Samples v n B R) :
    ‖v‖ ≤ (1/2:ℝ)^n * B + 2*R := by
  obtain ⟨p,ε,h,a,r,l,u⟩ := s
  exact (p.estimate h l u).trans (by
    rw [mul_assoc 2]
    gcongr)

theorem vanish {v : ℂ} {B R : ℕ → ℝ}
    (small : Tendsto (fun n => (1/2:ℝ)^n * B n + 2*R n) atTop (𝓝 0))
    (s : ∃ᶠ n in atTop, Samples v n (B n) (R n)) : v = 0 := by
  by_contra h
  obtain ⟨n,hn,hlt⟩ := (s.and_eventually (small.eventually (gt_mem_nhds
    (show (0:ℝ) < ‖v‖ from norm_pos_iff.mpr h)))).exists
  exact (not_lt.mpr (obstruction hn)) hlt

#print axioms Packet.estimate
#print axioms vanish
end LocalCharge
