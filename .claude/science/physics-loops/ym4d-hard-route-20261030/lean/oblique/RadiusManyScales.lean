import RadiusStripScales

/-! Conditional obstruction on a positive fraction of
all dyadic intervals. Fix the final scale first, then take
a single box for all tests up to that scale. -/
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


theorem simultaneous (r : ℕ) (g : Local p L)
    (live : ∀ x, 0 < x → 0 < (p.u x).V) (fail : ¬OneLag L (single L)) :
    ∀ᶠ m in atTop, ∀ᶠ n in atTop, r * missed L r m n < m := by
  classical
  have frequent : ∀ᶠ m in atTop, ∀ᶠ n in atTop,
      reading L n 0 < R m^10 * reading L n m := by
    unfold OneLag at fail
    push Not at fail
    simpa only [single_lag,one_mul,reading,Shear.Probe.height,pow_zero] using fail 1
  filter_upwards [frequent] with m u
  have v := (eventually_all_finset (range m)).mpr (fun j _ => good_or_costly p L r j g live)
  filter_upwards [u,v,radial p L g live m] with n a h z
  exact few (reading L n) (fun j => ¬Good L r n j) r m
    (fun j k => (h j (mem_range.mpr k)).1)
    (fun j k => (h j (mem_range.mpr k)).2) z.1.le a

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


theorem many (low : ¬SpectralGap E) (r : ℕ) :
    ∀ᶠ m in atTop, ∀ᶠ n in atTop, r * missed L r m n < m := by
  have live (x : ℝ) (h : 0 < x) := positive_signal p hE unique b S symm translation ha turns bound h
  apply simultaneous p L r g live
  exact fun v => low (Drift.one p L _ (single_rev L) (Drift.thin p L _ (raw_tables p L g))
    hE unique b S symm translation ha turns bound v)

theorem strip_gap (r : ℕ) (test : ∃ᶠ m in atTop, ∃ᶠ n in atTop, m ≤ r * missed L r m n) :
    SpectralGap E := by
  by_contra low
  obtain ⟨m,v,a⟩ := (test.and_eventually (many p L g hE unique b S symm translation ha turns
    bound low r)).exists
  obtain ⟨_,u,w⟩ := (v.and_eventually a).exists
  exact u.not_gt w

#print axioms simultaneous
#print axioms many
#print axioms strip_gap
end Averages
end ObliqueWilson.Time.Staple.Radius
