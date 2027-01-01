import ArmTen

/-! With positive reference and a lower energy edge for the
measured law, all sufficiently late lags pass any fixed positive
tolerance on sufficiently fine meshes. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

open Smear Probe Probe.LocalTime StressCharge Filter
open Probe.LocalTime.Recovery
namespace Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)

open Topology
variable (L : Mesh) (X : Block L)
variable (g : Tables p L X) (ok : Probe.LocalTime.Aligned L) (rev : Recovery.Symmetric L X)

include g ok rev

theorem small_lags (live : 0 < (p.u 1).V) {δ : ℝ} (hd : 0 < δ)
    (edge : ∀ᵐ z ∂p.law.μ, 0 < p.law.E z → δ ≤ p.law.E z)
    {ε : ℝ} (he : 0 < ε) :
    ∀ᶠ j : ℕ in atTop, ∀ᶠ n in atTop,
      R j^10 * lag L X n (2^j) < ε * lag L X n 1 := by
  have a := (Recovery.normalize (still p) origin L _ (point_grids p L X g)
    (by rwa [point_value p one_pos])).1
  filter_upwards [cooling p hd edge (mul_pos he live)] with j hj
  have t := (Recovery.dyadic p L X g ok rev live j).const_mul (R j^10)
  filter_upwards [t.eventually (gt_mem_nhds hj),a] with n h hn
  unfold Recovery.scale at h
  rw [div_mul_eq_mul_div,← mul_div_assoc,div_lt_iff₀ hn] at h
  apply lt_of_mul_lt_mul_left _ live.le
  linarith only [h]

theorem one_of_edge (live : 0 < (p.u 1).V) {δ : ℝ} (hd : 0 < δ)
    (edge : ∀ᵐ z ∂p.law.μ, 0 < p.law.E z → δ ≤ p.law.E z) : OneLag L X :=
  ⟨1,((small_lags p L X g ok rev live hd edge one_pos).mono fun _ t =>
    (t.mono fun _ h => h.le).frequently).frequently⟩

#print axioms small_lags
#print axioms one_of_edge
end Distant
end Arm
end ObliqueWilson.Time.Shear.Ward
