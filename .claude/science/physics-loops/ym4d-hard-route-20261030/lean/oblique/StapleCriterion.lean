import StaplePhysical

/-! Specialize the event criterion to the quadratic boxes
already used in the continuum comparison. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Response Columns Shear Shear.Ward Shear.Ward.Arm
attribute [local instance] Response.countable Response.prob
open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery
variable (L : Mesh)
namespace Binary
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures OneLoopNotation
open StressCharge.Wightman StressCharge.Wightman.Pulse StressCharge.Preparation
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (β Z : ℕ → ℝ) (bp : ∀ n, 0 ≤ β n)

theorem quadratic (n : ℕ) : 2*(step (Circle.mesh β Z bp) n*step (Circle.mesh β Z bp) n) ≤ (Circle.mesh β Z bp).B n+1 := by
  change 2*(Circle.sites n 1 / 2 * (Circle.sites n 1 / 2)) ≤ Circle.units n ^ 2 + 1
  simp only [Circle.sites,one_mul,Nat.floor_natCast]
  have h : 2*(Circle.units n / 2) ≤ Circle.units n := by omega
  rw [← mul_assoc,sq]
  exact le_trans (Nat.mul_le_mul h (Nat.div_le_self _ _)) (Nat.le_succ _)

variable (u : Tables p (Circle.mesh β Z bp) (Circle.localBlock (Circle.mesh β Z bp)))
variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) (unique : T.UniqueVacuum) (b : Beyond T)
variable {net : VacuumNet T} {D : ℕ} {A : ℝ} (S : ShortDistance hE net D)
  (symm : S.Symmetric) (translation : S.Translations) (ha : 0 < A) (turns : S.Turn A)
  (bound : UpperHeat hE (S.op 0) (fun t => (p.u t).H))
  (v : visible (Circle.mesh β Z bp)) {K : ℝ} (k : 1 ≤ K)

include u unique b symm translation ha turns bound v k

theorem spectral (w : tests (Circle.mesh β Z bp) K) : SpectralGap E :=
  Strip.spectral_of_window (Circle.mesh β Z bp) p (Circle.timing β Z bp) u hE unique b S symm translation
    ha turns bound (range_factor k).1 (range_factor k).2
    (fits_of_tests (Circle.mesh β Z bp) k w v (.of_forall (quadratic β Z bp)))

/-- Under the other hypotheses, a gapless theory would require
a pair of binary answers at every sufficiently fine cutoff,
with a strict advantage over every binary answer using the pins. -/
theorem witnesses (low : ¬ SpectralGap E) :
    ∀ᶠ n in atTop, ∃ (J : Slab (side (Circle.mesh β Z bp) n)) (j : ℕ), J.a+step (Circle.mesh β Z bp) n = j ∧ j+step (Circle.mesh β Z bp) n = J.b ∧
      ∃ R : Finset ℕ, R.card ≤ 2 ∧ (∀ i ∈ R, i ≤ J.a ∨ J.b ≤ i) ∧
        ∃ x y : Obs G (side (Circle.mesh β Z bp) n), (Strip.edges J R).reads x ∧
          (Strip.planes (side (Circle.mesh β Z bp) n) (insert j R)).reads y ∧ ∃ i : ℕ,
            ∀ z : Obs G (side (Circle.mesh β Z bp) n), (Strip.planes (side (Circle.mesh β Z bp) n) R).reads z →
              K * err (β n) (flag x i) (flag y i) < err (β n) (flag x i) (flag z i) := by
  have a : ¬ tests (Circle.mesh β Z bp) K := fun w =>
    low (spectral p β Z bp u hE unique b S symm translation ha turns bound v k w)
  rw [tests,not_frequently] at a
  filter_upwards [a] with n h
  unfold Decisions at h
  push Not at h
  exact h

#print axioms quadratic
#print axioms spectral
#print axioms witnesses
end Binary
end ObliqueWilson.Time.Staple
