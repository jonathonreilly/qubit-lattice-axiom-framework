import RadiusLength

/-! Either every remote pin gives a low relative cost on the
near arc or every prefix on the far arc has logarithmic cost.
Both alternatives have a common lower bound on the variance. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace CloverPath
open Sweep

variable {B s t : ℕ} {δ ε : ℝ}

def Fork (N : ℕ) [NeZero N] (B s t : ℕ) (ε δ : ℝ) : Prop :=
  (∀ y, 2*(t+s) ≤ y → y ≤ B+t →
    (∀ i ≤ s, δ < excessL β N t y i) ∧
      ∑ i ∈ range s, rateL β N t y i < 4*ε) ∨
    Far β N B (t+s) δ

theorem fork (per : N = 2*B) (pos : 0 < ε) (small : ε ≤ 1/8)
    (h : Flat β N B s t (1-ε) δ) :
    Fork β N B s t ε (ε*δ) := by
  rcases le_or_gt (signal β N (t+s) - pinQ β N (t+s)) (ε * signal β N t) with a|b
  · exact .inl fun _ l u => left_sum β per h.lo h.room (mul_pos pos h.reference)
      (near β per pos small h a) l u
  exact .inr (far β per pos h b)

open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery Shear.Ward.Arm Shear.Ward.Arm.Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (L : Mesh)

def branching (ε : ℝ) (j n : ℕ) :=
  let δ := ε * floorAt L n j
  0 < δ ∧ Fork (L.β n) (side L n) (L.B n+1) (Shear.Probe.step L n) (start L n j) ε δ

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

theorem obstruction (low : ¬ SpectralGap E) (pos : 0 < ε) (small : ε ≤ 1/8) :
    ∀ᶠ j in atTop, ∀ᶠ n in atTop, branching L ε j n := by
  have live (x : ℝ) (hx : 0 < x) := positive_signal p hE unique b S symm translation ha turns bound hx
  have fail : ¬ OneLag L (Circle.localBlock L) := fun h => low
    (spectral_of_eleven p L timing u hE unique b S symm translation ha turns bound
      (relax _ _ 11 h))
  exact (plateau p L u timing live (show 0 < 1-ε by linarith) (by linarith) fail).mono
    fun _ k => k.mono fun _ h => ⟨mul_pos pos h.reference,fork _ rfl pos small h⟩

#print axioms fork
#print axioms obstruction
end CloverPath
end ObliqueWilson.Time.Staple.Radius
