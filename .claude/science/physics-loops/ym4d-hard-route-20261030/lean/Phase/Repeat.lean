import ProductLimit

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

/-- Pairings at three fixed ages test the squared distance of the
two-unit transfer operator from the interior point q. -/
def Avoids (σ : TupleFunctional) (q c : ℝ) :=
  ∀ Z, c * energy σ Z 0 ≤ energy σ Z 2 - 2*q*energy σ Z 1 + q^2*energy σ Z 0

variable {σ : TupleFunctional} {q c : ℝ} {p : IsPosSemidef (reflectionForm σ)}
    {C : SystemsWithFiveBounds.LimitConstants}

theorem copies (hr : HasReconstruction σ p) (hs : σ.IsPermInvariant)
    (hc : SystemsWithFiveBounds.InverseSquareClustering C σ)
    (hh : Avoids σ q c) (X : PositiveSpan) (n : ℕ) (W : PositiveSpan) :
    c * (energy σ X 0 ^ n * energy σ W 0) ≤
      energy σ X 2 ^ n * energy σ W 2 - 2*q*(energy σ X 1 ^ n * energy σ W 1) +
        q^2*(energy σ X 0 ^ n * energy σ W 0) := by
  induction n generalizing W with
  | zero => simpa using hh W
  | succ n ih =>
    have ht (i : ℕ) := (energy_product hr hs hc X W i).const_mul (energy σ X i ^ n)
    have h := le_of_tendsto_of_tendsto' ((ht 0).const_mul c)
      (((ht 2).sub ((ht 1).const_mul (2*q))).add ((ht 0).const_mul (q^2)))
      (fun m => ih (times (space m) X W))
    simpa only [pow_succ _ n,mul_assoc] using h

theorem pulse_test (hr : HasReconstruction σ p) (Z : PositiveSpan) (k : ℕ) :
    ∃ W, ∀ i, energy σ W i = obs σ Z (k+i) := by
  obtain ⟨Y,hY⟩ := later_test (1+1) Z
  obtain ⟨W,hW⟩ := later_test k (Z+(-1:ℂ) • Y)
  refine ⟨W,fun i => ?_⟩
  have d := dynamics hr
  rw [energy,pairing hr,readout hr,orbit,orbit,hW σ p hr,map_add,map_smul,neg_one_smul,← sub_eq_add_neg,hY σ p hr,
    ← d.add,Nat.cast_add,add_comm (i:ℝ≥0)]
  rfl

theorem pulse_copies (hr : HasReconstruction σ p) (hs : σ.IsPermInvariant)
    (hc : SystemsWithFiveBounds.InverseSquareClustering C σ)
    (hh : Avoids σ q c) (hcq : c ≤ (1-q)^2) (Z : PositiveSpan) (k n : ℕ) :
    c * obs σ Z k ^ n ≤ obs σ Z (k+2) ^ n - 2*q*obs σ Z (k+1) ^ n + q^2*obs σ Z k ^ n := by
  cases n with
  | zero => simp only [pow_zero,mul_one]; linarith only [hcq]
  | succ n =>
    obtain ⟨W,hW⟩ := pulse_test hr Z k
    simpa only [hW,add_zero,pow_succ _ n] using copies hr hs hc hh W n W

#print axioms copies
#print axioms pulse_test
#print axioms pulse_copies
end
end Phase
