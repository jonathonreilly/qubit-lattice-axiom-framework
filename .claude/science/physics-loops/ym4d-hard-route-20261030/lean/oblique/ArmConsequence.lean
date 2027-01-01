import ArmCharges

/-! A conditional spectral criterion from prediction gains.
The uniform bare cap below alone gives no weighted decay. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

theorem cap_gain {B : ℕ} (per : N = 2*B) (bp : 0 ≤ β)
    (L : Slab N) (d s : ℕ) (j : Fin 3) (i : Fin 4) (b : i = 1 ∨ i = 3) :
    0 ≤ gain β L d s (atPatch β j i N) ∧
      gain β L d s (atPatch β j i N) ≤ 1036802 := by
  constructor
  · rw [gain_eq]; exact nonneg _ _
  have e : Q β (atPatch β j i N) = Q β (corrected β j i N) := Columns.invariant β _ _ _
  have k := two_sides β (d:=d) L s (atPatch β j i N)
  have t := nonneg β ((Patch.patch N s).given ct β (atPatch β j i N))
  linarith only [k,t,e,Ward.cost β per j i b bp]

open Smear Probe Probe.LocalTime StressCharge Filter
open Probe.LocalTime.Recovery
variable (L : Mesh)
open Topology
variable (q : ℕ → ℕ) (w : Wide L q) (bp : ∀ᶠ n in atTop, 1 ≤ L.β n)
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures OneLoopNotation
open StressCharge.Wightman StressCharge.Wightman.Pulse StressCharge.Preparation

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (timing : Probe.LocalTime.Aligned L) (u : PlaneTables L q p)

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) (unique : T.UniqueVacuum) (b : Beyond T)
variable {net : VacuumNet T} {D : ℕ} {A : ℝ} (S : ShortDistance hE net D)
  (symm : S.Symmetric) (translation : S.Translations) (ha : 0 < A) (turns : S.Turn A)
  (bound : UpperHeat hE (S.op 0) (fun t => (p.u t).H)) (hd : 6 ≤ D)

include w bp timing u unique b symm translation ha turns bound hd in
theorem spectral_of_gain (r : Radial p) (h : GainMean L q) : SpectralGap E := by
  rcases (p.u 1).bounds.1.eq_or_lt with z|live
  · obtain ⟨F,k,a,i,l,c⟩ := S.averaged unique symm bound
    let Q := thermal hE a i
    obtain ⟨J⟩ := sampled_rotation k translation Q unique b a l ha turns
    apply sampled_gap k translation Q unique b
    by_contra low
    obtain ⟨m,t⟩ := (linear p J hd r c low).exists
    have v := tol_pos J
    exact t.not_ge ((silent p z.symm m).trans (by positivity))
  exact spectral_of_spatial L q w bp p timing u hE unique b S symm translation ha
    turns bound hd r (from_gain L q p u h live)

#print axioms cap_gain
#print axioms spectral_of_gain
end Arm
end ObliqueWilson.Time.Shear.Ward
