import ArmCompressed

/-! A sufficient test with a single Wilson prediction. The
only comparison of lattice and continuum readings needed is
one upper error bound for the same filtered source. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
namespace Arm

open Smear Probe Probe.LocalTime StressCharge Filter Topology
open Probe.LocalTime.Recovery
namespace Distant.Single.Packet
open Real Polynomial
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)

open Wave Response Columns Information
attribute [local instance] Response.countable Response.prob

variable (L : Mesh) (X : Block L)


def loss (n j k : ℕ) (v : Site (side L n) → Obs G (side L n)) :=
  Q (L.β n) (field L X n j k - ∑ x, v x)

variable {n j : ℕ} (h : Room L X n j)

theorem best (k : ℕ) {M : ℝ} :
    form j k (table L X n j) ≤ M ↔
    ∃ v, Centered (L.β n) (mask L X h) v ∧ loss L X n j k v ≤ M := by
  rw [gram L X h]
  constructor
  · intro a
    obtain ⟨v,c,e⟩ := decompose (L.β n) (mask L X h) (field L X n j k)
    exact ⟨v,c,by rwa [loss,e]⟩
  rintro ⟨v,c,d⟩
  let f := field L X n j k
  let D := mask L X h
  let g := D.given ct (L.β n) f
  have a : Bracket (L.β n) D f (2 * bil (L.β n) g f - Q (L.β n) g)
      (loss L X n j k v) := ⟨v,g,c,project_kept _ _ _ _ _,rfl,rfl⟩
  exact (Arm.bounds _ _ a).2.trans d

def Check (P : ℕ) (B C : ℝ) (s : ℕ) : Prop :=
  ∃ (i r j n : ℕ) (h : Room L X n j) (ε : ℝ)
    (v : Site (side L n) → Obs G (side L n)),
    2*extra i ≤ 2^j ∧ 0 < (p.u 1).V ∧ 0 < lag L X n 1 ∧ 0 < ε ∧
    ε ≤ Recovery.scale p L X n * form j (extra i) (table L X n j) ∧
    value p j (extra i) ≤ Recovery.scale p L X n * form j (extra i) (table L X n j) + ε ∧
    Centered (L.β n) (mask L X h) v ∧
    Pass P B C r i s (p.u 1).V (Recovery.scale p L X n * loss L X n j (extra i) v + ε)

theorem valid {P s : ℕ} {B C : ℝ} (witness : Check p L X P B C s) :
    ∃ r i, Pass P B C r i s (p.u 1).V (p.u (R i)).V := by
  obtain ⟨i,r,j,n,a,ε,v,fit,u,t,_,_,m,c,y⟩ := witness
  have g : 0 ≤ Recovery.scale p L X n := (div_pos u t).le
  have b := (best L X a (extra i)).mpr ⟨v,c,le_rfl⟩
  have z := (bounds p fit).1
  rw [offset] at z
  exact ⟨r,i,reduce y le_rfl ((z.trans m).trans
    (add_le_add_left (mul_le_mul_of_nonneg_left b g) ε))⟩

#print axioms best
#print axioms valid
end Distant.Single.Packet
end Arm
end ObliqueWilson.Time.Shear.Ward
