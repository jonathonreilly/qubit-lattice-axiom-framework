import WilsonShearProbeLag

/-! A single late test controls all earlier correlations in that
box up to the size of the reading at physical separation one. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)
namespace Probe
open Smear
variable {B d : ℕ} (per : N = 2*B) (lo : 4 ≤ d) (hi : d+4 ≤ B)
open StressCharge Filter Topology
variable (L : Mesh) (X : Block L) {n m k : ℕ} {κ : ℝ}

/-- Either a fixed fractional drop or an exponentially small
absolute value. The latter includes zero limiting signals. -/
def pass (n k : ℕ) (κ C : ℝ) : Prop :=
  lag L X n (k+1) ≤ κ * lag L X n k ∨ lag L X n (k+1) ≤ κ^k * C

variable {C : ℝ}

theorem propagate (hs : 4 ≤ step L n) (hκ : 0 < κ)
    (hk : 1 ≤ k) (le : k ≤ m) (fit : room L X n m)
    (drop : pass L X n m κ C) : pass L X n k κ C := by
  induction m,le using Nat.le_induction with
  | base => exact drop
  | succ i h ih =>
    apply ih
    · unfold room at *
      have a := Nat.mul_le_mul_right (step L n) (show i+1 ≤ i+1+1 by omega)
      omega
    rcases drop with down|tiny
    · exact Or.inl (prev L X hs (by omega) fit hκ down)
    by_cases a : lag L X n (i+1) ≤ κ^i*C
    · exact Or.inr a
    rw [pow_succ',mul_assoc] at tiny
    exact Or.inl (prev L X hs (by omega) fit hκ
      (tiny.trans (mul_le_mul_of_nonneg_left (not_le.mp a).le hκ.le)))

theorem chain (hs : 4 ≤ step L n) (hκ : 0 < κ)
    (init : lag L X n 1 ≤ C) (fit : room L X n m) (drop : pass L X n m κ C)
    (hk : 1 ≤ k) (le : k ≤ m) :
    lag L X n k ≤ κ^(k-1) * C := by
  induction k,hk using Nat.le_induction with
  | base => simpa using init
  | succ i hi ih =>
    rcases propagate L X hs hκ hi (by omega) fit drop with down|tiny
    · apply down.trans
      have h := mul_le_mul_of_nonneg_left (ih (by omega)) hκ.le
      rw [← mul_assoc,← pow_succ',Nat.sub_add_cancel hi] at h
      exact h
    exact tiny

def Sparse : Prop := ∃ κ C : ℝ, 0 < κ ∧ κ < 1 ∧
  ∃ᶠ m in atTop, ∃ᶠ n in atTop, lag L X n 1 ≤ C ∧
    pass L X n m κ C

theorem fits_lag (m : ℕ) : ∀ᶠ n in atTop, room L X n m := by
  filter_upwards [X.fits m] with n h
  have b : m+1 ≤ 2^m := by
    clear h
    induction m with
    | zero => simp
    | succ m ih => rw [pow_succ]; omega
  exact (Nat.add_le_add_right (Nat.add_le_add_right
    (Nat.mul_le_mul_right (step L n) b) (X.depth n)) 4).trans h

def Diagonal : Prop := ∃ κ C : ℝ, 0 < κ ∧ κ < 1 ∧
  ∀ k : ℕ, ∃ᶠ n in atTop, ∃ m : ℕ, k ≤ m ∧ room L X n m ∧ lag L X n 1 ≤ C ∧
    pass L X n m κ C

theorem diagonal_of_sparse (ok : Sparse L X) : Diagonal L X := by
  obtain ⟨c,b,hc,small,h⟩ := ok
  refine ⟨c,b,hc,small,?_⟩
  intro k
  obtain ⟨m,drop,le⟩ := (h.and_eventually (eventually_ge_atTop k)).exists
  exact (drop.and_eventually (fits_lag L X m)).mono fun _ e => ⟨m,le,e.2,e.1⟩

theorem envelope (ok : Diagonal L X) :
    ∃ κ C : ℝ, 0 < κ ∧ κ < 1 ∧ ∀ k : ℕ, 1 ≤ k →
    ∃ᶠ n in atTop, lag L X n k ≤ κ^(k-1) * C := by
  obtain ⟨c,b,hc,small,h⟩ := ok
  refine ⟨c,b,hc,small,?_⟩
  intro k hk
  refine ((h k).and_eventually (safe L)).mono ?_
  rintro n ⟨⟨m,le,fit,init,last⟩,hs⟩
  exact chain L X hs hc init fit last hk le

#print axioms propagate
#print axioms chain
#print axioms fits_lag
#print axioms diagonal_of_sparse
#print axioms envelope
end Probe
end ObliqueWilson.Time.Shear
