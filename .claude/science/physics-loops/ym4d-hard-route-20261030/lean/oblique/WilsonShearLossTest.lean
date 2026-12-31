import WilsonShearSqueeze
import WilsonShearEquivalence

/-! A test using only the volume of prediction differences at
one fixed spatial width. The two endpoints use even separations. -/
noncomputable section
open MeasureTheory Real Finset StressCharge
namespace ObliqueWilson.Time.Shear.Smear
variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α}
open Filter Topology Wave.Band.Transverse
variable {A : Axis} {D : ℕ} (P : Rotation A D) (K : Momentum p) (L : Mesh)

def Aligned : Prop :=
  ∀ᶠ j in atTop, ∀ᶠ n in atTop, ∃ a b : ℕ, L.t n (R j) = 2*a ∧
    L.t n (R (j+1)) = 2*b ∧ a ≤ b ∧ b ≤ 2*a

def enough (n j : ℕ) : Prop :=
  ∃ a b : ℕ, L.t n (R j) = 2*a ∧ L.t n (R (j+1)) = 2*b ∧
    4 ≤ a ∧ a ≤ b ∧ b ≤ 2*a ∧ 2*b ≤ L.B n + 1 ∧
    ∃ h : 8 ≤ L.B n + 1, 511 * raw L n j ≤ 256 * L.β n ^ 2 *
      loss (N:=2*(L.B n+1)) (L.β n) (B:=L.B n+1) rfl h (avg _ (2*a)) a b

def LossTest : Prop := ∀ᶠ j in atTop, ∃ᶠ n in atTop, enough L n j

theorem sufficient {n j : ℕ} (good : enough L n j) : drops L n j := by
  obtain ⟨a,b,x,y,ha,hab,hd,hb,h,g⟩ := good
  unfold drops raw
  unfold raw at g
  rw [x,y]
  rw [x] at g
  have u := squeeze (N:=2*(L.B n+1)) (L.β n) rfl h ha hab hd hb
  have q : 512 * sample (2*(L.B n+1)) (L.β n) (2*b) ≤
      sample (2*(L.B n+1)) (L.β n) (2*a) := by linarith only [g,u.1]
  have p : 0 ≤ sample (2*(L.B n+1)) (L.β n) (2*b) :=
    mul_nonneg (sq_nonneg _) (abs_nonneg _)
  linarith only [mul_le_mul_of_nonneg_left q (show 0 ≤ (j:ℝ)+1 by positivity),
    mul_nonneg (Nat.cast_nonneg j) p]

include P in
theorem gap_of_loss (hd : 6 ≤ D)
    (curl : ∀ r : ℝ, 0 < r → A.signal r = (p.u r).H)
    (adj : Adjacent K L) (test : LossTest L) : Gap A :=
  gap_of_test P K L hd curl adj
    (test.mono fun _ h => h.mono fun _ a => sufficient L a)

#print axioms sufficient
#print axioms gap_of_loss
end ObliqueWilson.Time.Shear.Smear
