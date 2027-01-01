import WilsonShearSingle
import ChargeAxis

/-! The continuum conclusion is an assertion about the physical PVM
provided the continuum and Wilson data are realized together. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures OneLoopNotation
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  {hE : T.IsEnergyMomentumMeasure E} {F : Corners E}
  (q : Thermal hE F) (I : Implements T E F) (unique : T.UniqueVacuum) (b : Beyond T)
variable (L : Mesh) (X : Block L)
variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α} (K : Momentum p) (P : Shape)
variable {D : ℕ} (J : Rotation (axis q I unique b) D) (hd : 6 ≤ D)
variable (curl : ∀ t, 0 < t → t^2 * q.Q t = (p.u t).H)

include hd J curl in
theorem spectral_of_thin (g : Grids K P L X) (align : Aligned L) (h : Thin L X) :
    SpectralGap E :=
  (spectral_iff q I unique b).mp (gap_of_thin L X K P J hd curl g align h)

include hd J curl in
theorem spectral_of_single (g : Grids K P L X) (align : Aligned L) (h : Single L X) :
    SpectralGap E :=
  spectral_of_thin q I unique b L X K P J hd curl g align (thin L X h)

#print axioms spectral_of_thin
#print axioms spectral_of_single
end ObliqueWilson.Time.Shear.Probe.LocalTime
