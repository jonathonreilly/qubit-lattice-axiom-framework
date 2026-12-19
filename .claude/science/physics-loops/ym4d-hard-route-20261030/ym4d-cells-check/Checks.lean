import Init

set_option autoImplicit false
set_option maxRecDepth 4096
set_option maxHeartbeats 4000000

namespace CellsCheck

-- These decisions check finite rational inequalities only.
-- The Haar identities, Bessel tail estimate and majorant comparisons are on paper.
def factorial (n : Nat) : Nat :=
  match n with
  | 0 => 1
  | k + 1 => (k + 1) * factorial k

def term (n k : Nat) (h : Rat) : Rat :=
  h ^ (n + 2*k) / ((factorial k * factorial (n+k) : Nat) : Rat)

def sumFive (n : Nat) (h : Rat) : Rat :=
  (List.range 5).foldl (fun (s : Rat) (k : Nat) => s + term n k h) 0

def upper (n : Nat) (h : Rat) : Rat := sumFive n h + 2 * term n 5 h

def rLower (j : Nat) (beta : Rat) : Rat :=
  sumFive (j+1) (beta/2) / upper 1 (beta/2)

def rUpper (j : Nat) (beta : Rat) : Rat :=
  upper (j+1) (beta/2) / sumFive 1 (beta/2)

-- Bounds on the finite Bessel brackets and three dressing constants at 3/5.
def branchLB : Rat := (1 + 4*(1095/1000000 : Rat)/(3/20))^3

theorem radiusInputs :
    (14779/100000 : Rat) < rLower 1 (3/5) ∧
    (1467/100000 : Rat) < rLower 2 (3/5) ∧
    (1095/1000000 : Rat) < rLower 3 (3/5) ∧
    (65/1000000 : Rat) < rLower 4 (3/5) ∧
    (81883/100000 : Rat) <
      branchLB*(2/3 + (16/3)*(1467/100000)/(1-5*(1467/100000))) ∧
    (331/100000 : Rat) <
      12*(1467/100000 : Rat)^2*branchLB^2/(1-5*(1467/100000)) ∧
    (5775/100000 : Rat) <
      (3*(1467/100000 : Rat)+3*(1095/1000000)+20*(65/1000000))*branchLB^2 := by
  decide +kernel

-- Bounds on four times the fourth power of the two finite Bessel brackets.
theorem squareBracket :
    (1429124226/10^12 : Rat) < 4 * (rLower 1 (557/1000))^4 ∧
    4 * (rUpper 1 (557/1000))^4 < (1429124227/10^12 : Rat) := by
  decide +kernel

-- The second and tenth coordinate moment arithmetic, after clearing denominators.
theorem momentPrices :
    4 < (8 : Nat) ∧ 945*512 = 21*(4*6*8*10*12 : Nat) ∧
    512 < (21*32 : Nat) := by
  decide +kernel

abbrev Pair := Nat × Nat
def grid : Nat := 100000
def den : Nat := grid^2
def precision : Nat := 10^16

-- e and y have common denominator den. v has denominator den^3.
def edgeNum (p : Pair) : Nat := 14779*(grid+p.1)
def childNum (p : Pair) : Nat := 81883*p.2
def dressNum (p : Pair) : Nat := childNum p + 331*grid
def vNum (p : Pair) : Nat :=
  5*edgeNum p*(den+dressNum p)*(grid+5775)^2

-- The return value divided by precision is a lower bound for the term.
def mono (weight e degree factor divisor : Nat) : Nat :=
  precision*weight*e^degree*factor/(den^degree*divisor)

def shortPrice (e : Nat) : Nat := mono 48 e 4 1 1 + mono 528 e 6 1 1

def otherPrice (p : Pair) : Nat :=
  let e : Nat := edgeNum p
  let x : Nat := vNum p
  let d : Nat := den^3
  let tail : Nat := precision*240*x^38/(3125*d^36*(d^2-x^2))
  mono 192 e 4 (childNum p) den + mono 3168 e 6 (dressNum p) den
    + mono 432 e 6 5775 grid + mono 9168 e 8 1 1 + tail

def stepOK (p q : Pair) : Bool :=
  let other : Nat := otherPrice p
  decide (vNum p < den^3 ∧
    precision*q.1 ≤ grid*(shortPrice (14779*grid) + other) ∧
    precision*q.2 ≤ grid*(shortPrice (edgeNum p) + other))

def follows (p : Pair) (rows : List Pair) : Bool :=
  match rows with
  | [] => true
  | q :: qs => stepOK p q && follows q qs

-- Bounds for alpha and the rooted-tree witness in units of 1/100000.
def finalPair : Pair := (15000,15000)
def rows : List Pair :=
  [(3105,3105), (3741,4149), (4099,4597), (4334,4883),
   (4520,5103), (4688,5298), (4858,5493), (5054,5713),
   (5310,5999), (5710,6437), (6522,7309), (9341,10253), finalPair]

-- Checks every adjacent lower-bound comparison and the final ratio above one.
theorem forcedRadius :
    follows (0,0) rows = true ∧
    vNum finalPair * 12800000000000000000 = den^3 * 13705004898480696953 ∧
    den^3 < vNum finalPair := by
  decide +kernel

end CellsCheck

#print axioms CellsCheck.radiusInputs
#print axioms CellsCheck.squareBracket
#print axioms CellsCheck.momentPrices
#print axioms CellsCheck.forcedRadius
