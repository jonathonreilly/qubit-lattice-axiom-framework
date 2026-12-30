import WilsonSliceCost

/-!
Compare two normalized positive densities by the square of the
difference of their predictions. No bound on either density ratio.
-/
noncomputable section
open MeasureTheory
namespace ObliqueWilson.Time.Information

theorem hellinger {p q : ℝ} (hp : 0 < p) (hq : 0 < q) :
    (Real.sqrt p - Real.sqrt q)^2 ≤ p * (Real.log p - Real.log q) - p + q := by
  have a := Real.log_le_sub_one_of_pos (div_pos (Real.sqrt_pos.mpr hq) (Real.sqrt_pos.mpr hp))
  rw [Real.log_div (Real.sqrt_pos.mpr hq).ne' (Real.sqrt_pos.mpr hp).ne',
    Real.log_sqrt hq.le,Real.log_sqrt hp.le,le_sub_iff_add_le,le_div_iff₀ (Real.sqrt_pos.mpr hp)] at a
  have b := mul_le_mul_of_nonneg_right a (Real.sqrt_nonneg p)
  rw [mul_assoc,← sq,Real.sq_sqrt hp.le] at b
  linarith only [b,Real.sq_sqrt hp.le,Real.sq_sqrt hq.le]

theorem local_bound {p q x B : ℝ} (hp : 0 < p) (hq : 0 < q) (hx : |x| ≤ B) (d : ℝ) :
    d * (p*x - q*x) ≤ d^2/4 * (p+q) +
      2*B^2 * (p * (Real.log p - Real.log q) - p + q) := by
  let r := Real.sqrt p
  let s := Real.sqrt q
  have hr : r^2 = p := Real.sq_sqrt hp.le
  have hs : s^2 = q := Real.sq_sqrt hq.le
  have a : (r+s)^2 ≤ 2*(p+q) := by linarith only [sq_nonneg (r-s),hr,hs]
  have b : x^2*(r-s)^2 ≤ B^2*(p * (Real.log p - Real.log q) - p + q) := by
    apply mul_le_mul _ (hellinger hp hq) (sq_nonneg _) (sq_nonneg _)
    simpa using pow_le_pow_left₀ (abs_nonneg x) hx 2
  rw [← hr,← hs] at a b ⊢
  linarith only [sq_nonneg (d*(r+s) - 4*x*(r-s)),mul_le_mul_of_nonneg_left a (sq_nonneg d),b]

variable {X : Type*} [TopologicalSpace X] [CompactSpace X]
  [MeasurableSpace X] [OpensMeasurableSpace X] (ν : Measure X) [IsFiniteMeasure ν]

theorem integrable {g : X → ℝ} (h : Continuous g) : Integrable g ν :=
  h.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)

theorem compare (p q x : X → ℝ) (cp : Continuous p) (cq : Continuous q) (cx : Continuous x)
    (hp : ∀ y, 0 < p y) (hq : ∀ y, 0 < q y)
    (np : ∫ y, p y ∂ν = 1) (nq : ∫ y, q y ∂ν = 1) {B : ℝ} (hx : ∀ y, |x y| ≤ B) :
    ((∫ y, p y*x y ∂ν) - ∫ y, q y*x y ∂ν)^2 ≤
      4*B^2 * ∫ y, p y * (Real.log (p y) - Real.log (q y)) ∂ν := by
  let d := (∫ y, p y*x y ∂ν) - ∫ y, q y*x y ∂ν
  have k : Continuous (fun y => p y * (Real.log (p y) - Real.log (q y))) := cp.mul ((cp.log (fun y => (hp y).ne')).sub (cq.log (fun y => (hq y).ne')))
  have a : Integrable (fun y => d * (p y*x y-q y*x y)) ν :=
    (integrable ν ((cp.mul cx).sub (cq.mul cx))).const_mul d
  have b : Integrable (fun y => d^2/4*(p y+q y)) ν :=
    (integrable ν (cp.add cq)).const_mul (d^2/4)
  have kp : Integrable (fun y => p y*(Real.log (p y)-Real.log (q y))-p y) ν :=
    integrable ν (k.sub cp)
  have c : Integrable (fun y => 2*B^2*(p y*(Real.log (p y)-Real.log (q y))-p y+q y)) ν :=
    (kp.add (integrable ν cq)).const_mul (2*B^2)
  have px : Integrable (fun y => p y*x y) ν := integrable ν (cp.mul cx)
  have qx : Integrable (fun y => q y*x y) ν := integrable ν (cq.mul cx)
  have e := integral_mono a (b.add c) (fun y => local_bound (hp y) (hq y) (hx y) d)
  simp only [Pi.add_apply] at e
  rw [integral_add b c,integral_const_mul,integral_const_mul,integral_const_mul,
    integral_sub px qx,
    integral_add (integrable ν cp) (integrable ν cq),
    integral_add kp (integrable ν cq),
    integral_sub (integrable ν k) (integrable ν cp),np,nq] at e
  unfold d at e
  linarith only [e]

#print axioms hellinger
#print axioms local_bound
#print axioms compare
end ObliqueWilson.Time.Information
