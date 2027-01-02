import Thermal.RotateDensity

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
open Function
variable {I : Type} [DecidableEq I] {n p : ℕ}

/-- A weighted sum of single central flips recovers twice the value at identity. -/
def RotateBalance (n : ℕ) (F : (I → SU2) → ℝ) :=
  RotateLinear F ∧ ∃ (s : Finset I) (w : I → ℝ), (∑ i ∈ s, |w i|) ≤ n ∧
    ∑ i ∈ s, w i * (F 1 - F (update 1 i centerMinus)) = 2 * F 1

theorem rotate_balance {F : (I → SU2) → ℝ} {v r : ℝ}
    (hf : RotateBalance n F) (hv : 0 < v)
    (h : ∀ x, RotateNear p 1 x → (F x - v)^2 ≤ r*v) :
    v ≤ 9*(rotatePrice n p ^ 1)^2 * r := by
  obtain ⟨hl,s,w,hw,he⟩ := hf
  let M := Real.sqrt (r*v)
  have hm : 0 ≤ M := Real.sqrt_nonneg _
  have hm' : M^2 = r*v := Real.sq_sqrt ((sq_nonneg _).trans (h 1 (.stay .start)))
  have hh (x) (hx : RotateNear p 1 x) : |F x - v| ≤ M :=
    Real.le_sqrt_of_sq_le (by rw [sq_abs]; exact h x hx)
  have h₁ := hh 1 (.stay .start)
  have hs (i : I) : |F 1 - F (update 1 i centerMinus)| ≤ 3*4^p*(2*M) := by
    have hi : update (1 : I → SU2) i 1 = 1 := update_eq_self i _
    rw [abs_sub_comm]
    have ha := rotate_global (hl 1 i) (show 0 ≤ 2*M by positivity) (p := p)
      (fun u hu => by
        rw [hi]
        exact (abs_sub_le _ v _).trans (by
          rw [abs_sub_comm v]
          linarith only [h₁,hh _ (.step i u .start hu)])) centerMinus
    rwa [hi] at ha
  have ht : 2 * F 1 ≤ n * (3*4^p*(2*M)) := by
    rw [← he]
    refine le_trans (b := ∑ i ∈ s, |w i| * (3*4^p*(2*M))) (Finset.sum_le_sum ?_) ?_
    · intro i _
      refine le_trans (le_abs_self _) ?_
      rw [abs_mul]
      exact mul_le_mul_of_nonneg_left (hs i) (abs_nonneg (w i))
    rw [← Finset.sum_mul]
    exact mul_le_mul_of_nonneg_right hw (by positivity)
  have hu : v ≤ 3 * rotatePrice n p * M := by
    unfold rotatePrice
    linarith only [(abs_le.mp h₁).1,ht,hm,show 0 ≤ n*(4:ℝ)^p*M by positivity]
  have hs' := pow_le_pow_left₀ hv.le hu 2
  rw [mul_pow,hm',mul_pow] at hs'
  rw [pow_one]
  apply le_of_mul_le_mul_right _ hv
  linarith only [hs']

#print axioms rotate_balance
end
end GapChain.Thermal
