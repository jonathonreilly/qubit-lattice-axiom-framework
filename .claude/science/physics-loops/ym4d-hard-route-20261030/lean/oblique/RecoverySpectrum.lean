import RecoveryAdjacent
import PrepareAxis

/-! Conditional spectral consequence for the given translation
measure. The finite test uses G(2^j) and G(2^(j+1)) for the
same block, with the reference G(1). -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial
namespace Recovery

open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures OneLoopNotation
open StressCharge.Wightman StressCharge.Wightman.Pulse StressCharge.Preparation
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) (unique : T.UniqueVacuum) (b : Beyond T)
variable {N : VacuumNet T} {D : ℕ} {A : ℝ} (S : ShortDistance hE N D)
  (sym : S.Symmetric) (translation : S.Translations) (ha : 0 < A) (turns : S.Turn A)
  (bound : UpperHeat hE (S.op 0) (fun t => (p.u t).H)) (hd : 6 ≤ D)

include unique b sym translation ha turns bound hd
theorem spectral_of_flat (r : Radial p) (h : Flat p) : SpectralGap E := by
  obtain ⟨F,k,a,i,l,c⟩ := S.averaged unique sym bound
  let Q := thermal hE a i
  obtain ⟨J⟩ := sampled_rotation k translation Q unique b a l ha turns
  exact sampled_gap k translation Q unique b (gap_of_flat p J hd r c h)

variable (L : Mesh) (X : Block L) (g : Tables p L X) (ok : Aligned L)
  (rev : Symmetric L X)

include g ok rev
theorem spectral_of_pairs (r : Radial p) (h : PairDips L X) : SpectralGap E :=
  spectral_of_flat p hE unique b S sym translation ha turns bound hd r
    (flat_of_pairs p L X g ok rev h)

theorem spectral_of_adjacent
    (scalar : ShellMass.Columns (fun t => (p.u t).b) (fun t => (p.u t).c))
    (tensor : ShellMass.Columns (fun t => (p.u t).B) (fun t => (p.u t).C))
    (h : Adjacent L X) : SpectralGap E := by
  obtain ⟨r,d⟩ := from_shells p scalar tensor
  exact spectral_of_flat p hE unique b S sym translation ha turns bound hd r
    (flat_of_adjacent p L X d g ok rev h)

#print axioms spectral_of_flat
#print axioms spectral_of_pairs
#print axioms spectral_of_adjacent
end Recovery
end ObliqueWilson.Time.Shear.Probe.LocalTime
