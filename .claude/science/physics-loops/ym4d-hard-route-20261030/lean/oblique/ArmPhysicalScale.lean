import ArmShrink

/-! Necessary normalization and the remaining infrared
condition on the same SU(2) mesh. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

open Smear Probe Probe.LocalTime StressCharge Filter Topology
open Probe.LocalTime.Recovery
namespace Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)

open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures OneLoopNotation
open StressCharge.Wightman StressCharge.Wightman.Pulse StressCharge.Preparation

variable (L : Mesh)
  (timing : Probe.LocalTime.Aligned L) (u : Tables p L (Circle.localBlock L))

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) (unique : T.UniqueVacuum) (b : Beyond T)
variable {net : VacuumNet T} {D : ℕ} {A : ℝ} (S : ShortDistance hE net D)
  (symm : S.Symmetric) (translation : S.Translations) (ha : 0 < A) (turns : S.Turn A)
  (bound : UpperHeat hE (S.op 0) (fun t => (p.u t).H))

include timing u unique b symm translation ha turns bound

omit timing in
theorem reference : ∀ᶠ n in atTop, 0 < lag L (Circle.localBlock L) n 1 := by
  have live := positive_signal p hE unique b S symm translation ha turns bound one_pos
  exact (Recovery.normalize (still p) origin L _ (point_grids p L _ u)
    (by rwa [point_value p one_pos])).1

theorem bare_decay : Tendsto (fun n => bare L n 0 / L.a n) atTop (𝓝 0) :=
  Arm.decay L (reference p L u hE unique b S symm translation ha turns bound)
    (mandatory p L _ timing u hE unique b S symm translation ha turns bound)

theorem normalization {w : ℕ → ℝ} {x : ℝ} (hx : 0 < x)
    (match₁ : Tendsto (fun n => w n * lag L (Circle.localBlock L) n 1) atTop (𝓝 x)) :
    Tendsto (fun n => w n * L.Z n ^ 2 * L.a n) atTop atTop := by
  have z := bare_decay p L timing u hE unique b S symm translation ha turns bound
  have a := reference p L u hE unique b S symm translation ha turns bound
  apply tendsto_atTop.2
  intro C
  have h := z.const_mul C
  rw [mul_zero] at h
  filter_upwards [h.eventually_lt match₁ hx,a] with n d y
  have e : lag L (Circle.localBlock L) n 1 = L.Z n^2 * bare L n 0 := sample_eq L n 0
  rw [e] at d y
  rw [← mul_div_assoc,div_lt_iff₀ (L.pos n)] at d
  exact (lt_of_mul_lt_mul_right (d.trans_eq (by ring)) (pos_of_mul_pos_right y (sq_nonneg _)).le).le

theorem spectral_of_eleven (h : Occasional L (Circle.localBlock L) 11) : SpectralGap E := by
  have v := Reserve.degree_floor S unique b symm translation ha turns bound
  exact spectral_of_sparse_lag p L _ timing u (Circle.reversal L) hE unique b S symm translation
    ha turns bound (by decide) (by omega) h

#print axioms reference
#print axioms bare_decay
#print axioms normalization
#print axioms spectral_of_eleven
end Distant
end Arm
end ObliqueWilson.Time.Shear.Ward
