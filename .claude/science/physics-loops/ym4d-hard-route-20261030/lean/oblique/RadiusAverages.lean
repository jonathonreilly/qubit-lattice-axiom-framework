import RadiusInterval

/-! Physical conclusion from consecutive raw Wilson lags.
Only averages near unit time need to be compared with the
continuum. The late condition uses two finite lattice sums. -/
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


open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures OneLoopNotation
open StressCharge.Wightman StressCharge.Wightman.Pulse StressCharge.Preparation

variable (g : Local p L)
variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) (unique : T.UniqueVacuum) (b : Beyond T)
variable {net : VacuumNet T} {D : ℕ} {A : ℝ} (S : ShortDistance hE net D)
  (symm : S.Symmetric) (translation : S.Translations) (ha : 0 < A) (turns : S.Turn A)
  (bound : UpperHeat hE (S.op 0) (fun t => (p.u t).H))

include g unique b symm translation ha turns bound

theorem spectral {r : ℕ} (hr : 1 ≤ r) (hd : r ≤ D+6) (h : Pass L r) : SpectralGap E :=
  Drift.physical p L (twin L) (rev L) (Averages.thin p L g)
    hE unique b S symm translation ha turns bound hr hd (sufficient L hr h)

theorem equivalence {r : ℕ} (hr : 1 ≤ r) (hd : r ≤ D+6)
    (support : ∀ᵐ z ∂p.law.μ, p.law.E z ∈ energies hE) :
    SpectralGap E ↔ Pass L r := by
  refine ⟨?_,spectral p L g hE unique b S symm translation ha turns bound hr hd⟩
  rintro ⟨⟨δ,hδ,e⟩,_⟩
  exact necessary p L g
    (fun _ h => positive_signal p hE unique b S symm translation ha turns bound h)
    hδ (support.mono fun _ hz => (clear_iff hE δ).mp e _ hz) r

#print axioms spectral
#print axioms equivalence
end Averages
end ObliqueWilson.Time.Staple.Radius
