import RadiusScarcity

/-! The number of exceptions is at most logarithmic under
polynomial visibility. The interval count m is free. In
particular the argument also works for short return arcs. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Spatial
open Response.Screen
open Sweep

open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery Shear.Ward.Arm Shear.Ward.Arm.Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (L : Mesh)

variable {C η u : ℝ} {s d k : ℕ}

theorem logs (nn : 0 ≤ C) (ep : 0 < η) (sp : 4 ≤ s)
    (vis : 1 ≤ (s:ℝ)^d * u) (bound : η*u ≤ 4 * rateAt C^k) :
    (k:ℝ) * (-Real.log (rateAt C)) ≤ Real.log (4/η) + d * Real.log s := by
  have z : 0 < s := by omega
  have q := (rate_range nn).1
  have e : η ≤ (s:ℝ)^d * (4 * rateAt C^k) := by
    linarith only [mul_le_mul_of_nonneg_left vis ep.le,
      mul_le_mul_of_nonneg_left bound (by positivity : 0 ≤ (s:ℝ)^d)]
  have h := Real.log_le_log ep e
  rw [Real.log_mul (by positivity) (by positivity),
    Real.log_mul (by norm_num) (by positivity),Real.log_pow,Real.log_pow] at h
  rw [Real.log_div (by norm_num) ep.ne']
  linarith only [h]

def Exceptions (C η : ℝ) (d : ℕ) : Prop :=
  ∀ᶠ n in atTop, let s := Shear.Probe.step L n
    ∀ m : ℕ, 2*(m*s) ≤ L.B n+1 →
      ∃ I : Finset ℕ, I ⊆ range m ∧
        (I.card:ℝ) * (-Real.log (rateAt C)) ≤ Real.log (4/η) + d * Real.log s ∧
        ∀ i < m, i ∉ I →
          ∃ f : Obs G (side L n), let b := 3+(L.B n+1+i*s)
            Slow (L.β n) 3 b s C (η*unitLag L n s) f ∧
            Many (L.β n) 3 b s C (η*unitLag L n s) f

theorem exceptions (cp : 0 < C) (ep : 0 < η) (r : Rare L C η) (v : Binary.visible L) :
    ∃ d : ℕ, Exceptions L C η d := by
  classical
  obtain ⟨d,w⟩ := v
  refine ⟨d,?_⟩
  unfold Rare at r
  unfold Exceptions
  filter_upwards [r,w,safe L] with n h vis sp
  dsimp only at h ⊢
  intro m room
  let s := Shear.Probe.step L n
  let I := good (L.β n) (side L n) (L.B n+1) s m C (η*unitLag L n s)
  refine ⟨I,filter_subset _ _,logs cp.le ep sp vis (h m room),?_⟩
  intro i hi no
  have t : stalled (L.β n) (side L n) (L.B n+1) s C (η*unitLag L n s) i :=
    by_contra fun ne => no ((mem_good _).mpr ⟨hi,ne⟩)
  obtain ⟨f,a⟩ := t
  exact ⟨f,a,a.many _ cp sp⟩

#print axioms logs
#print axioms exceptions
end Spatial
end ObliqueWilson.Time.Staple.Radius
