import Init

set_option autoImplicit false
set_option maxRecDepth 4096
set_option maxHeartbeats 2000000

namespace EntVertexLinks

-- Lean 4.36.0 replay. The first two theorems enumerate simple closing arcs
-- on eight signed rays for each of the two specified starting paths.
-- The others check the integer budgets of the ten printed polynomial rows
-- and the two block sums, the six root counts, and their weight. The
-- geometric exploration, census, topology and
-- identification of the upper rows with cases are proved in the note.
-- All theorems use kernel reduction with Init and the ordinary decide tactic.

def arcCount (length current target : Nat) (free : List Nat) : Nat :=
  match length with
  | 0 => if current / 2 = target / 2 then 0 else 1
  | n + 1 =>
    free.foldl (fun (acc ray : Nat) =>
      if current / 2 = ray / 2 then acc
      else acc + arcCount n ray target (free.erase ray)) 0

def closingRow (current : Nat) (free : List Nat) : List Nat :=
  (List.range (free.length + 1)).map (fun (n : Nat) => arcCount n current 0 free)

theorem perpendicularEnds :
    closingRow 4 [1, 3, 5, 6, 7] = [1, 3, 11, 31, 56, 50] := by decide

theorem oppositeEnds :
    closingRow 1 [3, 4, 5, 6, 7] = [0, 5, 16, 36, 56, 48] := by decide

def numeratorFrom (j : Nat) (counts : List Nat) : Nat :=
  match counts with
  | [] => 0
  | n :: rest => n * 2^j * 7^(6-j) + numeratorFrom (j+1) rest

def rows : List (List Nat) :=
  [[1, 3, 11, 31, 56, 50], [0, 5, 16, 36, 56, 48],
   [1, 4, 10, 16, 12], [1, 3, 9, 18, 18], [1, 3, 6, 6],
   [0, 2, 12, 36, 48], [0, 0, 8, 24], [1, 3, 7, 12, 10],
   [1, 2, 7, 14, 14], [0, 4, 10, 16, 12]]

theorem printedNumerators :
    rows.map (numeratorFrom 1) =
      [132658, 135764, 114702, 105266, 83594, 91112, 40768, 93282, 86142, 81088] := by
  decide

theorem localBudgets :
    (114702 : Nat) < 7^6 ∧ 105266 < (7 : Nat)^6 ∧
    ([83594, 91112, 40768, 93282, 86142, 81088] : List Nat).all
      (fun (n : Nat) => decide (5*n < 4*7^6)) = true := by decide

theorem twoVertexBudgets :
    4*(132658 : Nat) + 2*7^5 + 4*7^4 = 573850 ∧
    4*(135764 : Nat) + 4*7^4 = 552660 ∧
    (573850 : Nat) < 5*7^6 ∧ (552660 : Nat) < 5*7^6 ∧
    (7 : Nat)*10000 < 2*41633 := by decide

theorem rootCounts :
    (3 : Nat)*32 = 8*(12*1+3*0) ∧ (4 : Nat)*102 = 8*(12*3+3*5) ∧
    (5 : Nat)*288 = 8*(12*11+3*16) ∧ (6 : Nat)*640 = 8*(12*31+3*36) ∧
    (7 : Nat)*960 = 8*(12*56+3*56) ∧ (8 : Nat)*744 = 8*(12*50+3*48) := by decide

theorem rootWeight :
    (32 : Nat)*2^3*7^5 + 102*2^4*7^4 + 288*2^5*7^3
      + 640*2^6*7^2 + 960*2^7*7 + 744*2^8 = 14439776 ∧
    (14439776 : Nat) < 3*7^8 := by decide

end EntVertexLinks
