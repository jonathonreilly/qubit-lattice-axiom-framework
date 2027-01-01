import StapleOrigin

/-! On the quadratic mesh a fixed outward comparison and
logarithmic accumulated loss on the return route suffice,
conditional on the continuum and matching hypotheses below. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Response Columns Shear Shear.Ward Shear.Ward.Arm
attribute [local instance] Response.countable Response.prob
namespace Triple
open Strip
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery
open Shear.Ward.Arm.Distant
variable (L : Mesh)

def Sequence (d : ℕ) (k : ℝ) : Prop :=
  ∃ᶠ n in atTop, 1 ≤ (step L n:ℝ)^d * unitLag L n (step L n) ∧
    Triple.Check (L.β n) (side L n) (L.B n+1) (step L n) d k

theorem tests {d : ℕ} {k : ℝ} (a : Sequence L d k)
    (r : ∀ᶠ n in atTop, 2*(step L n*step L n) ≤ L.B n+1) :
    Tests L d k := by
  refine (a.and_eventually r).mono ?_
  rintro n ⟨⟨p,h⟩,b⟩
  exact ⟨p,all_times _ rfl b h⟩

open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures OneLoopNotation
open StressCharge.Wightman StressCharge.Wightman.Pulse StressCharge.Preparation
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (β Z : ℕ → ℝ) (bp : ∀ n, 0 ≤ β n)
variable (u : Tables p (Circle.mesh β Z bp) (Circle.localBlock (Circle.mesh β Z bp)))
variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) (unique : T.UniqueVacuum) (b : Beyond T)
variable {net : VacuumNet T} {D : ℕ} {A : ℝ} (S : ShortDistance hE net D)
  (symm : S.Symmetric) (translation : S.Translations) (ha : 0 < A) (turns : S.Turn A)
  (bound : UpperHeat hE (S.op 0) (fun t => (p.u t).H))

include u unique b symm translation ha turns bound

theorem spectral {d : ℕ} {k : ℝ} (hp : 1 ≤ k) (h : Sequence (Circle.mesh β Z bp) d k) :
    SpectralGap E := by
  have r : ∀ᶠ n in atTop, 2*(step (Circle.mesh β Z bp) n * step (Circle.mesh β Z bp) n) ≤
      (Circle.mesh β Z bp).B n+1 := .of_forall (Binary.quadratic β Z bp)
  exact spectral_of_eleven p _ (Circle.timing β Z bp) u hE unique b S symm translation
    ha turns bound (relax _ _ 11 (Triple.dyadic _ hp (tests _ h r) r))

#print axioms tests
#print axioms spectral

end Triple
end ObliqueWilson.Time.Staple
