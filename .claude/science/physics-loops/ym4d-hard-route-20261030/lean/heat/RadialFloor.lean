import FaceTest
import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

/-!
The three spatial dimensions and the extra momentum square in V
supply a factor t^(-5/2) even at an edge with no isolated pole.
Parametrize an energy shell by E = m + x², x real.
-/
noncomputable section
open Filter Topology MeasureTheory Real FaceRay FaceEdge
namespace RadialFloor

structure Profile where
  m : ℝ
  g : ℝ → ℝ
  mono : MonotoneOn g (Set.Ici 0)
  cont : Continuous g
  pos : ∀ y, 0 < y → 0 < g y

/-- After radial change of variable, V has this profile with
positive a and nonnegative b in each spin channel. -/
def stress (m a b : ℝ) (hm : 0 ≤ m) (ha : 0 < a) (hb : 0 ≤ b) : Profile where
  m := m
  g := fun y => sqrt (2*m+y)^3 * (a*y*(2*m+y) + b*m^2)
  mono := by
    intro x hx y _ h
    change 0 ≤ x at hx
    have hy := hx.trans h
    dsimp
    gcongr
  cont := by fun_prop
  pos := by intro y hy; positivity

namespace Profile
variable (w : Profile) {s t c : ℝ}

def density (x : ℝ) := x^4 * w.g (x^2)
def kernel (t x : ℝ) := w.density x * exp (-t*(w.m+x^2))
def mass (t : ℝ) := ∫ x, w.kernel t x
def below (c x : ℝ) := max (c-(w.m+x^2)) 0 * w.kernel 1 x

theorem nn (x : ℝ) : 0 ≤ w.density x := by
  by_cases h : x = 0
  · simp [h,density]
  exact mul_nonneg (by positivity) (w.pos _ (sq_pos_of_ne_zero h)).le

