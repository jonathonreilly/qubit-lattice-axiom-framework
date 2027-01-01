import RadiusPassage

/-! Conditional physical gap criterion with thinning and
arbitrary clock drift. The converse additionally needs support
of the measured energy in the physical spectrum. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Drift

open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery Shear.Ward.Arm Shear.Ward.Arm.Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (L : Mesh) (X : Block L)


open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures OneLoopNotation
open StressCharge.Wightman StressCharge.Wightman.Pulse StressCharge.Preparation

variable (rev : Recovery.Symmetric L X) (g : Thin p L X)
variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) (unique : T.UniqueVacuum) (b : Beyond T)
variable {net : VacuumNet T} {D : ℕ} {A : ℝ} (S : ShortDistance hE net D)
  (symm : S.Symmetric) (translation : S.Translations) (ha : 0 < A) (turns : S.Turn A)
  (bound : UpperHeat hE (S.op 0) (fun t => (p.u t).H))

include rev g unique b symm translation ha turns bound

theorem physical {r : ℕ} (hr : 1 ≤ r) (hd : r ≤ D+6)
    (h : Occasional L X r) : SpectralGap E := by
  have live := positive_signal p hE unique b S symm translation ha turns bound one_pos
  obtain ⟨F,k,a,i,l,c⟩ := (Reserve.enlarge S).averaged unique symm bound
  have k₀ : S.Averaged F := k
  let Q := thermal hE a i
  obtain ⟨J⟩ := Reserve.rotation k₀ translation Q unique b a l ha turns
    (by unfold Wightman.order; omega)
  exact sampled_gap k₀ translation Q unique b
    (axis p L X rev g live J hr (by omega) c h)

theorem iff_sparse {r : ℕ} (hr : 1 ≤ r) (hd : r ≤ D+6)
    (support : ∀ᵐ z ∂p.law.μ, p.law.E z ∈ energies hE) :
    SpectralGap E ↔ Occasional L X r := by
  refine ⟨?_,physical p L X rev g hE unique b S symm translation ha turns bound hr hd⟩
  rintro ⟨⟨δ,hδ,e⟩,_⟩
  have live := positive_signal p hE unique b S symm translation ha turns bound one_pos
  exact relax L X r (cool p L X rev g live hδ
    (support.mono fun _ hz => (clear_iff hE δ).mp e _ hz))

theorem one (h : OneLag L X) : SpectralGap E :=
  physical p L X rev g hE unique b S symm translation ha turns bound
    (r:=1) le_rfl (by omega) (relax L X 1 h)

#print axioms physical
#print axioms iff_sparse
#print axioms one
end Drift
end ObliqueWilson.Time.Staple.Radius
