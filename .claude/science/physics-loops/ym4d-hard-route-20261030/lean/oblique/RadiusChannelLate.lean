import RadiusChannelGrid

/-! The hypothesis is a late finite Wilson inequality on the selected sequence. Its location may grow arbitrarily slowly. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Channel
open Shear.Smear Shear.Probe Shear.Probe.LocalTime Filter Topology
variable (L : Mesh)

open Real
variable {n k : ℕ} (m : ℝ)

def passes (n k : ℕ) :=
  grid L n (k+1) ≤ L.B n+1 ∧
  exp m * Averages.raw L n (grid L n (k+1)) ≤ Averages.raw L n (grid L n k)

def late (φ : ℕ → ℕ) :=
  ∀ j : ℕ, ∃ᶠ n in atTop, ∃ k, j ≤ k ∧ passes L m (φ n) k

theorem turn_back (lo : 8 ≤ base L n) (hi : grid L n (k+1) ≤ L.B n+1)
    (d : tilted L m n (k+1) ≤ tilted L m n k) :
    ∀ j ≤ k, tilted L m n j ≤ 1 := by
  induction k with
  | zero =>
    intro j hj
    rw [Nat.eq_zero_of_le_zero hj]
    exact grid_one L lo m ((grid_start L).trans hi)
  | succ k ih =>
    have h := (grid_le L (Nat.le_succ (k+1))).trans hi
    have e : tilted L m n (k+1) ≤ tilted L m n k := by
      have v := (grid_mid L lo m hi).trans
        (mul_le_mul_of_nonneg_left d (grid_nn L lo m ((grid_le L (Nat.le_succ k)).trans h)))
      rw [sq] at v
      by_contra! p
      exact (not_lt.mpr v) (mul_lt_mul_of_pos_right p
        ((grid_nn L lo m ((grid_le L (Nat.le_succ k)).trans h)).trans_lt p))
    intro j hj
    rcases Nat.eq_or_lt_of_le hj with r|r
    · rw [r]
      exact e.trans (ih h e k le_rfl)
    exact ih h e j (by omega)

theorem grid_bound (lo : 8 ≤ base L n) (p : passes L m n k) {j : ℕ} (jk : j ≤ k) :
    exp ((j:ℝ)*m) * value L n (grid L n j) ≤ 1 := by
  apply turn_back L m lo p.1 _ j jk
  have d := scale_nn L lo ((grid_start L).trans p.1)
  have h := mul_le_mul_of_nonneg_left p.2 (mul_nonneg (exp_pos ((k:ℝ)*m)).le d)
  simp only [tilted,value,Nat.cast_succ,add_mul,one_mul,exp_add]
  linarith only [h]

#print axioms turn_back
#print axioms grid_bound
end Channel
end ObliqueWilson.Time.Staple.Radius
