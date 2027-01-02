import Init

-- FINISH 2157. These closed finite statements concern the four-strand
-- contractions, low-order coefficients, and scalar prices of the written
-- proof. Intended for the Lean 4.36.0 kernel with ordinary decide.
namespace WilsonJoiningSurfaces

def eps (a b : Nat) : Int := (b : Int) - (a : Int)

def pairing (i a b c d : Nat) : Int :=
  match i with
  | 0 => eps a b * eps c d
  | 1 => -(eps a c * eps b d)
  | _ => eps a d * eps b c

def sumBits (f : Nat → Int) : Int := f 0 + f 1

def sumThree (f : Nat → Int) : Int := f 0 + f 1 + f 2

def gram (i j : Nat) : Int :=
  sumBits (fun (a : Nat) => sumBits (fun (b : Nat) =>
    sumBits (fun (c : Nat) => sumBits (fun (d : Nat) =>
      pairing i a b c d * pairing j a b c d))))

def entry (i j : Nat) : Int := gram 0 i * gram i j * gram j 0

theorem gramTable :
    gram 0 0 = 4 ∧ gram 0 1 = -2 ∧ gram 0 2 = -2 ∧
    gram 1 0 = -2 ∧ gram 1 1 = 4 ∧ gram 1 2 = -2 ∧
    gram 2 0 = -2 ∧ gram 2 1 = -2 ∧ gram 2 2 = 4 := by decide

theorem sharedLink :
    sumThree (fun (i : Nat) => sumThree (fun (j : Nat) => entry i j)) = 144 ∧
    sumThree (fun (i : Nat) => sumThree (fun (j : Nat) =>
      Int.ofNat (Int.natAbs (entry i j)))) = 176 ∧ entry 0 0 = 64 ∧
    144 * 16 = 36 * 64 ∧ 176 * 144 = 11 * 36 * 64 ∧
    (144 - 64) * 144 = 5 * 36 * 64 := by decide

def momentNum (j : Nat) : Nat :=
  match j with
  | 0 => 1
  | i + 1 => (2 * i + 1) * momentNum i

def momentDen (j : Nat) : Nat :=
  match j with
  | 0 => 1
  | i + 1 => (2 * i + 4) * momentDen i

theorem lowOrders :
    4 * momentNum 1 = momentDen 1 ∧ 8 * momentNum 2 = momentDen 2 ∧
    512 * momentNum 5 = 21 * momentDen 5 ∧
    96 * momentNum 2 * (2 * momentDen 1 ^ 2) +
        (6 * momentDen 2) * (2 * momentDen 1 ^ 2) =
      96 * momentNum 1 ^ 2 * (6 * momentDen 2) ∧
    2^8 * 16 = 2^12 ∧ 2^6 = 4 * 16 ∧ 16 * 2^6 = 1024 := by decide

theorem sourceRange :
    7101^2 * 150 < 19 * 4 * 10000^2 ∧
    7099^2 > 5039 * 10000 ∧ 5039^2 * 4 > 10000^2 ∧
    7101 * 50 < 9 * 40000 ∧ 152 * 1000 < 43 * 3543 := by decide

theorem sourceDenominator :
    4000 * 999999 * (80000 * 768 + 5039 * 768 + 80000) >
      4257 * 1000000 * 80000 * 768 := by decide

theorem forestPrice :
    20 * 87 * 4257 = 7101 * 1043 + 837 ∧
    3 * 260 * 208 = 80 * 208 + 7 * 80 * 260 ∧
    57 * 208 = 7 * 1682 + 82 ∧
    87 * 30 * 50 = 9 * 500 * 29 := by decide

theorem uncutPrice :
    144076800 * 71 * 25 * 881 * 83 =
      (9 * (144076800 / 50) + 24841) * 400 * 24 * 938 * 80 := by decide

theorem covarianceConstants :
    73 * 10000^2 = 730000 * 10000 ∧ 71 * 500 > 353 * 100 := by decide

end WilsonJoiningSurfaces

#print axioms WilsonJoiningSurfaces.gramTable
#print axioms WilsonJoiningSurfaces.sharedLink
#print axioms WilsonJoiningSurfaces.lowOrders
#print axioms WilsonJoiningSurfaces.sourceRange
#print axioms WilsonJoiningSurfaces.sourceDenominator
#print axioms WilsonJoiningSurfaces.forestPrice
#print axioms WilsonJoiningSurfaces.uncutPrice
#print axioms WilsonJoiningSurfaces.covarianceConstants
