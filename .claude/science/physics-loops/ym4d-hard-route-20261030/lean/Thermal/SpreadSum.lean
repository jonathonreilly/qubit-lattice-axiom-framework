import Thermal.SpreadCost
import Thermal.SquareSwapEnds
import Thermal.SquareReverse

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box}

variable {k q : PairFn (Slice R)}

theorem inner_chain (s : List (Edge R)) (e : Edge R) (hk : StrictAmp k)
    (hq : StrictAmp q) (hf : finalOnly q) :
    innerSquares s e k hk ≤ 2 * linkInformation e k q := by
  induction s generalizing k with
  | nil => exact mul_nonneg (by norm_num) (link_nonneg e hk hq)
  | cons f s ih =>
    rw [pair_step f e hk hq hf,mul_add]
    exact add_le_add (square_charge hk f e) (ih (front_pos f hk))

theorem partial_chain (s l : List (Edge R)) (hk : StrictAmp k)
    (hq : StrictAmp q) (hf : finalOnly q) :
    squareSum s l k hk ≤ 2 * chainCost l k q := by
  induction l generalizing k q with
  | nil => exact (mul_zero _).symm.le
  | cons e l ih =>
    rw [square_last,chainCost,mul_add]
    exact add_le_add (inner_chain s e hk hq hf)
      (ih (hidden_pos e hk) (hidden_pos e hq) (hide_final [e] hf))

theorem spread_sum {H : ℝ} (hh : 0 ≤ H) (hu : H ≤ 1/4) (hk : StrictAmp k)
    (hs : endSpread H k) (s l : List (Edge R)) :
    squareSum s l k hk ≤ 32*H^2 * costMass k := by
  have hp : StrictAmp (1 : PairFn (Slice R)) := fun _ => one_pos
  linarith only [partial_chain s l hk hp (fun _ _ => rfl),spread_cost hh hu hk hs l]

theorem spread_both {H : ℝ} (hh : 0 ≤ H) (hu : H ≤ 1/4) (hk : StrictAmp k)
    (he : reverseEnds k = k) (s l : List (Edge R)) (hs : endSpread H (hideAll s k)) :
    squareSum (s ++ l) (s ++ l) k hk ≤ squareSum s s k hk + 64*H^2 * costMass k := by
  have ht (u : List (Edge R)) := spread_sum hh hu (hide_positive s hk) hs u l
  have h₁ := ht (s ++ l)
  have h₂ := ht s
  rw [all_mass] at h₁ h₂
  rw [split_squares,flip_squares (s ++ l) s hk,
    square_congr s (s ++ l) (reverse_pos hk) hk he,split_squares]
  linarith only [h₁,h₂]

#print axioms inner_chain
#print axioms partial_chain
#print axioms spread_sum
#print axioms spread_both
end
end GapChain.Thermal
