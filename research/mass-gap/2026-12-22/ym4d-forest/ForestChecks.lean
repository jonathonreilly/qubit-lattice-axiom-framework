import Init

namespace ForestChecks

-- The closed statements below check the integer arithmetic of the paper proof.
-- Walk geometry, Haar integration, analytic tails and KP are proved in the note.

theorem cubeArithmetic :
    2 ^ 7 * 16 = 2 ^ 11 ∧ 2 ^ 6 = 4 * 16 ∧
    12 * 5 = 2 * 30 ∧ 30 * (23 - 13) = 300 ∧
    512 * (1 * 3 * 5 * 7 * 9) = 21 * (4 * 6 * 8 * 10 * 12) := by decide

theorem forestEntropy :
    30 * 2 = 60 ∧ 12 * 2 * 5 * 2 = 240 ∧ 12 * 3 * 5 * 2 = 360 ∧
    4 * 23 * 251 < 25000 ∧ 28 * 24 ^ 2 > 125 ^ 2 ∧
    28 ^ 6 = 481890304 ∧ 28 ^ 6 < 720 * 10 ^ 6 ∧
    7189 * 100000 < 719 * 1000000 ∧ 1440 * 100000 < 5 ^ 12 := by decide

theorem returnBounds :
    170 + 1440 + 1584 + 480 + 1440 = 5114 ∧
    5 ^ 6 + 4 * (3 * 25 * 24 + 2 * 5 * 4 + 360) = 24425 ∧
    5 ^ 7 + 4 * (4 * 125 * 24 + 3 * 25 * 4 + 2 * 5 * 360 + 5200) = 162525 ∧
    6 * 5 ^ 6 + 16 * (4 * 125 * 4 + 3 * 25 * 168 + 2 * 5 * 1428 + 67524) = 1636214 ∧
    6 * 5 ^ 6 + 16 * (3 * 25 * 24 + 2 * 5 * 4 + 360) = 128950 ∧
    6 * 5 ^ 7 + 16 * (4 * 125 * 24 + 3 * 25 * 4 + 2 * 5 * 360 + 5114) = 804974 := by decide

theorem spectralArithmetic :
    (36 : Int) * (1764 - 1512 * 6 + 408 * 70 - 36 * 1164 + 23734) -
      (1764 * 6 - 1512 * 70 + 408 * 1164 - 36 * 23734) = 585720 ∧
    (4 : Int) - 6250 + 15625 * 6 - 6250 * 70 + 875 * 1164 - 50 * 23734 + 585720 = 67524 := by decide

-- All masses below are numerators over denom p q, with x equal to p over q.

def discr (p q : Nat) : Nat := q ^ 2 - 25 * p ^ 2
def denom (p q : Nat) : Nat := q ^ 14 * discr p q
def mon (p q n : Nat) : Nat := p ^ n * q ^ (14 - n) * discr p q
def tailMon (p q n : Nat) : Nat := p ^ n * q ^ (16 - n)

def ordinary (p q : Nat) : Nat :=
  2 * (4 * mon p q 4 + 168 * mon p q 6 + 1428 * mon p q 8 +
    67524 * mon p q 10 + 1636214 * tailMon p q 12)

def neutral (p q : Nat) : Nat :=
  2 * (24 * mon p q 6 + 4 * mon p q 8 + 360 * mon p q 10 +
    5114 * mon p q 12 + 804974 * tailMon p q 14)

def marked (p q : Nat) : Nat :=
  4 * mon p q 4 + 712 * mon p q 8 + 27010 * mon p q 10 +
    515800 * mon p q 12 + 4 * 804974 * tailMon p q 14

theorem walkPrices :
    625 * discr 24 125 = 49 * 125 ^ 2 ∧
    100000 * ordinary 24 125 < 14693 * denom 24 125 ∧
    1000000 * neutral 24 125 < 4394 * denom 24 125 ∧
    1000000 * marked 24 125 < 13684 * denom 24 125 ∧
    10000 * 48 * mon 24 125 6 > 24 * denom 24 125 := by decide

