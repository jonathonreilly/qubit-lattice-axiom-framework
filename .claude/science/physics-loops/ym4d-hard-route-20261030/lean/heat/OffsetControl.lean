import OffsetBase
import Mathlib.Analysis.Calculus.Deriv.Slope

/-!
Raw baseline and homogeneous controls. The controls use the angular
law at V(t) proportional to t⁻⁸. No charge implementation is asserted.
-/
noncomputable section
open MeasureTheory Real FaceRay FaceEdge Filter Topology
namespace Offset

theorem raw_lower {α ι β : Type*} [MeasurableSpace α] [MeasurableSpace β]
    {p : Data α} {d : ℝ} {l : Filter ι} {f g : ℕ → ι → ℝ}
    (matchPair : Matched p d l f g)
    (hd : 0 < d) (live : Live p) (s : CurlRay.Spectrum β)
    (fheat : ∀ t, 0 < t → F (p.u t) = CurlRay.heat s (log t))
    (mix : ∀ t, 0 < t → 36*(p.u t).B ≤ 4*(p.u t).A+81*(p.u t).C) :
    ∀ᶠ n in atTop, ∀ᶠ i in l, 60*(-f n i) < (n:ℝ)^2*(g n i - f n i) := by
  have h := lower_tail p hd live s fheat mix
  filter_upwards [eventually_gt_atTop 2,
    (tendsto_natCast_atTop_atTop (R := ℝ)).eventually h] with n hn hpos
  obtain ⟨w,lim⟩ := linear matchPair hn ((n:ℝ)^2) 60
  filter_upwards [lim.eventually (lt_mem_nhds (show (0:ℝ) < _ by linarith only [hpos]))] with i hi
  linarith only [pos_of_mul_pos_right hi (sq_nonneg _)]

namespace Control

def val (p z a x : ℝ) := (-1 + ((4*p+2*z)*a^2)*x + ((6*z-3)*a^4)*x^2) /
  (1+3*a^2*x)^6

/-- x=1/n², in units of V(d n). -/
theorem form (u : Shell) {p z a n K : ℝ} (ha : 0 < a) (hn : 0 < n)
    (v : u.V = K/(1+3*a^2*(n⁻¹)^2)^4) (b : u.P = p*u.V) (c : u.Z = z*u.V) :
    pair u (n/a) = K*val p z a ((n⁻¹)^2) := by
  apply mul_left_cancel₀ (show ((n/a)^2+3)^2 ≠ 0 by positivity)
  rw [identity,b,c,v]
  unfold val
  field_simp
  ring

theorem derivative (p z a : ℝ) :
    HasDerivAt (val p z a) ((4*p+2*z+18)*a^2) 0 := by
  have t := hasDerivAt_id' (0:ℝ)
  have num := ((t.const_mul ((4*p+2*z)*a^2)).const_add (-1)).add
    ((t.pow 2).const_mul ((6*z-3)*a^4))
  have den := ((t.const_mul (3*a^2)).const_add 1).pow 6
  have h := num.div den (by simp)
  convert h using 1 <;> first | rfl | (norm_num; ring)

def response (p z x : ℝ) := x⁻¹ * (val p z 2 x - val p z 1 x) / (-val p z 1 x)

theorem limit (p z : ℝ) :
    Tendsto (response p z) (𝓝[≠] 0) (𝓝 (3*(4*p+2*z+18))) := by
  have a := ((derivative p z 2).sub (derivative p z 1)).tendsto_slope_zero
  have b := (derivative p z 1).continuousAt.continuousWithinAt (s := {0}ᶜ)
  have d := a.div b.neg (by simp [val])
  have e : val p z 1 0 = -1 := by simp [val]
  have f : val p z 2 0 = -1 := by simp [val]
  simp only [Pi.neg_apply,Pi.sub_apply,e,f,zero_add, sub_self, sub_zero,smul_eq_mul, neg_neg,div_one] at d
  rw [show 3*(4*p+2*z+18) = (4*p+2*z+18)*2^2 - (4*p+2*z+18)*1^2 by ring]
  exact d

theorem mixture (r : ℝ) :
    Tendsto (response ((1-r)*(13/7)+r) ((1-r)*(1/7)+r)) (𝓝[≠] 0)
      (𝓝 (critical - 36/7*r)) := by
  convert limit ((1-r)*(13/7)+r) ((1-r)*(1/7)+r) using 2
  unfold critical
  ring

#print axioms Offset.raw_lower
#print axioms form
#print axioms derivative
#print axioms limit
#print axioms mixture
end Control
end Offset
