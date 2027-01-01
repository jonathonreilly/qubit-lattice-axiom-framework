import ArmShortTicks

/-! Short-distance growth on the actual lattice follows from
matching the short tables, without matching at those earlier times. -/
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

variable (L : Mesh) (X : Block L)
  (timing : Probe.LocalTime.Aligned L) (u : Tables p L X)

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) (unique : T.UniqueVacuum) (b : Beyond T)
variable {net : VacuumNet T} {D : ℕ} {A : ℝ} (S : ShortDistance hE net D)
  (symm : S.Symmetric) (translation : S.Translations) (ha : 0 < A) (turns : S.Turn A)
  (bound : UpperHeat hE (S.op 0) (fun t => (p.u t).H))

include timing u unique b symm translation ha turns bound

theorem mandatory :
    ∃ c : ℝ, 0 < c ∧ ∃ᶠ k in atTop, ∀ᶠ n in atTop,
      c * lag L X n 1 < Probe.LocalTime.tick k ^ 8 * Earlier.early L X n k := by
  obtain ⟨d,hd,m⟩ := ultraviolet p hE unique b S symm translation ha turns bound
  have live := positive_signal p hE unique b S symm translation ha turns bound one_pos
  let c := d / 64^8 / (p.u 1).V
  refine ⟨c,by unfold c; positivity,?_⟩
  refine ((Earlier.discretize p hd m).and_eventually (Earlier.earlier p L X u timing)).mono ?_
  rintro k ⟨e,h⟩
  have r := pow_pos (Earlier.tick_pos k) 8
  have t : c / Probe.LocalTime.tick k^8 * (p.u 1).V < (p.u (Probe.LocalTime.tick k)).V := by
    rw [div_mul_eq_mul_div,div_lt_iff₀ r,mul_comm _ (Probe.LocalTime.tick _^8)]
    unfold c
    rwa [div_mul_cancel₀ _ live.ne']
  filter_upwards [h _ t] with n hn
  rwa [div_mul_eq_mul_div,div_lt_iff₀ r,mul_comm _ (Probe.LocalTime.tick _^8)] at hn

#print axioms mandatory
end Distant
end Arm
end ObliqueWilson.Time.Shear.Ward
