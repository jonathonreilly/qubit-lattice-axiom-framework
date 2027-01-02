import Init

/- Final integer arithmetic for the depth-one bulk comparison.
   The five word sums, the four contour bounds and the neutral interval
   enter as data. The determinant and contour computations have separate
   proof obligations. This file uses kernel reduction via by decide. -/
namespace Row1920Arithmetic

set_option maxRecDepth 20000
set_option maxHeartbeats 0

structure Grid where
  size : Nat
  representatives : Nat
  words : List (Int × Int)
  errorNano : Int
  lowerNano : Int
  upperNano : Int

def unit : Int := 1000000000

def sectorPrice (q inv hsX hsXY hsM hsE traceFactor : Int) : Int :=
  traceFactor * inv * hsE +
    inv^2 * (hsM^2 + 4*q*hsM*hsX + 2*q^2*hsX^2 + 2*q*hsXY*hsX)

def contourPrice (m : Nat) : Int :=
  let q3 : Int := (m*3/2 : Nat)
  let q9 : Int := (m*9/2 : Nat)
  sectorPrice q3 49994 5 1 6 5 3 + 2*sectorPrice q3 991 3 1 0 1 2 +
    sectorPrice q9 70000 5 1 6 6 3 + 2*sectorPrice q9 6121 3 1 1 2 2

def passes (g : Grid) : Bool :=
  let h := g.size/2
  let reps := (h*(h+1)/2)^2
  let weight : Int := (h^4 : Nat)
  let divisor := unit*weight
  let sumLo := g.words.foldl (fun (s : Int) p => s+p.1) 0
  let sumHi := g.words.foldl (fun (s : Int) p => s+p.2) 0
  let t := 64*contourPrice g.size*(2 : Int)^g.size
  let d := (7 : Int)^g.size-8*(2 : Int)^g.size
  let base := divisor*59049
  let lo := sumLo*unit*59049-8*divisor*unit+487564*base
  let hi := sumHi*unit*59049-8*divisor*unit+487703*base
  let den := base*d
  let loScaled := lo*d-t*unit*base
  let hiScaled := hi*d+t*unit*base
  g.words.all (fun w => decide (w.1 ≤ w.2)) &&
    decide (g.size % 2 = 0 ∧ reps = g.representatives ∧ g.words.length = 5 ∧
      0 < den ∧ g.lowerNano ≤ g.upperNano ∧
      (g.errorNano-1)*d < t*unit ∧ t*unit ≤ g.errorNano*d ∧
      g.lowerNano*den ≤ loScaled ∧ loScaled < (g.lowerNano+1)*den ∧
      (g.upperNano-1)*den < hiScaled ∧ hiScaled ≤ g.upperNano*den ∧
      143*unit ≤ 400*g.lowerNano ∧ 400*g.upperNano ≤ 187*unit)

def integer36 : Grid where
  size := 36
  representatives := 29241
  words := [(1680903986028,1680905176367), (49920744812731,49920747239219),
    (343302884399,343313085033), (-3936377529537,-3936368997269),
    (-447028554357,-447026473478)]
  errorNano := 11528495
  lowerNano := 441894248
  upperNano := 464951610

theorem price36 : contourPrice 36 = 6950918888623340 := by decide
theorem arithmetic36 : passes integer36 = true := by decide
#print axioms price36
#print axioms arithmetic36

def average42 : Grid where
  size := 42
  representatives := 53361
  words := [(3114082871632,3114083568908), (92484344419903,92484345762283),
    (636018043577,636022811483), (-7292619434563,-7292615511402),
    (-828174207477,-828173109440)]
  errorNano := 8515
  lowerNano := 453414314
  upperNano := 453431544

theorem price42 : contourPrice 42 = 9437356919770460 := by decide
theorem arithmetic42 : passes average42 = true := by decide
#print axioms price42
#print axioms arithmetic42

end Row1920Arithmetic
