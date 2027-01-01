import RadiusGauge

/-! A test involving two time planes. Each weight can be zero.
The useful lower bound is on the total weight across a strip. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Spatial
open Response.Screen
variable (p : Face N) (i : Move)

open Sweep

def Strength (N : ℕ) [NeZero N] (a j : ℕ) (r δ : ℝ) : Prop :=
  ∀ v : Obs G N, neutral j v → spatialTest a j v → (∀ U, |v U| ≤ 1) →
    δ < spread β a v →
    ∃ w : Trial N, w.pinned a j ∧ r * (spread β a v - δ) ≤ 2*w.gain β v - w.cost β

def Supply (N : ℕ) [NeZero N] (a b s : ℕ) (C δ : ℝ) : Prop :=
  ∃ r : ℕ → ℝ, 1 ≤ C * ∑ i ∈ range s, r i ∧
    ∀ i < s, r i = 0 ∨ (0 < r i ∧ i+3 ≤ s ∧ Strength β N a (b+(i+1)) (r i) δ)

variable {a b s k : ℕ} {r δ C : ℝ}

theorem use_test (left : 3 ≤ a) (start : a+2 ≤ b) (right : b+s+3 ≤ N)
    (h : (wallsAt N a (b+s)).reads f) (bd : ∀ U, |f U| ≤ 1)
    (u : r = 0 ∨ (0 < r ∧ k+3 ≤ s ∧ Strength β N a (b+(k+1)) r δ)) :
    r * (spread β a (readAt β a b f) - δ) ≤
      innovation β (b+(k+1)) (forecasts β a b f k) := by
  let j := b+(k+1)
  let v := forecasts β a b f k
  have nn : 0 ≤ innovation β j v := sub_nonneg.mpr (Strip.ceiling _ _ _)
  rcases u with z|⟨rp,kb,d⟩
  · rw [z,zero_mul]
    exact nn
  have c : readAt β a b v = readAt β a b f :=
    Sweep.nested β left start right h (i:=0) (j:=k+1) (by omega) (by omega)
  have l := Strip.ceiling β (wallsAt N a b) v
  change Q β (readAt β a b v) ≤ Q β v at l
  rw [c] at l
  have le : spread β a (readAt β a b f) ≤ spread β a v := by
    rw [← c,spread,Sweep.retain,spread, c]
    exact sub_le_sub l le_rfl
  refine (mul_le_mul_of_nonneg_left (sub_le_sub le (le_refl δ)) rp.le).trans ?_
  by_cases high : δ < spread β a v
  · have z : neutral j v := neutral_mean β (by unfold j; omega) (by unfold j; omega) (by omega) h
    have y : spatialTest a j v := temporal (by unfold j; omega) (by unfold j; omega)
      (project_kept _ _ ct β f) z
    obtain ⟨w,p,t⟩ := d v z y (Information.Junction.given_abs ct β _ f bd) high
    exact t.trans (w.lower β (by omega) p.1 v)
  exact (mul_nonpos_of_nonneg_of_nonpos rp.le (sub_nonpos.mpr (not_lt.mp high))).trans nn

#print axioms use_test
end Spatial
end ObliqueWilson.Time.Staple.Radius
