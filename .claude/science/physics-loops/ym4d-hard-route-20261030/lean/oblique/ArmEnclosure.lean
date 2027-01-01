import ArmDual
import ArmSample

/-! One pair of walls for the entire list. Every entry is
a squared prediction with the same field normalization. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

open Smear Probe Probe.LocalTime StressCharge Filter
open Probe.LocalTime.Recovery
variable (L : Mesh)

def placedStress (n j : ℕ) : Obs G (side L n) :=
  L.Z n • tr (Time.point 5) (slide 2 (height L n j : ZMod (side L n))
    (stress (L.β n) (side L n)))

def readings (n j : ℕ) := lag L (Circle.localBlock L) n (2^j)

def Ready (m n : ℕ) := 4 ≤ step L n ∧ ∀ j ≤ m, 4 * height L n j ≤ L.B n + 1

def Enclosure (m n : ℕ) (a b : ℕ → ℝ) : Prop :=
  ∃ A : Slab (side L n), A.a = 5 ∧ A.opposed ∧
    ∀ j ≤ m, Bracket (L.β n) (Information.both A) (placedStress L n j) (a j) (b j)

variable {m n : ℕ} (h : Ready L m n)
include h

theorem predict (A : Slab (side L n)) (l : A.a = 5) (op : A.opposed)
    {j : ℕ} (e : j ≤ m) :
    Q (L.β n) ((Information.both A).given ct (L.β n) (placedStress L n j)) =
      readings L n j := by
  have p : 4 ≤ height L n j := h.1.trans (Nat.le_mul_of_pos_left _ (by positivity))
  have u := h.2 j e
  rw [placedStress,map_smul,scaleQ,gram_eq _ (B:=L.B n+1) rfl p (by omega)
    (stress_odd _).1 A l op,gram_stress,readings,sample_eq,bare,← two_mul]

theorem sandwich {a b : ℕ → ℝ} (u : Enclosure L m n a b) :
    ∀ j ≤ m, a j ≤ readings L n j ∧ readings L n j ≤ b j := by
  obtain ⟨A,l,op,c⟩ := u
  intro j hj
  rw [← predict L h A l op hj]
  exact bounds _ _ (c j hj)

theorem attained : Enclosure L m n (readings L n) (readings L n) := by
  have r := h.2 0 (Nat.zero_le m)
  have a := h.1
  simp only [Probe.height,pow_zero,one_mul] at r
  let A : Slab (side L n) := ⟨5,5+(L.B n+1),by decide,by omega,by unfold side; omega⟩
  have op : A.opposed := by change 5+(L.B n+1)+(5+(L.B n+1)) = 2*(L.B n+1)+(5+5); omega
  refine ⟨A,rfl,op,?_⟩
  intro j hj
  rw [← predict L h A rfl op hj]
  exact exact_bracket _ _ _

#print axioms predict
#print axioms sandwich
#print axioms attained
end Arm
end ObliqueWilson.Time.Shear.Ward
