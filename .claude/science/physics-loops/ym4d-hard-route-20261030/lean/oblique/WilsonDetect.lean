import WilsonEstimator
import WilsonExposure
import WilsonStrip

/-!
Test the proposed rate with observables whose conditional means
on the grid change sign. Uniformly accurate estimation on a block
prevents smallness of the positive product there.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
namespace Orbit
variable [IsProbabilityMeasure (law G N β)]
  {K : ℕ → Bool} {b : ℕ} (h : Grid K b) (symm : SymmTrace G)

theorem compress_norm (b j : ℕ) (x : Obs G N) :
    let C := compress d ct β b j
    test (law G N β) (C x) (C x) ≤ test (law G N β) x x := by
  let C := compress d ct β b j
  let μ := law G N β
  have s (y : Obs G N) : test μ 1 (y*y) = test μ y y := by
    change (∫ U, y U * y U * 1 ∂μ) = ∫ U, y U * y U ∂μ
    simp
  change test μ (C x) (C x) ≤ test μ x x
  rw [← s,← s x]
  have e : test μ 1 (C (x*x)) = test μ 1 (x*x) := by
    rw [← compress_adj d ct β b j,compress_one]
  rw [← e]
  apply integral_mono (mul_int μ _ _) (mul_int μ _ _)
  intro U
  exact mul_le_mul_of_nonneg_right (compress_sq d ct β b j x U) (show (0:ℝ) ≤ 1 by norm_num)

include h

theorem detect (x : Obs G N) (i j : ℕ) (ij : i ≤ 2*j+4)
    (odd : ∀ U, project d K ct β x (flip d (i*b) U) = -project d K ct β x U) :
    exposure d ct β b symm K j ^ 2 ≤ fourth β (source d ct β b) * fourth β (1-x) := by
  let f := source d ct β b
  let a := weakest d ct β symm K b (2*(j+2)+1)
  let C := compress d ct β b j
  have p : 0 ≤ fourth β f := (square _).pos _
  have l : fourth β a ≤ fourth β (1-x) := by
    refine (estimator d ct β h symm (project_kept d K ct β x) i j ij odd).trans ?_
    have e : project d K ct β 1 = 1 := fixed d ct β (fun _ _ => rfl)
    simpa only [map_sub,e] using fourth_proj d ct β K (1-x)
  exact (cs β (f*f) (C (a*a))).trans (mul_le_mul_of_nonneg_left
    ((compress_norm d ct β b j (a*a)).trans l) p)

theorem detected_block (j n : ℕ) {δ : ℝ} (dp : 0 ≤ δ)
    (est : ∀ k < n, ∃ (x : Obs G N) (i : ℕ), i ≤ 2*(j+k)+4 ∧
      (∀ U, project d K ct β x (flip d (i*b) U) = -project d K ct β x U) ∧
      fourth β (source d ct β b) * fourth β (1-x) ≤ δ^2) :
    corr d ct β b 0 ≤ unmarked d ct β symm K b j n + n*δ/256 := by
  refine (exposure_lower d ct β b symm K j n).trans (add_le_add le_rfl ?_)
  have s : (∑ k ∈ range n, exposure d ct β b symm K (j+k)) ≤ ∑ _k ∈ range n, δ := by
    apply sum_le_sum
    intro k hk
    obtain ⟨x,i,ij,o,r⟩ := est k (mem_range.mp hk)
    exact le_of_sq_le_sq ((detect d ct β h symm x i (j+k) ij o).trans r) dp
  rw [sum_const,card_range,nsmul_eq_mul] at s
  linarith only [s]

/-- The test observable may use every depth on either side. Only
the two ends of the intervening strip must be retained. -/
theorem strip_test (j n i : ℕ) (ij : i ≤ 2*j+4) (x : Obs G N)
    (loc : avoids d (i*b) ((i+1)*b) x)
    (odd : ∀ U, x (flip d (i*b) U) = -x U)
    (err : (n:ℝ)^2 * fourth β (source d ct β b) * fourth β (1-x) ≤
      (128 * corr d ct β b 0)^2) :
    corr d ct β b 0 / 2 ≤ unmarked d ct β symm K b j n := by
  let δ := Real.sqrt (fourth β (source d ct β b) * fourth β (1-x))
  have p : 0 ≤ δ := Real.sqrt_nonneg _
  have e : δ^2 = fourth β (source d ct β b) * fourth β (1-x) :=
    Real.sq_sqrt (mul_nonneg ((square _).pos _) ((square _).pos _))
  have q := strip_odd d ct β K symm (Nat.mul_lt_mul_of_pos_right (Nat.lt_succ_self i) h.pos)
    (h.keep i) (h.keep (i+1)) loc odd
  have m := detected_block d ct β h symm j n p
    (fun k _ => ⟨x,i,by omega,q,e.ge⟩)
  have l : (n:ℝ)*δ ≤ 128 * corr d ct β b 0 := by
    apply le_of_sq_le_sq _ (mul_nonneg (by norm_num) (corr_nn d ct β b h.pos 0))
    rw [mul_pow,e,← mul_assoc]
    exact err
  linarith only [l,m]

#print axioms strip_test
#print axioms compress_norm
#print axioms detect
#print axioms detected_block
end Orbit
end ObliqueWilson.Wave
