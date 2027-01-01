import Thermal.SquareOrders

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box}

variable {k : PairFn (Slice R)}

theorem swap_square_ends (hk : StrictAmp k) (f e : Edge R) :
    pairSquare k hk f e = pairSquare _ (reverse_pos hk) e f := by
  unfold pairSquare
  rw [← error_flip k]
  congr 1
  ext z
  change hidden e k z.swap * front f k z.swap / hidden e (front f k) z.swap =
    front f k z.swap * hidden e k z.swap / front f (hidden e k) z.swap
  rw [front_hidden f e hk,mul_comm]

theorem square_last (s l : List (Edge R)) (e : Edge R) (hk : StrictAmp k) :
    squareSum s (e :: l) k hk =
      innerSquares s e k hk + squareSum s l _ (hidden_pos e hk) := rfl

theorem square_congr (s l : List (Edge R)) (hk : StrictAmp k) {p : PairFn (Slice R)}
    (hp : StrictAmp p) (h : k = p) : squareSum s l k hk = squareSum s l p hp := by
  subst p
  rfl

theorem square_first (s l : List (Edge R)) (f : Edge R) (hk : StrictAmp k) :
    squareSum (f :: s) l k hk =
      innerSquares l f _ (reverse_pos hk) + squareSum s l _ (front_pos f hk) := by
  induction l generalizing k with
  | nil => simp [squareSum,innerSquares,along]
  | cons e l ih =>
    rw [square_last,square_last s,ih (hidden_pos e hk)]
    rw [square_congr s l (front_pos f (hidden_pos e hk))
      (hidden_pos e (front_pos f hk)) (front_hidden f e hk)]
    change (pairSquare k hk f e + innerSquares s e _ (front_pos f hk)) +
        (innerSquares l f _ (reverse_pos (hidden_pos e hk)) + _) =
      (pairSquare _ (reverse_pos hk) e f +
        innerSquares l f _ (reverse_pos (hidden_pos e hk))) + _
    rw [swap_square_ends hk f e]
    ring

theorem flip_squares (s l : List (Edge R)) (hk : StrictAmp k) :
    squareSum s l k hk = squareSum l s _ (reverse_pos hk) := by
  induction s generalizing k with
  | nil =>
    induction l generalizing k with
    | nil => rfl
    | cons e l ih =>
      rw [square_last,ih (hidden_pos e hk)]
      change 0 + 0 = 0
      exact zero_add _
  | cons f s ih =>
    rw [square_first,square_last,ih (front_pos f hk)]
    rfl

theorem split_squares (s l w : List (Edge R)) (hk : StrictAmp k) :
    squareSum s (l ++ w) k hk =
      squareSum s l k hk + squareSum s w _ (hide_positive l hk) := by
  induction l generalizing k with
  | nil =>
    change _ = 0 + squareSum s w k hk
    rw [zero_add]
    rfl
  | cons e l ih =>
    rw [List.cons_append,square_last,square_last s l,ih (hidden_pos e hk),add_assoc]
    rfl

#print axioms swap_square_ends
#print axioms square_last
#print axioms square_congr
#print axioms square_first
#print axioms flip_squares
#print axioms split_squares
end
end GapChain.Thermal
