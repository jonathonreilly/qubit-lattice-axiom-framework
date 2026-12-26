import Init

set_option autoImplicit false
set_option maxHeartbeats 5000000
set_option maxRecDepth 12000

namespace ElectricCutRank

-- On replay in Lean 4.36.0 the kernel checks the integer statements below.
-- They check the moment recurrence, the return counts through length ten,
-- the squared five-step count and the cleared positive-denominator bounds.
-- The Haar identities, the walk-to-tree argument and the two finite Wilson
-- intervals are mathematical and script statements outside these theorems.

def binomial (n : Nat) (k : Nat) : Nat :=
  match n, k with
  | _, 0 => 1
  | 0, _ + 1 => 0
  | a + 1, b + 1 => binomial a b + binomial a (b + 1)

def evenMoment (a : Nat) : Nat :=
  ((List.range (a + 1)).map (fun (i : Nat) =>
    binomial (2 * a) (2 * i) * binomial (2 * i) i *
      binomial (2 * (a - i)) (a - i) ^ 2)).foldl Nat.add 0

def moment (n : Nat) : Nat :=
  if n % 2 = 0 then evenMoment (n / 2) else 0

def nbMoment (length : Nat) (power : Nat) : Nat :=
  match length with
  | 0 => moment power
  | 1 => moment (power + 1)
  | 2 => moment (power + 2) - 6 * moment power
  | j + 3 => nbMoment (j + 2) (power + 1) - 5 * nbMoment (j + 1) power

theorem momentsAndReturns :
    (List.range 6).map evenMoment = [1, 6, 90, 1860, 44730, 1172556] ∧
    (List.range 6).map (fun (a : Nat) => nbMoment (2 * a) 0) =
      [1, 0, 24, 360, 6120, 114576] ∧
    152406 + 42 * evenMoment 4 + 3570 * evenMoment 2 =
      evenMoment 5 + 611 * evenMoment 3 + 7225 * evenMoment 1 := by
  decide

theorem strandMargins :
    77 * 50 < 33 * (117 : Nat) ∧
    33 * 12 * 25 < 9 * 50 * (23 : Nat) ∧
    (101 * 38 * 25 : Nat) ^ 2 * 33 < (4 * 100 * 195 : Nat) ^ 2 * 50 ∧
    101 * 3 * (25 : Nat) ^ 2 < 4 ^ 2 * 5 ^ 2 * 100 * 5 := by
  decide

theorem returnMargins :
    1000 * 2 * 24 * (9 : Nat) ^ 4 < 51 * 50 ^ 4 ∧
    1000 * 2 * 360 * (9 : Nat) ^ 6 < 25 * 50 ^ 6 ∧
    1000 * 2 * 6120 * (9 : Nat) ^ 8 < 14 * 50 ^ 8 ∧
    1000 * 2 * 114576 * (9 : Nat) ^ 10 < 9 * 50 ^ 10 ∧
    1000 * 12 * 152406 * 9 ^ 10 * (81 : Nat) < 56 * 5 * 50 ^ 10 * 19 ∧
    51 + 25 + 14 + 9 + (56 : Nat) = 155 ∧
    31 * 6 < (200 : Nat) ∧ 31 * 1000 < 239 * (200 : Nat) := by
  decide

theorem ladderAndBoxMargins :
    6 * 3 * (9 : Nat) ^ 4 < 20 ^ 2 * (20 ^ 2 - 9 ^ 2) ∧
    6 * (11 : Nat) ^ 4 * (60 * (50 ^ 2 - 33 ^ 2) + 176 * 33 ^ 2) <
      3 * 50 ^ 4 * (50 ^ 2 - 33 ^ 2) ∧
    27 * 50 < 11 * (125 : Nat) ∧
    1000 * 3 ^ 5 * (3 : Nat) < 239 * 5 ^ 6 * 100 := by
  decide

#print axioms momentsAndReturns
#print axioms strandMargins
#print axioms returnMargins
#print axioms ladderAndBoxMargins

end ElectricCutRank
