import WilsonBandEvents

/-!
Clipping preserves each mask, oddness and squared agreement.
The loss in a stress pairing only costs a fourth moment of
the variable against which the observable is tested.
-/
noncomputable section
open MeasureTheory YangMills.Wilson StressCharge
namespace ObliqueWilson.Wave.Band
open Fold

def cap (t x : ℝ) := max (-t) (min t x)

theorem cap_bound {t : ℝ} (ht : 0 ≤ t) (x : ℝ) : |cap t x| ≤ t := by
  rw [abs_le]
  unfold cap
  exact ⟨le_max_left _ _,max_le (by linarith) (min_le_left _ _)⟩

theorem cap_close (t x y : ℝ) : |cap t x - cap t y| ≤ |x-y| := by
  simp only [cap,abs_eq_max_neg]
  grind

theorem cap_tail {t : ℝ} (ht : 0 < t) (x X : ℝ) :
    (x-cap t x)*X ≤ (1/2)*(x*x) + (1/t^2)*(X*X*(X*X)) := by
  have e : |x-cap t x| ≤ |x| := by
    simp only [cap,abs_eq_max_neg]
    grind
  rcases le_total t |x| with h|h
  · have a : (x-cap t x)^2 ≤ x^2 := by
      simpa only [sq_abs] using pow_le_pow_left₀ (abs_nonneg _) e 2
    have b : t^2 ≤ x^2 := by
      simpa only [sq_abs] using pow_le_pow_left₀ ht.le h 2
    have c : X^2 ≤ t^2/4 + (1/t^2)*(X*X*(X*X)) := by
      field_simp
      linarith only [sq_nonneg (t^2-2*X^2)]
    linarith only [a,b,c,sq_nonneg (x-cap t x-2*X)]
  · obtain ⟨l,u⟩ := abs_le.mp h
    rw [cap,min_eq_right u,max_eq_right l,sub_self,zero_mul]
    simp only [← sq]
    positivity

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (β : ℝ) [IsProbabilityMeasure (law G N β)]

def clip (t : ℝ) (f : Obs G N) : Obs G N :=
  ⟨fun U => cap t (f U),continuous_const.max (continuous_const.min f.continuous)⟩

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem clip_kept {K : ℕ → Bool} {f : Obs G N} (k : Kept d K f) (t : ℝ) :
    Kept d K (clip t f) := fun U V => congrArg (cap t) (k U V)

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem clip_odd {f : Obs G N} (a : antisymmetric f) {t : ℝ} (ht : 0 ≤ t) :
    antisymmetric (clip t f) := by
  intro U
  change cap t (f (turn U)) = -cap t (f U)
  rw [a U]
  unfold cap
  grind

theorem clip_close (t : ℝ) (g h : Obs G N) :
    (square (law G N β)).q (clip t g - clip t h) ≤ (square (law G N β)).q (g-h) := by
  let μ := law G N β
  apply integral_mono (mul_int μ (clip t g - clip t h) _) (mul_int μ (g-h) _)
  intro U
  change (cap t (g U) - cap t (h U)) * (cap t (g U) - cap t (h U)) ≤ (g U-h U)*(g U-h U)
  rw [← sq,← sq]
  simpa only [sq_abs] using pow_le_pow_left₀ (abs_nonneg _) (cap_close t (g U) (h U)) 2

theorem clip_loss {t : ℝ} (ht : 0 < t) (g X : Obs G N) :
    test (law G N β) X (g-clip t g) ≤
      (1/2)*(square (law G N β)).q g + (1/t^2)*Orbit.fourth β X := by
  let μ := law G N β
  have a := (mul_int μ g g).const_mul (1/2 : ℝ)
  have b := (mul_int μ (X*X) (X*X)).const_mul (1/t^2)
  change _ ≤ (1/2)*(∫ U, g U * g U ∂μ) +
    (1/t^2)*(∫ U, (X*X) U * (X*X) U ∂μ)
  rw [← integral_const_mul,← integral_const_mul,← integral_add a b]
  exact integral_mono (mul_int μ (g-clip t g) X) (a.add b) fun U => cap_tail ht (g U) (X U)

#print axioms cap_tail
#print axioms clip_close
#print axioms clip_loss
end ObliqueWilson.Wave.Band
