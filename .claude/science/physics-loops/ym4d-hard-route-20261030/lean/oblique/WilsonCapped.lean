import WilsonExcess

/-!
Compare the truncated costs in both directions. In particular
capping does not impose a new rate above the sweep test.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
  [IsProbabilityMeasure (law G N β)] (K : ℕ → Bool) (b : ℕ)

def capped (n : ℕ) :=
  81 * corr d ct β b 0 + 4 * ∑ j ∈ range n, ((j:ℝ)+4)^2 * charge d ct β K b j

theorem capped_lower (h : Grid K b) (symm : SymmTrace G) (n : ℕ) :
    ∑ j ∈ range n, count 4 j * corr d ct β b j ≤ 16 * capped d ct β K b n :=
  fourth_sum _ _ (corr_nn d ct β b h.pos) (corr_anti d ct β b h.pos) n
    (fun j _ => pay_capped d ct β h symm j)

theorem charge_upper (bp : 0 < b) (j : ℕ) :
    charge d ct β K b j ≤ (2*(j:ℝ)+4) * corr d ct β b j := by
  let μ := law G N β
  let f := evolve d ct β b j
  have p : test μ f f ≤ corr d ct β b j :=
    (corr_pair d ct β b bp j j).le.trans (corr_anti d ct β b bp (by omega))
  refine le_trans ?_ (mul_le_mul_of_nonneg_left p (by positivity : 0 ≤ 2*(j:ℝ)+4))
  rw [← smul_eq_mul (2*(j:ℝ)+4),← map_smul]
  unfold charge
  apply integral_mono (mul_int μ _ _) (mul_int μ _ _)
  intro U
  simp only [ContinuousMap.mul_apply,ContinuousMap.smul_apply,smul_eq_mul]
  linarith only [mul_le_mul_of_nonneg_right (excess_le d ct β K b j U) (sq_nonneg (f U))]

theorem capped_upper (bp : 0 < b) {n : ℕ} (np : 0 < n) :
    capped d ct β K b n ≤ 337 * ∑ j ∈ range n, count 4 j * corr d ct β b j := by
  let c := corr d ct β b
  have e : c 0 ≤ ∑ j ∈ range n, count 4 j * c j := by
    have z : count 4 0 = 1 := by norm_num [count]
    simpa only [z,one_mul] using single_le_sum (f := fun j => count 4 j * c j)
      (fun j _ => mul_nonneg (count_nn _ _) (corr_nn d ct β b bp j)) (mem_range.mpr np)
  have a : 4 * ∑ j ∈ range n, ((j:ℝ)+4)^2 * charge d ct β K b j ≤
      256 * ∑ j ∈ range n, count 4 j * c j := by
    rw [mul_sum,mul_sum]
    apply sum_le_sum
    intro j _
    have u : 4*((j:ℝ)+4)^2*(2*(j:ℝ)+4) ≤ 256*count 4 j := by
      unfold count
      linarith only [Nat.cast_nonneg (α := ℝ) j,sq_nonneg (j:ℝ),
        (by positivity : (0:ℝ) ≤ (j:ℝ)^3)]
    have r := mul_le_mul_of_nonneg_right u (corr_nn d ct β b bp j)
    linarith only [r,mul_le_mul_of_nonneg_left (charge_upper d ct β K b bp j)
      (sq_nonneg ((j:ℝ)+4))]
  unfold capped
  linarith only [e,a]

#print axioms capped_lower
#print axioms capped_upper
end ObliqueWilson.Wave
