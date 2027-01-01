import ArmHighVacuum
import ArmImproved

/-! The continuum assumptions preclude a subcritical signal at
all short times. In particular they force a positive reference. -/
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

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) (unique : T.UniqueVacuum) (b : Beyond T)
variable {net : VacuumNet T} {D : ℕ} {A : ℝ} (S : ShortDistance hE net D)
  (symm : S.Symmetric) (translation : S.Translations) (ha : 0 < A) (turns : S.Turn A)
  (bound : UpperHeat hE (S.op 0) (fun t => (p.u t).H))

include unique b symm translation ha turns bound

theorem ultraviolet :
    ∃ c : ℝ, 0 < c ∧ ∃ᶠ v : ℝ in atTop, c*v^8 < (p.u (1/v/2)).V := by
  obtain ⟨c,z,h⟩ := Reserve.high_heat S unique b symm translation ha turns bound
  refine ⟨c/2,by positivity,?_⟩
  refine (h.and_eventually (eventually_gt_atTop 0)).mono fun v t => ?_
  obtain ⟨e,hv⟩ := t
  have u := FaceRay.support (a:=0) p (by positivity : 0 < 1/v/2) (by positivity : 0 < 1/v)
  rw [Real.exp_zero,one_mul,sub_zero,one_mul] at u
  have d := (p.u (1/v)).bounds.2.2.2
  rw [p.derivative _ (by positivity)] at d
  linarith only [e,u,d,(p.u (1/v)).bounds.1]

theorem positive_signal {x : ℝ} (hx : 0 < x) : 0 < (p.u x).V := by
  obtain ⟨c,z,h⟩ := ultraviolet p hE unique b S symm translation ha turns bound
  obtain ⟨v,e,hv⟩ := (h.and_eventually (eventually_gt_atTop 0)).exists
  have nz : p.law.μ ≠ 0 := by
    intro s
    rw [p.heat _ (by positivity),CurlRay.heat,s,integral_zero_measure] at e
    exact e.not_ge (by positivity)
  rw [← zero_value p hx]
  exact M_pos (atZero p) nz hx

#print axioms ultraviolet
#print axioms positive_signal
end Distant
end Arm
end ObliqueWilson.Time.Shear.Ward
