import WilsonBandPrice

/-!
An absolute first-moment inequality on the two lists suffices
for geometric contraction without a mark-dependent error.
-/
noncomputable section
open MeasureTheory YangMills.Wilson StressCharge
namespace ObliqueWilson.Wave.Band
open Fold

theorem square_point {n : ℝ} (large : 32 ≤ n) (x y : ℝ) :
    n * |x * (|x|) - y * (|y|)| ≤ 32*(x*x) + n^2/16*((x-y)*(x-y)) := by
  have np : 0 ≤ n := by linarith
  have u : |y| ≤ |x|+|x-y| := by
    have h := abs_add_le x (y-x)
    rw [show x+(y-x) = y by ring,abs_sub_comm y x] at h
    exact h
  have rev : |(|x|)-(|y|)| ≤ |x-y| := by
    have v := abs_add_le (x-y) y
    rw [sub_add_cancel] at v
    rw [abs_le]
    constructor <;> linarith only [u,v]
  have a : |x * (|x|) - y * (|y|)| ≤ |x-y| * (|x|+|y|) := by
    rw [show x*|x| - y*|y| = x*(|x|-|y|)+(x-y)*|y| by ring]
    refine (abs_add_le _ _).trans ?_
    rw [abs_mul,abs_mul,abs_abs,mul_add,mul_comm |x-y| |x|]
    exact add_le_add (mul_le_mul_of_nonneg_left rev
      (abs_nonneg _)) le_rfl
  have v := mul_le_mul_of_nonneg_left u (abs_nonneg (x-y))
  have w := mul_le_mul_of_nonneg_left
    (show |x * (|x|) - y * (|y|)| ≤ 2 * |x-y| * |x| + |x-y|^2 by linarith only [a,v]) np
  have q := sq_nonneg (32*|x| - n*|x-y|)
  rw [← sq,← sq,← sq_abs x,← sq_abs (x-y)]
  linarith only [q,w,mul_nonneg (mul_nonneg np (sub_nonneg.mpr large)) (sq_nonneg |x-y|)]

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (β : ℝ)

def absoluteGap (r : ℕ → ℕ) (k : ℕ) : Prop :=
  ∀ u v : Obs G N, Kept d (mask r k 0) u → Kept d (mask r k 1) v →
    antisymmetric u → antisymmetric v →
    96 * (∫ U, |u U| ∂law G N β) ≤ R k * ∫ U, |u U - v U| ∂law G N β

def lifted (g : Obs G N) : Obs G N := ⟨fun U => g U * |g U|,g.continuous.mul g.continuous.abs⟩

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem lift_odd {g : Obs G N} (odd : antisymmetric g) : antisymmetric (lifted g) := by
  intro U
  change g (turn U) * |g (turn U)| = -(g U * |g U|)
  rw [odd U,abs_neg,neg_mul]

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem lift_kept {K : ℕ → Bool} {g : Obs G N} (h : Kept d K g) :
    Kept d K (lifted g) := by
  intro U V
  simp only [lifted,ContinuousMap.coe_mk,h U V]

theorem lifted_mass [IsProbabilityMeasure (law G N β)] (g : Obs G N) :
    (∫ U, |lifted g U| ∂law G N β) = (square (law G N β)).q g := by
  let μ := law G N β
  have x : (∫ U, |lifted g U| ∂μ) = (square μ).q g := by
    change _ = ∫ U, g U * g U ∂μ
    apply integral_congr_ae
    filter_upwards with U
    simp only [lifted,ContinuousMap.coe_mk,abs_mul,abs_abs,← sq,sq_abs]
  exact x

theorem lifted_cost [IsProbabilityMeasure (law G N β)] {n : ℝ} (large : 32 ≤ n) (g h : Obs G N) :
    n * (∫ U, |lifted g U - lifted h U| ∂law G N β) ≤
      32*(square (law G N β)).q g + n^2/16*(square (law G N β)).q (g-h) := by
  let μ := law G N β
  have upper : n * (∫ U, |lifted g U - lifted h U| ∂μ) ≤
      32*(square μ).q g + n^2/16*(square μ).q (g-h) := by
    have a := (mul_int μ g g).const_mul 32
    have b := (mul_int μ (g-h) (g-h)).const_mul (n^2/16)
    have e := ((lifted g).continuous.sub (lifted h).continuous).abs
    have l := (e.integrable_of_hasCompactSupport (μ := μ) (HasCompactSupport.of_compactSpace _)).const_mul n
    change _ ≤ 32 * (∫ U, g U*g U ∂μ) + n^2/16 * ∫ U, (g-h) U*(g-h) U ∂μ
    rw [← integral_const_mul,← integral_const_mul,← integral_const_mul,← integral_add a b]
    exact integral_mono l (a.add b) fun U => square_point large (g U) (h U)
  exact upper

theorem zero_price [IsProbabilityMeasure (law G N β)] {k : ℕ} (large : 32 ≤ R k) {r : ℕ → ℕ}
    (bound : absoluteGap (G := G) d β r k) : price (G := G) d β r k 0 := by
  intro g h kg kh og oh near
  let μ := law G N β
  have lower := bound _ _ (lift_kept d kg) (lift_kept d kh) (lift_odd og) (lift_odd oh)
  have upper := lifted_cost β large g h
  have x := lifted_mass β g
  have t := lower.trans upper
  rw [x] at t
  change R k^2 * (square μ).q (g-h) < 1024 * (square μ).q g at near
  linarith only [near,t]

#print axioms square_point
#print axioms lifted_cost
#print axioms zero_price
end ObliqueWilson.Wave.Band
