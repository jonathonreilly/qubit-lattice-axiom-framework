import WilsonIsolated
import StressControl
import Mathlib.Analysis.SpecialFunctions.Gamma.Basic

/-!
A gapless control for the continuum inequalities. This is a model
of the numerical shell, heat and charge hypotheses only. No Wilson
matching, fields or representation of translations are asserted.
-/
noncomputable section
open MeasureTheory Real Set StressCharge FaceRay
namespace ObliqueWilson.Control

def energy (x : ℝ) := max x 0
def density (x : ℝ) := ENNReal.ofReal (x^7 / 15120)
def μ : Measure ℝ := (volume.restrict (Ioi 0)).withDensity density

theorem integrate (f : ℝ → ℝ) :
    (∫ x, f (energy x) ∂μ) = ∫ x : ℝ in Ioi 0, x^7 / 15120 * f x := by
  have md : Measurable density := by unfold density; fun_prop
  rw [μ,integral_withDensity_eq_integral_toReal_smul md
    (ae_of_all _ (fun _ => ENNReal.ofReal_lt_top))]
  apply setIntegral_congr_fun measurableSet_Ioi
  intro x hx
  have xp : 0 < x := hx
  dsimp only
  rw [smul_eq_mul,density,ENNReal.toReal_ofReal (by positivity),energy,max_eq_left xp.le]

theorem gamma_nat (t : ℝ) (ht : 0 < t) (n : ℕ) :
    (∫ x : ℝ in Ioi 0, x^n * exp (-t * x)) = (1 / t)^(n+1) * (Nat.factorial n : ℝ) := by
  have h := Real.integral_rpow_mul_exp_neg_mul_Ioi (a := (n:ℝ)+1) (by positivity) ht
  rw [add_sub_cancel_right,Gamma_nat_eq_factorial,← Nat.cast_add_one,Real.rpow_natCast] at h
  simpa only [Real.rpow_natCast,neg_mul] using h

theorem mass (t : ℝ) (ht : 0 < t) :
    (∫ x, exp (-t * energy x) ∂μ) = 1/(3*t^8) := by
  rw [integrate (fun z => exp (-t*z))]
  simp_rw [div_mul_eq_mul_div]
  rw [integral_div,gamma_nat t ht]
  norm_num [Nat.factorial]
  ring

theorem first (t : ℝ) (ht : 0 < t) :
    (∫ x, energy x * exp (-t * energy x) ∂μ) = 8/(3*t^9) := by
  rw [integrate (fun z => z*exp (-t*z))]
  have e (x : ℝ) : x^7/15120*(x*exp (-t*x)) = x^8*exp (-t*x)/15120 := by ring
  simp_rw [e]
  rw [integral_div,gamma_nat t ht]
  norm_num [Nat.factorial]
  ring

def law : CurlRay.Spectrum ℝ where
  μ := μ
  E := energy
  positive _ := le_max_right _ _
  finite t ht := by
    by_contra h
    have z := integral_undef h
    rw [mass t ht] at z
    exact (by positivity : (0:ℝ) < 1/(3*t^8)).ne' z
  first t ht := by
    by_contra h
    have z := integral_undef h
    rw [first t ht] at z
    exact (by positivity : (0:ℝ) < 8/(3*t^9)).ne' z

def column (t : ℝ) : Shell where
  a := 0
  b := 0
  c := 0
  A := 3/(16*t^8)
  B := 3/(40*t^8)
  C := 1/(10*t^8)
  pos := by refine ⟨le_rfl,le_rfl,le_rfl,?_,?_,?_⟩ <;> positivity

theorem value (t : ℝ) : (column t).V = 1/(3*t^8) := by
  unfold Shell.V column
  dsimp
  ring

def data : Data ℝ where
  law := law
  u := column
  heat t ht := by
    rw [value,CurlRay.heat,exp_log ht]
    exact (mass t ht).symm
  derivative t ht := by
    rw [CurlRay.moment,exp_log ht]
    change (column t).D = t * ∫ x, energy x * exp (-t * energy x) ∂μ
    rw [first t ht]
    unfold Shell.D column
    dsimp
    field_simp
    ring

theorem common (t : ℝ) (ht : 0 < t) :
    StressControl.model.signal t = (data.u t).H := by
  change t^2 * (1/t^10) = (column t).H
  unfold Shell.H column
  dsimp
  field_simp
  ring

theorem range (i : ℕ) (hi : 7 ≤ i) :
    1/(6*100^4) ≤ Scale.sample data i ∧ Scale.sample data i ≤ 1/(3*50^4) := by
  let k := R i
  let t := Scale.t i
  let u := column t
  have hk : (128:ℝ) ≤ k := (show (128:ℝ) = R 7 by norm_num [R]).le.trans (Scale.R_mono hi)
  have kp : 0 < k := R_pos i
  have tp : 0 < t := Scale.tp i
  have a : u.V = 1/(3*t^8) := value t
  have f : Offset.F u = 12*u.V := by
    unfold u Offset.F Shell.P Shell.Z Shell.V column
    dsimp
    ring
  have h := Offset.bound_pair u kp
  rw [f] at h
  have g : 24 ≤ k^2 := by nlinarith
  have b : u.V / 2 ≤ -FaceEdge.pair u k ∧ -FaceEdge.pair u k ≤ u.V := by
    have j := mul_le_mul_of_nonneg_right g u.bounds.1
    have e : 6*(12*u.V)/k^2 ≤ 12*u.V := (div_le_iff₀ (by positivity)).mpr (by
      linarith only [j,u.bounds.1])
    constructor <;> apply le_of_mul_le_mul_left _ (pow_pos kp 2) <;>
      linarith only [h.1,h.2,e,j,u.bounds.1]
  have e : t^2 = 50*(k^2+3) := Scale.t_sq i
  have lo : 50^4*k^8 ≤ t^8 := by
    rw [show (8 : ℕ) = 2*4 by decide,pow_mul,pow_mul,← mul_pow]
    exact pow_le_pow_left₀ (by positivity) (by linarith) _
  have up : t^8 ≤ 100^4*k^8 := by
    rw [show (8 : ℕ) = 2*4 by decide,pow_mul,pow_mul,← mul_pow]
    exact pow_le_pow_left₀ (by positivity) (by linarith) _
  unfold Scale.sample Offset.corr
  rw [div_one]
  change 1/(6*100^4) ≤ k^8 * (-FaceEdge.pair u k) ∧ k^8 * (-FaceEdge.pair u k) ≤ 1/(3*50^4)
  constructor
  · refine le_trans ?_ (mul_le_mul_of_nonneg_left b.1 (by positivity))
    rw [a]
    field_simp
    linarith
  · refine (mul_le_mul_of_nonneg_left b.2 (by positivity)).trans ?_
    rw [a]
    field_simp
    linarith

theorem obstruction :
    (∀ D : ℕ, 5 ≤ D → Nonempty (Rotation StressControl.model D)) ∧
    (∀ t, 0 < t → StressControl.model.signal t = (data.u t).H) ∧
    (∀ i, 7 ≤ i → 1/(6*100^4) ≤ Scale.sample data i ∧ Scale.sample data i ≤ 1/(3*50^4)) ∧
    ¬ Gap StressControl.model :=
  ⟨StressControl.control.1,common,range,StressControl.gapless⟩

#print axioms data
#print axioms range
#print axioms obstruction
end ObliqueWilson.Control
