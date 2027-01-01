import RadiusReturn

/-! Sufficient two-plane rotation tests for the measured law
and the physical spectral statement with the same continuum data. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Spatial
open Response.Screen
variable (p : Face N) (i : Move)

open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery Shear.Ward.Arm Shear.Ward.Arm.Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (L : Mesh)

def Checks (C : ℝ) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ᶠ n in atTop,
    Enough (L.β n) (side L n) (L.B n+1) (Shear.Probe.step L n) C ε

variable {C : ℝ} (nn : 0 ≤ C) (w : Checks L C)
include nn w

theorem tests : Tests L (Sweep.rateAt C) := by
  intro ε ep
  refine ((w ε ep).and_eventually ((room_mul L 3).and (safe L))).mono ?_
  rintro n ⟨v,h,k⟩
  exact Spatial.control _ rfl (by omega) nn v

theorem edge (g : Tables p L (Circle.localBlock L)) (ok : Shear.Probe.LocalTime.Aligned L)
    (live : 0 < (p.u 1).V) : FaceEdge.Edge p (-Real.log (Sweep.rateAt C)) :=
  Radius.edge p L g ok live (Sweep.rate_range nn).1 (Sweep.rate_range nn).2
    (Spatial.tests L nn w)

open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures OneLoopNotation
open StressCharge.Wightman StressCharge.Wightman.Pulse StressCharge.Preparation

variable (timing : Shear.Probe.LocalTime.Aligned L) (u : Tables p L (Circle.localBlock L))
variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) (unique : T.UniqueVacuum) (b : Beyond T)
variable {net : VacuumNet T} {D : ℕ} {A : ℝ} (S : ShortDistance hE net D)
  (symm : S.Symmetric) (translation : S.Translations) (ha : 0 < A) (turns : S.Turn A)
  (bound : UpperHeat hE (S.op 0) (fun t => (p.u t).H))

include timing u unique b symm translation ha turns bound

theorem spectral : SpectralGap E :=
  Radius.spectral p L timing u hE unique b S symm translation ha turns bound
    (Sweep.rate_range nn).1 (Sweep.rate_range nn).2 (Spatial.tests L nn w)

#print axioms tests
#print axioms edge
#print axioms spectral
end Spatial
end ObliqueWilson.Time.Staple.Radius
