import WilsonProfile

/-!
A fourth moment of the original prediction controls all the
iterates. Use the supporting line of the fourth power.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
namespace Orbit

theorem quad {a b c : ℝ} (ap : 0 ≤ a)
    (h : ∀ t : ℝ, 0 ≤ a*t^2 - 2*c*t + b) : c^2 ≤ a*b := by
  rcases ap.eq_or_lt with e|e
  · rw [← e] at h ⊢
    by_cases z : c = 0
    · simp [z]
    have k := h ((b+1)/(2*c))
    rw [mul_div_cancel₀ _ (by positivity : (2:ℝ)*c ≠ 0)] at k
    linarith
  have k := h (c/a)
  field_simp at k
  linarith

variable [IsProbabilityMeasure (law G N β)]

def fourth (x : Obs G N) := test (law G N β) (x*x) (x*x)

theorem cs (x y : Obs G N) :
    (test (law G N β) x y)^2 ≤ test (law G N β) x x * test (law G N β) y y := by
  let μ := law G N β
  apply quad (show 0 ≤ test μ x x from (square μ).pos x)
  intro t
  have k : 0 ≤ test μ (t • x - y) (t • x - y) := (square μ).pos _
  rw [map_sub,map_smul,symmetry μ (_-_) x,symmetry μ (_-_) y,map_sub,map_smul,
    map_sub (test μ y),map_smul,symmetry μ y x] at k
  simp only [smul_eq_mul] at k
  linarith only [k]

theorem fourth_proj (K : ℕ → Bool) (x : Obs G N) :
    fourth β (project d K ct β x) ≤ fourth β x := by
  let μ := law G N β
  let y := project d K ct β x
  have k : Kept d K (y*y*y : Obs G N) := by
    intro U V
    simp only [ContinuousMap.mul_apply,y,project_kept d K ct β x U V]
  have e := project_test d K ct β x (y*y*y) k
  have a : test μ (y*y*y) y = fourth β y := by
    rw [fourth]
    change (∫ U, y U * (y U * y U * y U) ∂μ) = ∫ U, y U * y U * (y U * y U) ∂μ
    apply integral_congr_ae
    filter_upwards with U
    ring
  have r : 4 * test μ (y*y*y) x - 3 * fourth β y ≤ fourth β x := by
    change 4 * (∫ U, x U * (y*y*y) U ∂μ) - 3 * (∫ U, (y*y) U * (y*y) U ∂μ) ≤
      ∫ U, (x*x) U * (x*x) U ∂μ
    rw [← integral_const_mul,← integral_const_mul,
      ← integral_sub ((mul_int μ x (y*y*y)).const_mul 4) ((mul_int μ (y*y) (y*y)).const_mul 3)]
    apply integral_mono (((mul_int μ x (y*y*y)).const_mul 4).sub
      ((mul_int μ (y*y) (y*y)).const_mul 3)) (mul_int μ (x*x) (x*x))
    intro U
    simp only [Pi.sub_apply,ContinuousMap.mul_apply]
    linarith only [sq_nonneg (x U^2-y U^2),sq_nonneg (y U*(x U-y U))]
  linarith only [e,a,r]

theorem fourth_evolve (b j : ℕ) :
    fourth β (evolve d ct β b j) ≤ fourth β (source d ct β b) := by
  induction j with
  | zero => simp [evolve]
  | succ j ih =>
    rw [evolve,pow_succ',Module.End.mul_apply,sweep,Module.End.mul_apply]
    exact (fourth_proj d ct β _ _).trans ((fourth_proj d ct β _ _).trans ih)

#print axioms cs
#print axioms fourth_evolve
end Orbit
end ObliqueWilson.Wave
