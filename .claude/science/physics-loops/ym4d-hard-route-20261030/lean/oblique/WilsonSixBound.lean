import WilsonSix
import WilsonScaleSum
import WilsonProfile

/-!
An estimate at one physical radius by a sixth moment of the
positive sweep correlations up to the square of that radius
in units of wall spacing.
-/
noncomputable section
open MeasureTheory YangMills.Wilson StressCharge
namespace ObliqueWilson.Wave
open Fold
variable {N : ℕ} {G : GaugeModel} [NeZero N] [SecondCountableTopology G.Carrier]
  {μ : Measure (Field G N)} [IsFiniteMeasure μ] {T S : Op G N}

theorem InversePair.six_bound (h : InversePair μ T S) (k : ℕ) (f : Obs G N) :
    R k ^ 12 * (square μ).q ((avg T k ^ 6) f) ≤
      150 * sixth (moment (lazyStep T S) f (test μ f)) (4^k) := by
  let n := 4^k
  let B := avg T k ^ 6
  let x := ((1-lazyStep T S ^ n : Op G N)^3) f
  let q := (square μ).q
  let c := moment (lazyStep T S) f (test μ f)
  have a : R k ^ 12 * q (B x) ≤ sixth c n :=
    (h.six_main k n f).trans (sixth_upper _ _ _ (h.decreasing f) n)
  have b : q (B (f-x)) ≤ 74 * c (2*n) := h.six_rest k n f
  have d : q (B f) ≤ 2*q (B x) + 2*q (B (f-x)) := by
    have e : B x + B (f-x) = B f := by rw [← map_add]; congr 1; abel
    have t := (square μ).para (B x) (B (f-x))
    rw [e] at t
    exact (le_add_of_nonneg_left ((square μ).pos _)).trans t.le
  have z := pow_nonneg (R_pos k).le 12
  have l : R k ^ 12 * c (2*n) ≤ sixth c n := sixth_lower c (h.decreasing f) k
  change R k ^ 12 * q (B f) ≤ 150 * sixth c n
  linarith only [a,l,mul_le_mul_of_nonneg_left b z,mul_le_mul_of_nonneg_left d z]

variable (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
  [IsProbabilityMeasure (law G N β)] {b : ℕ}

theorem six_power (bp : 0 < b) (k i : ℕ) (far : (4+2*(6*2^k))*b ≤ i) :
    R k ^ 12 * powerAt d β G i ≤ 150 * sixth (corr d ct β b) (4^k) := by
  have h := (inverse d ct β b).six_bound k (source d ct β b)
  rw [show corr d ct β b = _ from funext (corr_eq d ct β b bp)]
  refine le_trans (mul_le_mul_of_nonneg_left ?_ (pow_nonneg (R_pos k).le 12)) h
  let g := probe d ct β i
  have eq : powerAt d β G i = (square (law G N β)).q g := by
    change (∫ U, (predict d β i U)^2 ∂law G N β) = ∫ U, predict d β i U * predict d β i U ∂law G N β
    simp only [sq]
  rw [eq]
  apply min_square
  rw [← eq]
  have a := read_pow (walk d ct β b) k 6 0 (source d ct β b)
    (test (law G N β) g) (powerAt d β G i) (fun j hj => (propagate d ct β bp i (0+j)
      ((Nat.mul_le_mul_right b (by omega)).trans far)).2)
  simpa only [pow_zero,Module.End.one_apply] using a

#print axioms InversePair.six_bound
#print axioms six_power
end ObliqueWilson.Wave
