import ArmTolerance

/-! The measured row and its error enter only through finitely
many indices. The error bound is a physical input. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
namespace Arm

open Smear Probe Probe.LocalTime StressCharge Filter Topology
open Probe.LocalTime.Recovery
namespace Distant.Single
open Real Polynomial
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)


def Test (P : ℕ) (B C : ℝ) (s j : ℕ) (f : ℕ → ℝ) (ε : ℝ) : Prop :=
  close j (data (still p) origin j) f ε ∧
    ∃ r i, extra i ≤ 2^j ∧ Pass P B C r i s (f 0 + ε)
      (forecast j (extra i) f + weight j (extra i) * ε)

def Witness (L : Mesh) (X : Block L) (P : ℕ) (B C : ℝ) (s : ℕ) : Prop :=
  ∃ (j n : ℕ) (w ε : ℝ), 0 ≤ w ∧ Test p P B C s j (fun i => w * table L X n j i) ε

theorem low_zero {A : Axis} {P s j : ℕ} (J : Rotation A P)
    (upper : ∀ t, 0 < t → A.signal t ≤ (p.u t).H)
    {f : ℕ → ℝ} {ε : ℝ} (h : Test p P J.B J.C s j f ε) : A.N (edge s) = 0 := by
  obtain ⟨a,r,i,b,c⟩ := h
  obtain ⟨u,v⟩ := certified p b a
  exact clear p J upper c u v

#print axioms low_zero
end Distant.Single
end Arm
end ObliqueWilson.Time.Shear.Ward
