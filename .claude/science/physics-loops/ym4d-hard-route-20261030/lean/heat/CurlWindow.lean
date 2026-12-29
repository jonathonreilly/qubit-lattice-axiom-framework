import Mathlib.MeasureTheory.Integral.Bochner.Set
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp

/-!
# The mass interval required by a successful curl measurement

D is the sign threshold, r the radius, z the mass times r.
The finite reference measure absorbs the weight exp(-mass).
The hypotheses on U, V, P come from the radial integrals in the note.
-/

noncomputable section
open Real MeasureTheory
namespace CurlWindow

def shape (z : ℝ) := exp (11/2 * log (1+z))
def main (D : ℝ) := 2 * exp 8 * shape D * exp (-D)
def tail (L : ℝ) := exp 1 * (1+L) * shape L * exp (-L)

private theorem grow {z x t : ℝ} (hz : 0 ≤ z) (hx : 24 ≤ x)
    (ht : 0 ≤ t) (le : z ≤ x + t) :
    shape z ≤ shape x * exp (t/4) := by
  have hp : 0 < 1+x := by linarith
  have a := log_le_sub_one_of_pos (show 0 < (1+z)/(1+x) by positivity)
  rw [log_div (by positivity) hp.ne'] at a
  have b : (1+z)/(1+x) ≤ 1+t/22 := by
    apply (div_le_iff₀ hp).mpr
    linarith only [le, ht, mul_le_mul_of_nonneg_right hx ht]
  unfold shape
  rw [← exp_add, exp_le_exp]
  linarith only [a,b]

/-- The upper bound on the heated shell holds after weighting the
measure by exp(-mass). We normalize all three readings by one constant. -/
def cap (r z : ℝ) : ℝ := shape z * exp (-z+z/r)

theorem middle {z r D L : ℝ} (hz : 0 ≤ z) (hd : 24 ≤ D)
    (h₁ : D-7 ≤ z) (h₂ : z ≤ L) (hr : L ≤ r) :
    (z+7-D) * cap r z ≤ main D := by
  let t := z+7-D
  have ht : 0 ≤ t := by unfold t; linarith
  have h := grow hz hd ht (by unfold t; linarith)
  have b : t ≤ 2 * exp (t/2) := by linarith only [add_one_le_exp (t/2)]
  have rp : 0 < r := by linarith
  have e : t/2 + (t/4 + (-z+z/r)) ≤ 8 + (-D) := by
    have q : z/r ≤ 1 := (div_le_one rp).mpr (h₂.trans hr)
    unfold t
    linarith
  calc
    _ ≤ 2 * exp (t/2) * (shape D * exp (t/4) * exp (-z+z/r)) := by
      unfold cap
      exact mul_le_mul b (mul_le_mul_of_nonneg_right h (exp_pos _).le)
        (mul_nonneg (exp_pos _).le (exp_pos _).le) (by positivity)
    _ = 2 * shape D * exp (t/2 + (t/4 + (-z+z/r))) := by
      simp only [exp_add]
      ring
    _ ≤ 2 * shape D * exp (8 + (-D)) :=
      mul_le_mul_of_nonneg_left (exp_monotone e) (by unfold shape; positivity)
    _ = _ := by unfold main; rw [exp_add]; ring

theorem far {z r D L : ℝ} (hd : 24 ≤ D) (hl : 24 ≤ L)
    (hz : L ≤ z) (hr : L ≤ r) :
    (z+7-D) * cap r z ≤ tail L := by
  have lp : 0 < 1+L := by linarith
  have h := grow (by linarith : 0 ≤ z) hl (sub_nonneg.mpr hz) (by linarith)
  have b : z+7-D ≤ (1+L)*exp ((z-L)/4) := by
    refine le_trans ?_ (mul_le_mul_of_nonneg_left (add_one_le_exp _) lp.le)
    linarith only [mul_le_mul_of_nonneg_right hl (sub_nonneg.mpr hz), hz, hd]
  have e : (z-L)/4 + ((z-L)/4 + (-z+z/r)) ≤ 1 + (-L) := by
    have q : z/r ≤ 1+(z-L)/2 := by
      apply (div_le_iff₀ (by linarith : 0 < r)).mpr
      linarith only [mul_le_mul_of_nonneg_right (hl.trans hr) (sub_nonneg.mpr hz), hz, hr]
    linarith only [q]
  calc
    _ ≤ (1+L)*exp ((z-L)/4) * (shape L * exp ((z-L)/4) * exp (-z+z/r)) := by
      unfold cap
      exact mul_le_mul b (mul_le_mul_of_nonneg_right h (exp_pos _).le)
        (mul_nonneg (exp_pos _).le (exp_pos _).le) (by positivity)
    _ = (1+L) * shape L * exp ((z-L)/4 + ((z-L)/4 + (-z+z/r))) := by
      simp only [exp_add]
      ring
    _ ≤ (1+L) * shape L * exp (1 + (-L)) :=
      mul_le_mul_of_nonneg_left (exp_monotone e) (by unfold shape; positivity)
    _ = _ := by unfold tail; rw [exp_add]; ring

/-- Reserve the contribution at four times the radius to get a lower
bound independent of the high-mass part of a single measurement. -/
theorem reserve {D U V P z : ℝ} (hd : 24 ≤ D) (hz : 0 ≤ z)
    (hu : 0 ≤ U) (hv : V ≤ (z+6)*U) (hp : P ≤ exp (-3*z)*U) :
    V - D*U + D/4*P ≤ max 0 (z+7-D) * U := by
  have dp : 0 ≤ D/4 := by linarith
  have coeff : z+6-D + D/4 * exp (-3*z) ≤ max 0 (z+7-D) := by
    by_cases small : z ≤ D/2
    · refine le_trans ?_ (le_max_left _ _)
      have h : exp (-3*z) ≤ 1 := exp_le_one_iff.mpr (by linarith)
      linarith only [small, hd, mul_le_mul_of_nonneg_left h dp]
    · refine le_trans ?_ (le_max_right _ _)
      have h : D/4 ≤ exp (3*z) := by linarith only [small, hd, add_one_le_exp (3*z)]
      have t := mul_le_mul_of_nonneg_right h (exp_pos (-3*z)).le
      rw [← exp_add, show 3*z + -3*z = 0 by ring, exp_zero] at t
      linarith only [t]
  linarith only [mul_le_mul_of_nonneg_right coeff hu, hv, mul_le_mul_of_nonneg_left hp dp]

/-- A nonpositive ray sign forces a weighted spectral mass in a window.
There is no upper cutoff on the measure, and no assumption of a density. -/
theorem forced {α : Type*} [MeasurableSpace α] (μ : Measure α) [IsFiniteMeasure μ]
    (z U V P : α → ℝ) (r D L : ℝ) (hd : 24 ≤ D) (hl : 24 ≤ L) (hr : L ≤ r)
    (zm : Measurable z) (hz : ∀ i, 0 ≤ z i)
    (ui : Integrable U μ) (vi : Integrable V μ) (pi : Integrable P μ)
    (hu : ∀ i, 0 ≤ U i) (bound : ∀ i, U i ≤ cap r (z i))
    (hv : ∀ i, V i ≤ (z i+6)*U i) (hp : ∀ i, P i ≤ exp (-3*z i)*U i)
    (sign : D * (∫ i, U i ∂μ) ≤ ∫ i, V i ∂μ) :
    D/4 * (∫ i, P i ∂μ) ≤
      μ.real {i | D-7 ≤ z i ∧ z i ≤ L} * main D + μ.real Set.univ * tail L := by
  let W := {i | D-7 ≤ z i ∧ z i ≤ L}
  have wm : MeasurableSet W := (measurableSet_le measurable_const zm).inter
    (measurableSet_le zm measurable_const)
  have tail0 : 0 ≤ tail L := by
    have h : 0 < 1+L := by linarith
    unfold tail shape
    positivity
  have each (i : α) : V i - D*U i + D/4*P i ≤
      W.indicator (fun _ => main D) i + tail L := by
    refine le_trans (reserve hd (hz i) (hu i) (hv i) (hp i)) ?_
    by_cases a : D-7 ≤ z i
    · have non : 0 ≤ z i+7-D := by linarith
      rw [max_eq_right non]
      refine le_trans (mul_le_mul_of_nonneg_left (bound i) non) ?_
      by_cases b : z i ≤ L
      · rw [Set.indicator_of_mem (show i ∈ W from ⟨a,b⟩)]
        exact le_add_of_le_of_nonneg (middle (hz i) hd a b hr) tail0
      · rw [Set.indicator_of_notMem (show i ∉ W from fun h => b h.2), zero_add]
        exact far hd hl (not_le.mp b).le hr
    · rw [max_eq_left (show z i+7-D ≤ 0 by linarith), zero_mul,
        Set.indicator_of_notMem (show i ∉ W from fun h => a h.1), zero_add]
      exact tail0
  have ii := (integrable_const (μ := μ) (main D)).indicator wm
  have proof := integral_mono ((vi.sub (ui.const_mul D)).add (pi.const_mul (D/4)))
    (ii.add (integrable_const (tail L))) each
  simp only [Pi.add_apply, Pi.sub_apply] at proof
  have sub : Integrable (fun i => V i - D*U i) μ := vi.sub (ui.const_mul D)
  rw [integral_add sub (pi.const_mul _), integral_sub vi (ui.const_mul _),
    integral_const_mul, integral_const_mul, integral_add ii (integrable_const _),
    integral_indicator_const _ wm, integral_const, smul_eq_mul, smul_eq_mul] at proof
  exact (le_add_of_nonneg_left (sub_nonneg.mpr sign)).trans proof

/-- Minus the constant term from differentiating w times the shifted
radial density. The other term from integrating by parts is one. -/
theorem radial {w z : ℝ} (hw : 0 < w) (hz : 0 ≤ z) :
    let a := (3/2 : ℝ) * (1+w/(w+2*z)) + 2*w*(w+z)/((w+z)^2+4*z^2)
    3/2 ≤ a ∧ a ≤ 5 := by
  dsimp only
  have first : w/(w+2*z) ≤ 1 := by
    apply (div_le_one (by positivity)).mpr
    linarith only [hz]
  have second : 2*w*(w+z)/((w+z)^2+4*z^2) ≤ 2 := by
    apply (div_le_iff₀ (by positivity)).mpr
    linarith only [mul_nonneg hw.le hz, sq_nonneg z]
  constructor
  · have a : 0 ≤ w/(w+2*z) := by positivity
    have b : 0 ≤ 2*w*(w+z)/((w+z)^2+4*z^2) := by positivity
    linarith only [a, b]
  · linarith only [first, second]

/-- The power 9/2 in the price for a successful direction after
charging at most half the reserve to the tail. Here x = log r,
p is the integrated reserve, m the mass of the window. -/
theorem price {x D p m t c : ℝ} (hd : 24 ≤ D) (hm : 0 ≤ m)
    (lower : c * exp (-2*x) ≤ p) (small : t ≤ D/8 * p)
    (cost : D/4 * p ≤ m * main D + t) :
    c * exp (D-2*x) ≤ 32 * exp 8 * m * exp (9/2 * log (1+D)) := by
  have dp : 0 < D := by linarith
  have h : D * (c * exp (-2*x)) ≤ 8 * (m * main D) := by
    linarith only [mul_le_mul_of_nonneg_left lower dp.le, cost, small]
  have shapeEq : shape D = (1+D) * exp (9/2 * log (1+D)) := by
    unfold shape
    rw [show (11/2:ℝ) * log (1+D) = log (1+D) + 9/2 * log (1+D) by ring,
      exp_add, exp_log (by positivity)]
  unfold main at h
  rw [shapeEq] at h
  have e := mul_le_mul_of_nonneg_right h (exp_pos D).le
  have eq : exp (-D) * exp D = 1 := by rw [← exp_add, neg_add_cancel, exp_zero]
  have extra := mul_nonneg (show 0 ≤ D-1 by linarith)
    (show 0 ≤ exp 8 * m * exp (9/2 * log (1+D)) by positivity)
  apply le_of_mul_le_mul_left _ dp
  rw [show exp (D-2*x) = exp D * exp (-2*x) by rw [← exp_add]; congr 1; ring]
  linear_combination e + 16 * m * exp 8 * (1+D) * exp (9/2 * log (1+D)) * eq + 16 * extra

#print axioms middle
#print axioms far
#print axioms reserve
#print axioms forced
#print axioms radial
#print axioms price

end CurlWindow
