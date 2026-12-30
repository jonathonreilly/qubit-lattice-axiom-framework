import WilsonSurvival

/-!
A necessary estimate for decay of the positive path quantity.
Only the mean square overlap at each time of the unmodified walk
appears in the lower bound.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
namespace Orbit
variable (b : ℕ)

theorem compress_next (j : ℕ) (v : Obs G N) :
    compress d ct β b j (compress d ct β b 1 v) = compress d ct β b (j+1) v := by
  let y := compress d ct β b 1 v
  change compress d ct β b j y = _
  rw [compress,Module.End.mul_apply,fixed d ct β (compress_kept d ct β b 1 v)]
  simp only [compress,pow_succ,pow_zero,one_mul,Module.End.mul_apply]

variable [IsProbabilityMeasure (law G N β)] (symm : SymmTrace G) (K : ℕ → Bool)

def exposure (j : ℕ) :=
  let f := source d ct β b
  let a := weakest d ct β symm K b (2*(j+2)+1)
  test (law G N β) (f*f) (compress d ct β b j (a*a))

theorem uncovered (j n : ℕ) :
    unmarked d ct β symm K b (j+1) n ≤ unmarked d ct β symm K b j (n+1) +
      (1/256:ℝ) * exposure d ct β b symm K j := by
  let f := source d ct β b
  let v := survive d ct β symm K b (j+1) n
  let u := gate d ct β symm K b j
  let a := weakest d ct β symm K b (2*(j+2)+1)
  let B := compress d ct β b 1
  let C := compress d ct β b j
  let μ := law G N β
  have up : B v ≤ 1 := by
    have l := compress_mono d ct β b 1 (survives d ct β symm K b (j+1) n).2
    rwa [compress_one] at l
  have p : B v ≤ u * B v + (1/256:ℝ) • (a*a) := by
    intro U
    change B v U ≤ (1-1/256*(a U*a U))*B v U + 1/256*(a U*a U)
    linarith only [mul_le_mul_of_nonneg_right (show B v U ≤ 1 from up U) (sq_nonneg (a U))]
  have q := compress_mono d ct β b j p
  rw [map_add,map_smul] at q
  have s : test μ (f*f) (C (B v)) ≤ test μ (f*f) (C (u * B v) + (1/256:ℝ) • C (a*a)) := by
    apply integral_mono (mul_int μ _ _) (mul_int μ _ _)
    exact fun U => mul_le_mul_of_nonneg_right (q U) (mul_self_nonneg (f U))
  rw [map_add,map_smul,smul_eq_mul,compress_next d ct β b j v] at s
  exact s

theorem exposure_lower (j n : ℕ) :
    corr d ct β b 0 ≤ unmarked d ct β symm K b j n +
      (1/256:ℝ) * ∑ i ∈ range n, exposure d ct β b symm K (j+i) := by
  induction n generalizing j with
  | zero =>
    simp only [sum_range_zero,mul_zero,add_zero,unmarked,survive,compress_one,corr,moment,
      pow_zero,Module.End.one_apply]
    let f := source d ct β b
    change (∫ U, f U * f U ∂law G N β) ≤ ∫ U, 1 * (f U * f U) ∂law G N β
    simp
  | succ n ih =>
    have e : (∑ i ∈ range n, exposure d ct β b symm K (j+(i+1))) =
        ∑ i ∈ range n, exposure d ct β b symm K (j+1+i) := by
      apply sum_congr rfl
      intro i _
      rw [show j+(i+1) = j+1+i by omega]
    rw [sum_range_succ',e]
    simp only [Nat.add_zero]
    linarith only [ih (j+1),uncovered d ct β b symm K j n]

#print axioms compress_next
#print axioms uncovered
#print axioms exposure_lower
end Orbit
end ObliqueWilson.Wave