theorem rest (hi : Integrable (w.below c)) (zero : ∫ x, w.below c x = 0) :
    c ≤ w.m := by
  by_contra! small
  let x := sqrt ((c-w.m)/2)
  have hp : 0 < x := sqrt_pos_of_pos (by linarith)
  have hx : x^2 = (c-w.m)/2 := sq_sqrt (by linarith)
  have l : 0 < c - (w.m+x^2) := by linarith
  have pos : 0 < w.below c x := by
    unfold below kernel density
    have g := w.pos (x^2) (by positivity)
    positivity
  have allx : 0 ≤ w.below c := fun y =>
    mul_nonneg (le_max_right _ _) (mul_nonneg (w.nn y) (exp_pos _).le)
  have h : Continuous (w.below c) := by
    unfold below kernel density
    have := w.cont
    fun_prop
  exact (integral_pos_of_integrable_nonneg_nonzero h hi allx pos.ne').ne' zero

theorem scale (hc : c ≤ w.m) (ht : 0 < t) (hs : 1 ≤ s) (x : ℝ) :
    (s^4 * exp ((s^2-1)*t*c)) * w.kernel (s^2*t) x ≤ w.kernel t (s*x) := by
  have h : 0 ≤ s^2-1 := by nlinarith
  have k : s^4 * w.density x ≤ w.density (s*x) := by
    have a : x^2 ≤ (s*x)^2 := by nlinarith [mul_nonneg h (sq_nonneg x)]
    unfold density
    rw [mul_pow s x 4,← mul_assoc]
    exact mul_le_mul_of_nonneg_left (w.mono (Set.mem_Ici.mpr (sq_nonneg x)) (Set.mem_Ici.mpr (sq_nonneg (s*x))) a) (by positivity)
  unfold kernel
  rw [show s^4 * exp ((s^2-1)*t*c) * (w.density x * exp (-(s^2*t)*(w.m+x^2))) =
      s^4 * w.density x * (exp ((s^2-1)*t*c) * exp (-(s^2*t)*(w.m+x^2))) by ring,
      ← exp_add]
  apply mul_le_mul k _ (exp_pos _).le (w.nn _)
  apply exp_le_exp.mpr
  linarith only [mul_le_mul_of_nonneg_left hc (mul_nonneg h ht.le)]

theorem integral_scale (hc : c ≤ w.m) (ht : 0 < t) (hs : 1 ≤ s)
    (hi : Integrable (w.kernel t)) :
    (s^5 * exp ((s^2-1)*t*c)) * w.mass (s^2*t) ≤ w.mass t := by
  have sp : 0 < s := by linarith
  have p := integral_mono_of_nonneg
    (ae_of_all _ (fun x => mul_nonneg (show 0 ≤ s^4 * exp ((s^2-1)*t*c) by positivity)
        (show 0 ≤ w.kernel (s^2*t) x from mul_nonneg (w.nn _) (exp_pos _).le)))
    (hi.comp_mul_left' sp.ne') (ae_of_all _ (w.scale hc ht hs))
  rw [integral_const_mul,Measure.integral_comp_mul_left,abs_of_pos (inv_pos.mpr sp),
    smul_eq_mul,← div_eq_inv_mul] at p
  unfold mass
  linarith only [(le_div_iff₀ sp).mp p]
end Profile

variable {α : Type*} [MeasurableSpace α]

variable {ι : Type*} [MeasurableSpace ι]

/-- The heat and its subthreshold test use one common shell measure.
The latter only tests whether the V energy law sees energies below c. -/
structure Resolution (ι : Type*) [MeasurableSpace ι] (p : Data α) (c : ℝ) where
  ν : Measure ι
  W : ι → Profile
  finite : ∀ t, 0 < t → ∀ᵐ w ∂ν, Integrable ((W w).kernel t)
  outer : ∀ t, 0 < t → Integrable (fun w => (W w).mass t) ν
  heat : ∀ t, 0 < t → (p.u t).V = ∫ w, (W w).mass t ∂ν
  localTest : ∀ᵐ w ∂ν, Integrable ((W w).below c)
  fullTest : Integrable (fun w => ∫ x, (W w).below c x) ν
  test : ∫ z, deficit p c z ∂p.law.μ = ∫ w, (∫ x, (W w).below c x) ∂ν

variable {p : Data α} {c s t : ℝ} (r : Resolution ι p c)

theorem rest_floor (edge : Edge p c) : ∀ᵐ w ∂r.ν, c ≤ (r.W w).m := by
  have zero : ∫ z, deficit p c z ∂p.law.μ = 0 := by
    have a : deficit p c =ᵐ[p.law.μ] (fun _ => (0:ℝ)) := by
      filter_upwards [edge] with z hz
      exact max_eq_right (sub_nonpos.mpr (mul_le_mul_of_nonneg_right hz (exp_pos _).le))
    rw [integral_congr_ae a,integral_zero]
  rw [r.test] at zero
  have nn : 0 ≤ᵐ[r.ν] (fun w => ∫ x, (r.W w).below c x) :=
    ae_of_all _ fun w => integral_nonneg fun x =>
      mul_nonneg (le_max_right _ _) (mul_nonneg ((r.W w).nn x) (exp_pos _).le)
  filter_upwards [(integral_eq_zero_iff_of_nonneg_ae nn r.fullTest).mp zero,
    r.localTest] with w h hi
  exact (r.W w).rest hi h

include r in
theorem faster (edge : Edge p c) (ht : 0 < t) (hs : 1 ≤ s) :
    (s^5 * exp ((s^2-1)*t*c)) * (p.u (s^2*t)).V ≤ (p.u t).V := by
  have sp : 0 < s := by linarith
  have u : 0 < s^2*t := by positivity
  rw [r.heat _ u,r.heat _ ht,← integral_const_mul]
  apply integral_mono_ae ((r.outer _ u).const_mul _) (r.outer _ ht)
  filter_upwards [rest_floor r edge,r.finite _ ht] with w hw hi
  exact (r.W w).integral_scale hw ht hs hi

theorem slope_limit {v d : ℝ} (h : ∀ s : ℝ, 1 < s →
    s^5 * (v + (s^2-1)*d) ≤ v) : 5*v+2*d ≤ 0 := by
  let f (s : ℝ) := (s^4+s^3+s^2+s+1)*v+s^5*(s+1)*d
  have lim : Tendsto f (𝓝[>] 1) (𝓝 (f 1)) :=
    (show Continuous f by unfold f; fun_prop).continuousWithinAt
  have b : f 1 ≤ 0 := by
    apply le_of_tendsto lim
    filter_upwards [self_mem_nhdsWithin] with s hs
    have pos : 0 < s - 1 := sub_pos.mpr hs
    apply le_of_mul_le_mul_left _ pos
    unfold f
    linarith only [h s hs]
  unfold f at b
  linarith only [b]

include r in
theorem strengthened (edge : Edge p c) (ht : 0 < t) :
    (c*t+5/2)*(p.u t).V ≤ (p.u t).D := by
  have claim : ∀ s : ℝ, 1 < s → s^5 *
      ((p.u t).V + (s^2-1)*(c*t*(p.u t).V-(p.u t).D)) ≤ (p.u t).V := by
    intro s hs
    have sp : 0 < s := by linarith
    have h := support p (a := -((s^2-1)*t*c)) (show 0 < s^2*t by positivity) ht
    rw [exp_neg, inv_mul_le_iff₀ (exp_pos _)] at h
    have b := faster r edge ht hs.le
    rw [mul_assoc] at b
    apply le_trans _ b
    apply mul_le_mul_of_nonneg_left _ (by positivity)
    rw [p.derivative t ht]
    linarith only [h]
  linarith only [slope_limit claim]

#print axioms stress
#print axioms rest_floor
#print axioms faster
#print axioms strengthened
end RadialFloor
