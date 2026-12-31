import WilsonShearProbe

/-! A compact probe can have Fourier zeros. In the forward cone
they cost at most an exponentially small additive term. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe
open Smear
variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α} (K : Momentum p)

variable (P : Shape) {r : ℝ}

def signal (r : ℝ) := ∫ z, exp (-r*p.law.E z) * amplitude K P z ^ 2 ∂p.law.μ

theorem visible (hr : 0 < r) :
    Integrable (fun z => exp (-r*p.law.E z) * amplitude K P z ^ 2) p.law.μ ∧
    ∀ z, exp (-r*p.law.E z) * amplitude K P z ^ 2 ≤ exp (-r*p.law.E z) := by
  have h (z) : exp (-r*p.law.E z)*amplitude K P z ^ 2 ≤ exp (-r*p.law.E z) := by
    apply mul_le_of_le_one_right (exp_pos _).le
    nlinarith [abs_le.mp (amp_le K P z)]
  have f := p.law.finite r hr
  exact ⟨f.mono_nonneg (f.aemeasurable.mul ((amp_meas K P).pow_const 2)).aestronglyMeasurable
    (.of_forall fun _ => by positivity) (.of_forall h),h⟩

theorem sandwich (hr : 0 < r) :
    signal K P r ≤ (p.u r).V ∧
    (p.u (2*r)).V ≤ 16 * signal K P r + exp (-r) * (p.u r).V := by
  have h := visible K P hr
  have i := p.law.finite r hr
  have j := h.1.const_mul (16:ℝ)
  have k := i.const_mul (exp (-r))
  rw [p.heat _ hr,p.heat _ (by positivity),CurlRay.heat,CurlRay.heat,
    Real.exp_log hr,Real.exp_log (by positivity : 0 < 2*r)]
  refine ⟨integral_mono h.1 i h.2,?_⟩
  rw [signal,← integral_const_mul,← integral_const_mul,← integral_add j k]
  refine integral_mono (p.law.finite _ (by positivity)) (j.add k) (fun z => ?_)
  simp only
  rcases le_total (p.law.E z) 1 with a|a
  · apply le_add_of_le_of_nonneg _ (by positivity)
    have q : 1 ≤ 16 * amplitude K P z ^ 2 := by nlinarith [low K P z a]
    have b : exp (-(2*r)*p.law.E z) ≤ exp (-r*p.law.E z) := by
      apply Real.exp_monotone
      linarith only [mul_nonneg hr.le (p.law.positive z)]
    linarith only [b,mul_le_mul_of_nonneg_left q (exp_pos (-r*p.law.E z)).le]
  · apply le_add_of_nonneg_of_le (by positivity)
    rw [← Real.exp_add]
    apply Real.exp_monotone
    linarith only [mul_le_mul_of_nonneg_left a hr.le]

theorem read (A : Axis) (curl : ∀ t : ℝ, 0 < t → A.signal t = (p.u t).H)
    (j : ℕ) : reading A (j+2) ≤ 2*4^8*(R j^8 *
      (16*signal K P (R j) + exp (-R j)*(p.u (R j)).V)) := by
  have b := R_pos j
  have e := FaceRay.support (a:=0) p (show 0 < 2*R j by positivity)
    (show 0 < 4*R j by positivity)
  rw [exp_zero,one_mul,sub_zero,one_mul] at e
  have h := (p.u (4*R j)).bounds
  have c := h.2.2.2
  rw [p.derivative _ (by positivity)] at c
  have u : (p.u (4*R j)).H ≤ 2*(16*signal K P (R j) + exp (-R j)*(p.u (R j)).V) := by
    linarith only [c,e,h.1,(Probe.sandwich K P b).2]
  rw [reading,curl _ (R_pos _),show R (j+2) = 4*R j by unfold R; rw [pow_add]; ring]
  linarith only [mul_le_mul_of_nonneg_left u (by positivity : 0 ≤ (R j)^8)]

#print axioms visible
#print axioms sandwich
#print axioms read
end ObliqueWilson.Time.Shear.Probe
