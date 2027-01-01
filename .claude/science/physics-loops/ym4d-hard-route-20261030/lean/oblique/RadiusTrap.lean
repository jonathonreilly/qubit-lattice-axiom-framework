import RadiusTwin

/-! Bound an entire measured trapezoid by the values of
the reflected two-slice block at enclosing heights. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Averages
open Drift

open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery Shear.Ward.Arm Shear.Ward.Arm.Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (L : Mesh)


variable {n a m i j : ℕ}

theorem decreasing (lo : 5 ≤ i) (le : i ≤ j) (fit : 2*j+2 ≤ L.B n+1) :
    sample L n j ≤ sample L n i := by
  have v : (twin L).f n ∘ Fin.rev = (twin L).f n := rfl
  have d : (twin L).depth n = 2 := rfl
  exact div_le_div_of_nonneg_right (falling L (twin L) v lo le (by omega)) (by norm_num)

theorem bracket (low : 5 ≤ i) (left : i ≤ a) (pos : 0 < m) (right : a+m ≤ j)
    (fit : 2*j+2 ≤ L.B n+1) :
    sample L n j ≤ trapezoid L n a m ∧ trapezoid L n a m ≤ sample L n i := by
  have h : (0:ℝ) < m := by exact_mod_cast pos
  rw [formula,le_div_iff₀ h,div_le_iff₀ h,mul_comm (sample _ _ j),mul_comm (sample _ _ i)]
  have e (x : ℝ) : (m:ℝ) * x = ∑ _ ∈ range m, x := by simp
  rw [e,e]
  constructor
  · apply sum_le_sum
    intro k h
    rw [mem_range] at h
    exact decreasing L (by omega) (by omega) fit
  · apply sum_le_sum
    intro k h
    rw [mem_range] at h
    exact decreasing L low (by omega) (by omega)

theorem continuous {t : ℝ} (ht : 0 < t) :
    ContinuousAt (fun x => (p.u x).V) t := by
  have g : ConvexOn ℝ (Set.Ioi 0) (fun x => (p.u x).V) := by
    refine ⟨convex_Ioi _,?_⟩
    intro x hx y hy a b ha hb h
    let z := a*x+b*y
    have hz : 0 < z := (convex_Ioi (𝕜:=ℝ) 0) hx hy ha hb h
    have m := FaceRay.support p (a:=0) hx hz
    have n := FaceRay.support p (a:=0) hy hz
    simp only [Real.exp_zero,one_mul,sub_zero] at m n
    change (p.u z).V ≤ a * (p.u x).V + b * (p.u y).V
    have r : a*(z-x)+b*(z-y) = 0 := by
      rw [mul_sub,mul_sub,sub_add_sub_comm,← add_mul,h,one_mul]
      exact sub_self _
    linarith only [mul_le_mul_of_nonneg_left m ha,mul_le_mul_of_nonneg_left n hb,
      congrArg (fun u => u * CurlRay.moment p.law (Real.log z)) r,
      congrArg (fun u => u * (p.u z).V) h]
  exact (g.continuousOn isOpen_Ioi).continuousAt (lt_mem_nhds ht)

#print axioms decreasing
#print axioms bracket
#print axioms continuous
end Averages
end ObliqueWilson.Time.Staple.Radius
