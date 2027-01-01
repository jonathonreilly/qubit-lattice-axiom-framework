import RadiusRareLag

/-! Conditional gap test and the consequence of gaplessness on configurations without any long path of high mean action. No sign condition is imposed on retained pairs. -/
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


theorem from_remaining {r : ℕ} (hr : 1 ≤ r) (hd : r ≤ D+6)
    {Z : Deletions L} (rare : Negligible L Z) (cost : affordable r (remaining L Z)) :
    SpectralGap E := by
  have live := positive_signal p hE unique b S symm translation ha turns bound one_pos
  exact Drift.physical p L (single L) (single_rev L)
    (Drift.thin p L _ (raw_tables p L g))
    hE unique b S symm translation ha turns bound hr hd
    ((kept_iff p L g live rare r).mp cost)

theorem path_equivalence {r : ℕ} (hr : 1 ≤ r) (hd : r ≤ D+6)
    (support : ∀ᵐ z ∂p.law.μ, p.law.E z ∈ energies hE)
    {k : ℕ → ℕ} (size : Visible L k) :
    SpectralGap E ↔ affordable r (remaining L (routeSet L k)) := by
  have live := positive_signal p hE unique b S symm translation ha turns bound one_pos
  rw [kept_iff p L g live (routes_negligible L size)]
  exact Drift.iff_sparse p L (single L) (single_rev L)
    (Drift.thin p L _ (raw_tables p L g))
    hE unique b S symm translation ha turns bound hr hd support

theorem gapless_paths {r : ℕ} (hr : 1 ≤ r) (hd : r ≤ D+6)
    {k : ℕ → ℕ} (size : Visible L k) (low : ¬ SpectralGap E) (C : ℝ) :
    ∀ᶠ j in atTop, ∀ᶠ n in atTop,
      C * remaining L (routeSet L k) n 0 <
        multiplier r j * remaining L (routeSet L k) n j := by
  by_contra bad
  apply low
  refine from_remaining p L g hE unique b S symm translation ha turns bound hr hd
    (routes_negligible L size) ⟨C,?_⟩
  simpa only [Filter.Frequently,not_le,not_not] using bad

#print axioms from_remaining
#print axioms path_equivalence
#print axioms gapless_paths
end Averages
end ObliqueWilson.Time.Staple.Radius
