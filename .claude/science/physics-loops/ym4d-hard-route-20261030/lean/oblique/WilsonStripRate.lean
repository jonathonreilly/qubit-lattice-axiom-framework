import WilsonStripError
import WilsonStripTest
import WilsonSurvivalFloor

/-!
If the positive product test passes at one cutoff, every sufficiently
large included window has at least logarithmic total error. The tests
use the original law and one fixed weight throughout the window.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave.Orbit
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
  [IsProbabilityMeasure (law G N β)]
  {K : ℕ → Bool} {b : ℕ} (h : Grid K b) (symm : SymmTrace G)

theorem required_exposure {m k : ℕ} (km : k < 2*m) (big : (m:ℝ) ≤ ((2:ℝ)^k)^2)
    (pos : 0 < corr d ct β b 0)
    (rate : blockCost d ct β symm K b m ≤ m * corr d ct β b 0) :
    256 * Real.log ((2:ℝ)^k) * corr d ct β b 0 <
      ∑ i ∈ range (2^k), exposure d ct β b symm K (2^k+i) := by
  let c := corr d ct β b 0
  let n := (2:ℝ)^k
  let Y := unmarked d ct β symm K b (2^k) (2^k)
  have np : 0 < n := by unfold n; positivity
  let F := fun l : ℕ => ((2:ℝ)^l)^4 * unmarked d ct β symm K b (2^l) (2^l)
  have a : n^4 * Y ≤ ∑ l ∈ range (2*m), F l :=
    single_le_sum (f := F) (fun l _ => mul_nonneg (by positivity : 0 ≤ ((2:ℝ)^l)^4)
      (product_nn d ct β symm K b (2^l) (2^l))) (mem_range.mpr km)
  have up : 7680*(n^4*Y) ≤ n^2*c := by
    have p : 0 < c := pos
    have l : (m:ℝ)*c ≤ n^2*c := mul_le_mul_of_nonneg_right big p.le
    change 496*c + 7680 * (∑ l ∈ range (2*m), F l) ≤ m*c at rate
    linarith only [a,l,rate,p]
  by_contra! bad
  have l : Real.exp (-(2 * Real.log n))*c ≤ Y := by
    refine le_trans ?_ (survival_floor d ct β symm K b (2^k) (2^k) (2*Real.log n))
    apply mul_le_mul_of_nonneg_left _ (Real.exp_pos _).le
    unfold n c
    linarith only [bad]
  have eq (x : ℝ) : 2 * Real.log x = Real.log (x^2) := by rw [Real.log_pow]; norm_num
  rw [eq n,Real.exp_neg,Real.exp_log (by positivity),
    inv_mul_le_iff₀ (by positivity : 0 < n^2)] at l
  have p : 0 < n^2*c := mul_pos (by positivity) pos
  linarith only [p,up,mul_le_mul_of_nonneg_left l (sq_nonneg n)]

include h in
theorem required_static {m k : ℕ} (km : k < 2*m) (big : (m:ℝ) ≤ ((2:ℝ)^k)^2)
    (pos : 0 < corr d ct β b 0)
    (rate : blockCost d ct β symm K b m ≤ m * corr d ct β b 0)
    (x : ℕ → Obs G N)
    (loc : ∀ j ∈ Ico (2^k) (2^k+2^k), avoids d ((4+2*j)*b) ((5+2*j)*b) (x j))
    (odd : ∀ j ∈ Ico (2^k) (2^k+2^k), ∀ U, x j (flip d ((4+2*j)*b) U) = -x j U) :
    let f := source d ct β b
    256 * Real.log ((2:ℝ)^k) * corr d ct β b 0 <
      ∑ i ∈ range (2^k), error β (f*f) (x (2^k+i)) := by
  apply (required_exposure d ct β symm km big pos rate).trans_le
  apply sum_le_sum
  intro i hi
  have hj : 2^k+i ∈ Ico (2^k) (2^k+2^k) :=
    mem_Ico.mpr ⟨Nat.le_add_right _ _,Nat.add_lt_add_left (mem_range.mp hi) _⟩
  exact strip_error d ct β symm h _ (Nat.mul_lt_mul_of_pos_right (by omega) h.pos)
    (h.keep _) (loc _ hj) (odd _ hj)

#print axioms required_exposure
#print axioms required_static
end ObliqueWilson.Wave.Orbit
