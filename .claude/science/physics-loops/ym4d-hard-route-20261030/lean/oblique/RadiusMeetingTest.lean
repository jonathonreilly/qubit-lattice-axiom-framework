import RadiusMeetingPhysical

/-! Finite Wilson tests for the conditional physical gap. The extracted channel need not be unique. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Channel
open Shear.Smear Shear.Probe Shear.Probe.LocalTime Filter Topology
variable (L : Mesh)

open StressCharge Real
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)

open Shear.Probe.LocalTime.Recovery Shear.Ward.Arm Shear.Ward.Arm.Distant
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures OneLoopNotation
open StressCharge.Wightman StressCharge.Wightman.Pulse StressCharge.Preparation

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) (unique : T.UniqueVacuum) (b : Beyond T)
variable {net : VacuumNet T} {D : ℕ} {A : ℝ} (S : ShortDistance hE net D)
  (symm : S.Symmetric) (translation : S.Translations) (ha : 0 < A) (turns : S.Turn A)
  (bound : UpperHeat hE (S.op 0) (fun t => (p.u t).H))

include unique b symm translation ha turns bound


variable (g : Averages.Local p L)
include g

theorem spectral (test : two_checks L) : SpectralGap E := by
  obtain ⟨φ,i,u,l,m,q,d⟩ := (criterion L).mp test
  have v := positive_signal p hE unique b S symm translation ha turns bound one_pos
  exact physical p hE unique b S symm translation ha turns bound
    (from_local L p g v i l).1 q d

theorem equivalence (support : ∀ᵐ z ∂p.law.μ, p.law.E z ∈ energies hE) :
    SpectralGap E ↔ two_checks L := by
  refine ⟨?_,spectral L p hE unique b S symm translation ha turns bound g⟩
  intro gap
  obtain ⟨φ,i,u,l⟩ := extract L
  have v := positive_signal p hE unique b S symm translation ha turns bound one_pos
  have h := (spectral_iff L p hE unique b S symm translation ha turns bound i l
    (from_local L p g v i l) support).mp gap
  exact (criterion L).mpr ⟨φ,i,u,l,h⟩

#print axioms spectral
#print axioms equivalence
end Channel
end ObliqueWilson.Time.Staple.Radius
