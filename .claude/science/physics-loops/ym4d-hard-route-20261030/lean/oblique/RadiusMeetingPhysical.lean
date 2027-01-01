import RadiusMeetingAxis

/-! Conditional physical transfer. One sparse upper comparison suffices. The converse uses both comparisons and physical support of the measured law. -/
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


theorem spectrum_of_measured {m : ℝ} (mp : 0 < m) (e : FaceEdge.Edge p m) :
    SpectralGap E := by
  obtain ⟨F,k,a,i,l,c⟩ := (Reserve.enlarge S).averaged unique symm bound
  have k₀ : S.Averaged F := k
  let Q := thermal hE a i
  obtain ⟨J⟩ := Reserve.rotation k₀ translation Q unique b a l ha turns
    (by unfold Wightman.order; omega)
  exact sampled_gap k₀ translation Q unique b
    (from_measured p J (by omega) c mp e)

variable {u : ℝ → ℝ}

theorem physical (link : ∃ A : ℝ, 0 < A ∧ ∃ᶠ t : ℝ in atTop, (p.u t).V ≤ A * u t)
    {m : ℝ} (mp : 0 < m) (d : Decay u m) : SpectralGap E :=
  spectrum_of_measured p hE unique b S symm translation ha turns bound mp (measured p link d)

theorem spectral_iff {φ : ℕ → ℕ} (inc : StrictMono φ) (lim : realizes L φ u)
    (link : compares p u) (support : ∀ᵐ z ∂p.law.μ, p.law.E z ∈ energies hE) :
    SpectralGap E ↔ ∃ m, 0 < m ∧ Decay u m := by
  constructor
  · rintro ⟨⟨δ,hδ,e⟩,_⟩
    refine ⟨δ,hδ,(exact_rate L p inc lim
      (fun _ h => positive_signal p hE unique b S symm translation ha turns bound h) link).mp ?_⟩
    exact no_atom p (support.mono fun _ hz => (clear_iff hE δ).mp e _ hz)
  rintro ⟨m,a,d⟩
  exact physical p hE unique b S symm translation ha turns bound link.1 a d

#print axioms spectrum_of_measured
#print axioms physical
#print axioms spectral_iff
end Channel
end ObliqueWilson.Time.Staple.Radius
