import RecoveryRadial

/-! Scaled massive shell kernels. Real.sqrt vanishes below zero.
At the threshold the three-halves power is differentiable. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial
namespace Recovery

namespace ShellMass

def cube (x : ℝ) := x * √x

theorem cube_deriv (x : ℝ) : HasDerivAt cube (3/2 * √x) x := by
  rcases lt_trichotomy x 0 with h|rfl|h
  · rw [Real.sqrt_eq_zero_of_nonpos h.le,mul_zero]
    apply (hasDerivAt_const x (0:ℝ)).congr_of_eventuallyEq
    filter_upwards [gt_mem_nhds h] with y hy
    simp [cube,Real.sqrt_eq_zero_of_nonpos hy.le]
  · rw [hasDerivAt_iff_tendsto_slope_zero]
    simp only [sqrt_zero,mul_zero,zero_add,cube,sub_zero,smul_eq_mul]
    have d := continuous_sqrt.tendsto (0:ℝ)
    rw [sqrt_zero] at d
    apply (d.mono_left nhdsWithin_le_nhds).congr'
    filter_upwards [self_mem_nhdsWithin] with y hy
    exact (inv_mul_cancel_left₀ (show y ≠ 0 from hy) _).symm
  have p := sqrt_pos.2 h
  have d := (hasDerivAt_id' x).fun_mul (Real.hasDerivAt_sqrt h.ne')
  convert d using 1 <;> try rfl
  field_simp
  nlinarith only [sq_sqrt h.le]

theorem cube_mono : Monotone cube := by
  intro u v h
  rcases le_total u 0 with a|a
  · simp only [cube,Real.sqrt_eq_zero_of_nonpos a,mul_zero]
    rcases le_total v 0 with b|b
    · rw [Real.sqrt_eq_zero_of_nonpos b,mul_zero]
    exact mul_nonneg b (sqrt_nonneg _)
  exact mul_le_mul h (sqrt_le_sqrt h) (sqrt_nonneg _) (a.trans h)

abbrev Coord := ℝ × ℝ

def q (r : ℝ) (z : Coord) := z.2^2 - r^2*z.1^2
def mixed (r : ℝ) (z : Coord) := z.1^2 * cube (q r z)
def pure (r : ℝ) (z : Coord) := z.1^4 * √(q r z)

theorem mixed_deriv (z : Coord) (r : ℝ) :
    HasDerivAt (fun t => mixed t z) (-3*r * pure r z) r := by
  have d := (((hasDerivAt_id' r).fun_pow 2).mul_const (z.1^2)).const_sub (z.2^2)
  have h := ((cube_deriv (q r z)).comp r d).const_mul (z.1^2)
  convert h using 1 <;> try rfl
  simp only [pure,Nat.cast_ofNat,Nat.reduceSub]
  ring

theorem kernel_anti {r t : ℝ} (hr : 0 < r) (h : r ≤ t) (z : Coord) :
    mixed t z ≤ mixed r z ∧ pure t z ≤ pure r z := by
  have d : q t z ≤ q r z := by unfold q; gcongr
  exact ⟨mul_le_mul_of_nonneg_left (cube_mono d) (sq_nonneg _),
    mul_le_mul_of_nonneg_left (sqrt_le_sqrt d) (by positivity)⟩

#print axioms cube_deriv
#print axioms cube_mono
#print axioms mixed_deriv
#print axioms kernel_anti
end ShellMass
end Recovery
end ObliqueWilson.Time.Shear.Probe.LocalTime
