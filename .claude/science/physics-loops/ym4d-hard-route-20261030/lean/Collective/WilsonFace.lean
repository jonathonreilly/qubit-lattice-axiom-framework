import Pin

/-! The actual plaquette deficit in the unit-quaternion realization
of SU(2), using the real part for the normalized trace. -/
open Finset
namespace Collective
noncomputable section

abbrev Spin := Quaternion ℝ

theorem spinNorm (a : Spin) : ‖a‖^2 = Quaternion.normSq a := by
  change Real.sqrt (Quaternion.normSq a) ^ 2 = _
  apply Real.sq_sqrt
  rw [Quaternion.normSq_def, Quaternion.re_mul]
  simp
  nlinarith [sq_nonneg a.re, sq_nonneg a.imI, sq_nonneg a.imJ, sq_nonneg a.imK]

theorem spinDistance (a b : Spin) (ha : ‖a‖ = 1) (hb : ‖b‖ = 1) :
    ‖a-b‖^2 = 2*(1-(a*star b).re) := by
  have x := spinNorm a
  have y := spinNorm b
  rw [ha] at x
  rw [hb] at y
  rw [spinNorm]
  simp only [Quaternion.normSq_def, Quaternion.re_mul] at x y ⊢
  simp at x y ⊢
  linarith

def deficit (h v : ℕ → ℕ → Spin) (i j : ℕ) : ℝ :=
  1 - (v i j * h i (j+1) * star (v (i+1) j) * star (h i j)).re

theorem faceAction (h v : ℕ → ℕ → Spin)
    (hh : ∀ i j, ‖h i j‖ = 1) (hv : ∀ i j, ‖v i j‖ = 1) (i j : ℕ) :
    (face h v i j)^2 = 2*deficit h v i j := by
  unfold face deficit
  rw [spinDistance _ _ (by rw [norm_mul, hv, hh, one_mul])
    (by rw [norm_mul, hh, hv, one_mul]), star_mul, ← mul_assoc]

/-- All horizontal holonomy deficits on an m by n patch whose
bottom and vertical sides have small edge chords. -/
theorem wilsonPlane (h v : ℕ → ℕ → Spin)
    (hh : ∀ i j, ‖h i j‖ = 1) (hv : ∀ i j, ‖v i j‖ = 1)
    (m n : ℕ) {η : ℝ} (he : 0 ≤ η)
    (left : ∀ j < n, ‖v 0 j - 1‖ ≤ η)
    (right : ∀ j < n, ‖v m j - 1‖ ≤ η)
    (bottom : ∀ i < m, ‖h i 0 - 1‖ ≤ η) :
    (∑ j ∈ range n, ‖across h m j - 1‖^2) ≤
      2*n*((m+2*n:ℝ)^2*η^2 +
        2*(m:ℝ)*n*∑ j ∈ range n, ∑ i ∈ range m, deficit h v i j) := by
  have p := planeCost h v (fun i j => (hh i j).le) (fun i j => (hv i j).le)
    m n he left right bottom
  simp only [faceAction h v hh hv, ← mul_sum] at p
  exact p.trans_eq (by ring)

#print axioms spinNorm
#print axioms spinDistance
#print axioms faceAction
#print axioms wilsonPlane
end
end Collective