theorem blockPrices :
    4394 * 70854 + 14453 * 13684 < 7190 * 70854 ∧
    4394 * 70854 + 29146 * 13684 < 10030 * 70854 ∧
    719 * 1250 < 9 * 100000 ∧ 1003 * 25000 < 251 * 100000 ∧
    10 * (2 * 720 + 720 + 1004) - 3 * (720 + 720) = 27320 ∧
    683 * 1000000 = 27320 * 25000 := by decide

-- The four polynomials are cleared positive-series bounds for t equal to p over q.

def nBase (p q : Nat) : Nat := 24 * q ^ 2 + 8 * p * q + p ^ 2
def dBase (p q : Nat) : Nat := 12 * q ^ 2 + 6 * p * q + p ^ 2
def nUpper (p q : Nat) : Nat := 5 * (24 * q - p) * nBase p q + 8 * p ^ 3
def nUpperDen (p q : Nat) : Nat := 120 * q ^ 2 * (24 * q - p)
def dLower (p q : Nat) : Nat := 12 * q * dBase p q + p ^ 3
def dUpper (p q : Nat) : Nat := 3 * (20 * q - p) * dBase p q + 5 * p ^ 3
def dUpperDen (p q : Nat) : Nat := 36 * q ^ 2 * (20 * q - p)

theorem endpointSeries :
    19133 ^ 2 = 366071689 ∧ 76533 ^ 2 = 5857300089 ∧
    10 ^ 9 * nUpper 366071689 2500000000 < 1049711724 * nUpperDen 366071689 2500000000 ∧
    10 ^ 9 * dLower 366071689 2500000000 > 1075022920 * 144 * 2500000000 ^ 3 ∧
    10 ^ 9 * nBase 5857300089 40000000000 > 1049704270 * 24 * 40000000000 ^ 2 ∧
    10 ^ 9 * dUpper 5857300089 40000000000 < 1075025090 * dUpperDen 5857300089 40000000000 ∧
    19133 * 1049711724 * 10 ^ 7 < 1868253 * 100000 * 1075022920 ∧
    76533 * 1049704270 * 10 ^ 7 > 1868257 * 400000 * 1075025090 := by decide

def scale : Nat := 25000
def charge : Nat := 683

theorem exponentialBracket :
    24 * 10 ^ 7 * (6 * scale ^ 3 + 3 * charge ^ 2 * scale - (6 * charge * scale ^ 2 + charge ^ 3)) >
      1868253 * 125 * 6 * scale ^ 3 ∧
    24 * 10 ^ 7 * (24 * scale ^ 4 + 12 * charge ^ 2 * scale ^ 2 + charge ^ 4 -
      (24 * charge * scale ^ 3 + 4 * charge ^ 3 * scale)) <
      1868257 * 125 * 24 * scale ^ 4 := by decide

theorem chargedFalsifier :
    15 * 500 > 97 * 77 ∧
    100 * (ordinary 97 500 - 48 * mon 97 500 6) > 19 * denom 97 500 ∧
    5 * (2 * ordinary 97 500 - 48 * mon 97 500 6) > 2 * denom 97 500 ∧
    2000 * neutral 97 500 > 11 * denom 97 500 ∧
    125 * marked 97 500 > 2 * denom 97 500 ∧
    97 * 26 * 5 > 500 * 25 ∧
    12 * 21 * 100 + 2 * 8000 - 17 > 40000 := by decide

end ForestChecks

#print axioms ForestChecks.cubeArithmetic
#print axioms ForestChecks.forestEntropy
#print axioms ForestChecks.returnBounds
#print axioms ForestChecks.spectralArithmetic
#print axioms ForestChecks.walkPrices
#print axioms ForestChecks.blockPrices
#print axioms ForestChecks.endpointSeries
#print axioms ForestChecks.exponentialBracket
#print axioms ForestChecks.chargedFalsifier
