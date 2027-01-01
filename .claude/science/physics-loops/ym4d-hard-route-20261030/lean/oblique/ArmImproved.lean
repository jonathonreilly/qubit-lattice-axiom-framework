import ArmDegreeTest
import ArmReserve

/-! At the original degree D of the rotation input one may take
r = D+6. The operators are unchanged. Only the coefficients
in the intermediate comparison can grow. -/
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
  (timing : Probe.LocalTime.Aligned L) (u : Tables p L X) (rev : Recovery.Symmetric L X)

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) (unique : T.UniqueVacuum) (b : Beyond T)
variable {net : VacuumNet T} {D : ℕ} {A : ℝ} (S : ShortDistance hE net D)
  (symm : S.Symmetric) (translation : S.Translations) (ha : 0 < A) (turns : S.Turn A)
  (bound : UpperHeat hE (S.op 0) (fun t => (p.u t).H)) {r : ℕ} (hr : 1 ≤ r) (hd : r ≤ D+6)

include timing u rev unique b symm translation ha turns bound hr hd

theorem spectral_of_sparse_lag (h : Occasional L X r) : SpectralGap E := by
  obtain ⟨F,k,a,i,l,c⟩ := (Reserve.enlarge S).averaged unique symm bound
  have k₀ : S.Averaged F := k
  let Q := thermal hE a i
  obtain ⟨J⟩ := Reserve.rotation k₀ translation Q unique b a l ha turns (by unfold Wightman.order; omega)
  exact sampled_gap k₀ translation Q unique b
    (gap_of_lag p L X u timing rev J hr (by omega) c h)

theorem gap_iff_sparse_lag (live : 0 < (p.u 1).V)
    (support : ∀ᵐ z ∂p.law.μ, p.law.E z ∈ energies hE) :
    SpectralGap E ↔ Occasional L X r := by
  refine ⟨?_,spectral_of_sparse_lag p L X timing u rev hE unique b S symm translation ha
    turns bound hr hd⟩
  rintro ⟨⟨δ,hδ,e⟩,_⟩
  exact relax L X r (one_of_edge p L X u timing rev live hδ
    (support.mono fun _ hz => (clear_iff hE δ).mp e _ hz))

#print axioms spectral_of_sparse_lag
#print axioms gap_iff_sparse_lag
end Distant
end Arm
end ObliqueWilson.Time.Shear.Ward
