import WilsonBlockGap
import WilsonDetect

/-!
A necessary bound on local estimators at every cutoff passing the
positive path test with unit tolerance and a nonzero reference pair.
This is a test of that sufficient criterion for the gap.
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

theorem product_nn (K : ℕ → Bool) (b j n : ℕ) :
    0 ≤ unmarked d ct β symm K b j n := by
  have l := compress_mono d ct β b j (survives d ct β symm K b j n).1
  rw [map_zero] at l
  exact integral_nonneg fun U => mul_nonneg (l U) (mul_self_nonneg _)

include h in
theorem error_floor {m k : ℕ} (km : k < 2*m) (big : (m:ℝ) ≤ ((2:ℝ)^k)^4)
    (pos : 0 < corr d ct β b 0)
    (rate : blockCost d ct β symm K b m ≤ m * corr d ct β b 0)
    {i : ℕ} (ij : i ≤ 2*2^k+4) (x : Obs G N)
    (loc : avoids d (i*b) ((i+1)*b) x)
    (odd : ∀ U, x (flip d (i*b) U) = -x U) :
    (128 * corr d ct β b 0)^2 <
      ((2:ℝ)^k)^2 * fourth β (source d ct β b) * fourth β (1-x) := by
  by_contra! err
  have l := strip_test d ct β h symm (2^k) (2^k) i ij x loc odd (by simpa using err)
  let F := fun j : ℕ => ((2:ℝ)^j)^4 * unmarked d ct β symm K b (2^j) (2^j)
  have a : F k ≤ ∑ j ∈ range (2*m), F j := single_le_sum
    (fun j _ => mul_nonneg (by positivity : 0 ≤ ((2:ℝ)^j)^4)
      (product_nn d ct β symm K b (2^j) (2^j))) (mem_range.mpr km)
  have r := mul_le_mul_of_nonneg_left l (by positivity : 0 ≤ ((2:ℝ)^k)^4)
  have t := mul_le_mul_of_nonneg_right big pos.le
  unfold blockCost at rate
  unfold F at a
  linarith only [a,t,r,rate,pos,mul_nonneg (Nat.cast_nonneg (α := ℝ) m) pos.le]
end Orbit

open Orbit StressCharge
variable (symm : SymmTrace G)

include symm in
theorem reference_le (c : Cutoff) (room0 : room c 0) :
    letI := probability (N := periodN c) G ct c.beta
    |pair G c.beta (site c 1 (index 0))| ≤ corr (box (periodN c)) ct c.beta (c.L^c.K) 0 := by
  let := probability (N := periodN c) G ct c.beta
  let r := 4*c.L^c.K
  let D := box (periodN c)
  have p : 0 < c.L^c.K := pow_pos (NeZero.pos _) _
  have t : r < shell c 0 := by
    change 4*c.L^c.K < c.L^c.K * 128
    omega
  have l := box_pair c ct symm 0 room0
  simp only [envelope,bound,prod_range_zero,mul_one] at l
  refine l.trans ((Fold.step D ct symm c.beta (by unfold r; omega : 2 < r) t).trans
    ((paid_le D c.beta ct symm r _).trans ?_))
  simp only [corr,moment,pow_zero,Module.End.one_apply,powerAt,sq]
  exact le_rfl

include symm in
theorem required_error (c : Cutoff) {K : ℕ → Bool} (h : Grid K (c.L^c.K))
    (room0 : room c 0) (nz : pair G c.beta (site c 1 (index 0)) ≠ 0)
    {m k : ℕ} (km : k < 2*m) (big : (m:ℝ) ≤ ((2:ℝ)^k)^4)
    (rate : pathCost ct symm c K m ≤ m * |pair G c.beta (site c 1 (index 0))|)
    {i : ℕ} (ij : i ≤ 2*2^k+4) (x : Obs G (periodN c))
    (loc : avoids (box (periodN c)) (i*(c.L^c.K)) ((i+1)*(c.L^c.K)) x)
    (odd : ∀ U, x (flip (box (periodN c)) (i*(c.L^c.K)) U) = -x U) :
    letI := probability (N := periodN c) G ct c.beta
    let d := box (periodN c)
    let b := c.L^c.K
    (128 * corr d ct c.beta b 0)^2 <
      ((2:ℝ)^k)^2 * fourth c.beta (source d ct c.beta b) * fourth c.beta (1-x) := by
  let := probability (N := periodN c) G ct c.beta
  have l := reference_le ct symm c room0
  exact error_floor (box (periodN c)) ct c.beta h symm km big
    ((abs_pos.mpr nz).trans_le l)
    (rate.trans (mul_le_mul_of_nonneg_left l (Nat.cast_nonneg _))) ij x loc odd

#print axioms Orbit.error_floor
#print axioms reference_le
#print axioms required_error
end ObliqueWilson.Wave
