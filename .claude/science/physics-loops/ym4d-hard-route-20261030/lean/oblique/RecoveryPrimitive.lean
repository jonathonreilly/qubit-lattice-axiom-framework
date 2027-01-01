import RecoveryKernel

/-! A family of elementary antiderivatives for the critical
scale-invariant column measure. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial
namespace Recovery

namespace Example
open ShellMass

def primitive (t a b c s : ℝ) := (a+b*s+c*s^2) * ShellMass.cube (1-t^2*s)
def kernel (t a b c s : ℝ) :=
  ((b+2*c*s)*(1-t^2*s) - 3/2*t^2*(a+b*s+c*s^2)) * √(1-t^2*s)

theorem primitive_deriv (t a b c s : ℝ) :
    HasDerivAt (primitive t a b c) (kernel t a b c s) s := by
  have i := hasDerivAt_id' s
  have l := ((i.const_mul b).const_add a).fun_add ((i.fun_pow 2).const_mul c)
  have r := (cube_deriv (1-t^2*s)).comp s ((i.const_mul (t^2)).const_sub 1)
  convert l.fun_mul r using 1 <;> try rfl
  simp only [kernel,Function.comp_apply,ShellMass.cube,Nat.cast_ofNat,Nat.reduceSub]
  ring

theorem primitive_limit {t : ℝ} (ht : 0 < t) (a b c : ℝ) :
    Tendsto (primitive t a b c) atTop (𝓝 0) := by
  apply tendsto_const_nhds.congr'
  filter_upwards [eventually_ge_atTop (1/t^2)] with s hs
  have q : 1-t^2*s ≤ 0 := sub_nonpos.mpr (by
    rw [mul_comm]; exact (div_le_iff₀ (sq_pos_of_pos ht)).mp hs)
  simp only [primitive,ShellMass.cube,Real.sqrt_eq_zero_of_nonpos q,mul_zero]

def ray (s : ℝ) : Coord := (√s,1)

def ν : Measure Coord :=
  ENNReal.ofReal (21/32) • Measure.map ray (MeasureTheory.volume.restrict (Set.Ioi 0))

theorem evaluate {t : ℝ} (ht : 0 < t) (a b c : ℝ)
    (f : Coord → ℝ) (m : Measurable f) (nn : ∀ z, 0 ≤ f z)
    (e : ∀ s, 0 < s → f (ray s) = kernel t a b c s) :
    (∫ z, f z ∂ν) = 21/32 * (-a) := by
  have mr : Measurable ray := by unfold ray; fun_prop
  rw [ν,integral_smul_measure,ENNReal.toReal_ofReal (by norm_num),
    smul_eq_mul,integral_map mr.aemeasurable m.aestronglyMeasurable]
  have p : ∀ s ∈ Set.Ioi 0, 0 ≤ kernel t a b c s :=
    fun s hs => (nn _).trans_eq (e s hs)
  have v := integral_Ioi_of_hasDerivAt_of_nonneg'
    (fun s _ => primitive_deriv t a b c s) p (primitive_limit ht a b c)
  rw [setIntegral_congr_fun measurableSet_Ioi (g:=kernel t a b c) (fun s hs => e s hs),v]
  simp [primitive,ShellMass.cube]

#print axioms primitive_deriv
#print axioms primitive_limit
#print axioms evaluate
end Example
end Recovery
end ObliqueWilson.Time.Shear.Probe.LocalTime
