import RecoveryColumns
import RecoveryWindow

/-! A scale comparison for the deviation from the sixth power.
The nonnegative rescaled mass-shell integrals supply both the
comparison and the extra radial identity used for the charge. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial
namespace Recovery

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
open ShellMass

def excess (t : ℝ) := (p.u t).D - 6*(p.u t).V

theorem excess_eq (t : ℝ) :
    excess p t = 4*((p.u t).b+(p.u t).c) + 20/3*(p.u t).C := by
  unfold excess FaceRay.Shell.D FaceRay.Shell.V
  ring

def Decays := ∀ t, 0 < t → 4 * excess p (2*t) ≤ excess p t

variable (scalar : Columns (fun t => (p.u t).b) (fun t => (p.u t).c))
  (tensor : Columns (fun t => (p.u t).B) (fun t => (p.u t).C))

include scalar tensor in
theorem from_shells : Radial p ∧ Decays p := by
  refine ⟨fun _ ht => unweighted tensor ht,?_⟩
  intro t ht
  have a := ShellMass.powers scalar ht (show t ≤ 2*t by linarith)
  have b := (ShellMass.powers tensor ht (show t ≤ 2*t by linarith)).2
  have c := (p.u (2*t)).pos.2.1
  have d : 16 * (p.u (2*t)).b ≤ (p.u t).b := by
    apply le_of_mul_le_mul_left _ (show 0 < t^4 by positivity)
    linarith only [a.1]
  rw [excess_eq,excess_eq]
  apply le_of_mul_le_mul_left _ (sq_pos_of_pos ht)
  linarith only [a.2,b,mul_le_mul_of_nonneg_left d (sq_nonneg t),
    mul_nonneg (sq_nonneg t) c]

theorem scaled_deriv {t : ℝ} (ht : 0 < t) :
    HasDerivAt (scaled p) (-(t^5 * excess p t)) t := by
  convert ((hasDerivAt_id' t).fun_pow 6).fun_mul (V_deriv p ht) using 1 <;> try rfl
  simp only [Nat.cast_ofNat,Nat.reduceSub,excess]
  field_simp
  ring

theorem propagate (h : Decays p) (j : ℕ) :
    fall p (j+1) 1 ≤ 64 * fall p j 1 := by
  let f (t : ℝ) := scaled p (2*t) - 16 * scaled p t
  let d (t : ℝ) := -((2*t)^5 * excess p (2*t))*2 - 16 * (-(t^5 * excess p t))
  have a (t : ℝ) (ht : 0 < t) : HasDerivAt f (d t) t := by
    have l := (scaled_deriv p (show 0 < 2*t by positivity)).comp t ((hasDerivAt_id' t).const_mul 2)
    rw [mul_one] at l
    exact l.sub ((scaled_deriv p ht).const_mul 16)
  have r := R_pos j
  have l : R j < 2*R j := by linarith
  obtain ⟨t,ht,e⟩ := exists_hasDerivAt_eq_slope f d l
    (fun t u => (a t (r.trans_le u.1)).continuousAt.continuousWithinAt)
    (fun t u => a t (r.trans u.1))
  have g := r.trans ht.1
  have pos : 0 ≤ d t := by
    unfold d
    linarith only [mul_le_mul_of_nonneg_left (h t g) (pow_nonneg g.le 5)]
  have m : f (R j) ≤ f (2*R j) := sub_nonneg.mp ((mul_nonneg pos (sub_nonneg.mpr l.le)).trans_eq
    ((eq_div_iff (sub_pos.mpr l).ne').mp e))
  unfold f at m
  unfold fall
  rw [R_succ (j+1),R_succ j]
  linarith only [mul_le_mul_of_nonneg_left m (sq_nonneg (R j))]

#print axioms excess_eq
#print axioms from_shells
#print axioms scaled_deriv
#print axioms propagate
end Recovery
end ObliqueWilson.Time.Shear.Probe.LocalTime
