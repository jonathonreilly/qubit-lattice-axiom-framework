import RecoveryPrimitive
import RecoverySpectrum
import WilsonControl

/-! An exact measure for both massive columns of the gapless
numerical example. It is supported at scaled energy one. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial
namespace Recovery

namespace Example
open ShellMass

theorem left_value {t : ℝ} (ht : 0 < t) :
    (∫ z, ShellMass.mixed t z ∂ν) = 3/(40*t^4) := by
  have m : Measurable (ShellMass.mixed t) := by
    unfold ShellMass.mixed ShellMass.q ShellMass.cube
    fun_prop
  have nn (z : Coord) : 0 ≤ ShellMass.mixed t z := by
    refine mul_nonneg (sq_nonneg _) ?_
    unfold ShellMass.cube
    rcases le_total (ShellMass.q t z) 0 with h|h
    · rw [Real.sqrt_eq_zero_of_nonpos h,mul_zero]
    exact mul_nonneg h (sqrt_nonneg _)
  rw [evaluate ht (-4/(35*t^4)) (-6/(35*t^2)) (2/7) _ m nn]
  · ring
  intro s hs
  simp only [ShellMass.mixed,ray,ShellMass.q,ShellMass.cube,sq_sqrt hs.le,one_pow,kernel]
  field_simp
  ring

theorem right_value {t : ℝ} (ht : 0 < t) :
    (∫ z, ShellMass.pure t z ∂ν) = 1/(10*t^6) := by
  have m : Measurable (ShellMass.pure t) := by
    unfold ShellMass.pure ShellMass.q
    fun_prop
  rw [evaluate ht (-16/(105*t^6)) (-8/(35*t^4)) (-2/(7*t^2)) _ m (pure_nn _)]
  · ring
  intro s hs
  have e : (√s)^4 = s^2 := by rw [show 4 = 2*2 from rfl,pow_mul,sq_sqrt hs.le]
  simp only [ShellMass.pure,ray,ShellMass.q,e,sq_sqrt hs.le,one_pow,kernel]
  field_simp
  ring

def tensor : Columns (fun t => (Control.data.u t).B) (fun t => (Control.data.u t).C) where
  μ := ν
  first t ht := by
    by_contra h
    exact (show (0:ℝ) < 3/(40*t^4) by positivity).ne' ((left_value ht).symm.trans (integral_undef h))
  second t ht := by
    by_contra h
    exact (show (0:ℝ) < 1/(10*t^6) by positivity).ne' ((right_value ht).symm.trans (integral_undef h))
  left t ht := by
    rw [left_value ht]
    change 3/(40*t^4) = t^4*(3/(40*t^8))
    field_simp
  right t ht := by
    rw [right_value ht]
    change 1/(10*t^6) = t^2*(1/(10*t^8))
    field_simp

def scalar : Columns (fun t => (Control.data.u t).b) (fun t => (Control.data.u t).c) where
  μ := 0
  first _ _ := integrable_zero_measure
  second _ _ := integrable_zero_measure
  left _ _ := by simp [Control.data,Control.column]
  right _ _ := by simp [Control.data,Control.column]

#print axioms left_value
#print axioms right_value
#print axioms tensor
#print axioms scalar
end Example
end Recovery
end ObliqueWilson.Time.Shear.Probe.LocalTime
