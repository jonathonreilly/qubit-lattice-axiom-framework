import Init

-- Closed integer checks for row 2160. The counting and analytic proof is in the note.
namespace CPSRate

def factorial (n : Nat) : Nat :=
  match n with
  | 0 => 1
  | k + 1 => (k + 1) * factorial k

def momentNum (n : Nat) : Nat :=
  match n with
  | 0 => 1
  | k + 1 => (2 * k + 1) * momentNum k

def momentDen (n : Nat) : Nat :=
  match n with
  | 0 => 1
  | k + 1 => (2 * k + 4) * momentDen k

theorem momentsAndCube :
    4 * momentNum 1 = momentDen 1 ∧
    8 * momentNum 2 = momentDen 2 ∧
    512 * momentNum 5 = 21 * momentDen 5 ∧
    2^8 * 16 = 2^12 ∧ 4 * 16 = 2^6 := by decide

theorem sharedLink :
    64 + 6 * 16 + 2 * 8 = 176 ∧
    176 = 144 + 4 * 8 ∧
    176 * 144 = 11 * 36 * 64 ∧ 144 * 16 = 36 * 64 ∧
    (176 - 64) * 9 = 7 * 144 ∧ (144 - 64) * 9 = 5 * 144 := by decide

theorem doubledMiddle :
    2 * 6^8 = 2 * 36^4 ∧
    729 * (8^8 + 2 * 2^8) = 7282 * 36^4 ∧
    2187 * (8^8 + 2 * 2^8 - 3 * 4^8) = 21590 * 36^4 ∧
    6561 * (8^8 + 2 * 2^8 + 36^4 - 2 * 4^8) = 71587 * 36^4 := by decide

theorem connectorCut :
    462 * (6 * 495 * 924 + 15 * 66 * 924 + 10 * 66 * 495) =
      61 * 66 * 495 * 924 ∧
    7 * 61 < 462 := by decide

theorem linkConstants :
    factorial 26 = 10400600 * factorial 13 ^ 2 ∧
    10400600 * 7 = 371450 * 14^2 ∧
    53000 * 7 < 371450 ∧
    36 * 10400600 * 2097152 = 11700675 * 4^13 ∧
    11 * 2097152 < 2 * 11700675 ∧
    98 * (2 * 13 * 25) = 325 * 14^2 ∧
    49 * (2 * 12 * 25) = 150 * 14^2 ∧
    196 * (25 * 27) = 675 * 14^2 := by decide

theorem slopeRange :
    325^2 * 150 * 675 * 46118408 = 5347265625 * 98^2 * 49 * 196 ∧
    231 * 46118408 < 2 * 5347265625 ∧
    5347265625 < 116 * 46118408 ∧
    116 * 25 < 54^2 ∧ 2 * 376^2 < 231 * 35^2 := by decide

def hundredths (n : Nat) : Nat :=
  match n with
  | 0 => 100
  | k + 1 => (94 * hundredths k) / (25 * (k + 1))

def sumFromTwo (n : Nat) : Nat :=
  match n with
  | 0 => 0
  | k + 1 => hundredths (k + 2) + sumFromTwo k

theorem taylorLower :
    hundredths 1 = 376 ∧ sumFromTwo 11 = 3804 ∧
    3800 < 3804 ∧ 800 * 15 < 751 * 16 ∧ 38 * 15 * 8 = 285 * 16 := by decide

theorem sitePrice :
    2 * 116^3 < 59 * 53000 ∧
    24 * 59^2 * 8^3 * 54 < 5 * 2^2 * 285^3 * 5 ∧
    6 * 11 * 24^2 * 2275 = 2376 * 7 * 2 * 104 * 5^2 ∧
    26 * 2275 < 25 * 2376 ∧
    7 * 500 < 353 * 10 ∧ 7 * 5 < 4 * 10 := by decide

end CPSRate

#print axioms CPSRate.momentsAndCube
#print axioms CPSRate.sharedLink
#print axioms CPSRate.doubledMiddle
#print axioms CPSRate.connectorCut
#print axioms CPSRate.linkConstants
#print axioms CPSRate.slopeRange
#print axioms CPSRate.taylorLower
#print axioms CPSRate.sitePrice
