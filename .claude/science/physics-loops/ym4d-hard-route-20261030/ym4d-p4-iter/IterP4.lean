import Init

/- Finite checks for the hand argument in FINISH row 2071. -/
namespace IterP4

structure Quat where
  r : Int
  i : Int
  j : Int
  k : Int

def mul (a b : Quat) : Quat :=
  ⟨a.r*b.r - a.i*b.i - a.j*b.j - a.k*b.k,
   a.r*b.i + a.i*b.r + a.j*b.k - a.k*b.j,
   a.r*b.j - a.i*b.k + a.j*b.r + a.k*b.i,
   a.r*b.k + a.i*b.j - a.j*b.i + a.k*b.r⟩

def dot (a b : Quat) : Int := a.r*b.r + a.i*b.i + a.j*b.j + a.k*b.k

def basis : List Quat :=
  [⟨1,0,0,0⟩, ⟨0,1,0,0⟩, ⟨0,0,1,0⟩, ⟨0,0,0,1⟩]

def rotatedTrace (a b : Quat) (u v : Int) : Int :=
  dot (mul (mul ⟨u,v,0,0⟩ a) ⟨u,-v,0,0⟩) b

abbrev Coeffs := Int × Int × Int

/-- Coefficients in the order u², uv, v² for the homogeneous quadratic. -/
def coefficients (a b : Quat) : Coeffs :=
  let first := rotatedTrace a b 1 0
  let last := rotatedTrace a b 0 1
  (first, rotatedTrace a b 1 1 - first - last, last)

theorem magneticSecondHarmonic :
    basis.map (fun (a : Quat) => basis.map (fun (b : Quat) => coefficients a b)) =
      [[(1,0,1), (0,0,0), (0,0,0), (0,0,0)],
       [(0,0,0), (1,0,1), (0,0,0), (0,0,0)],
       [(0,0,0), (0,0,0), (1,0,-1), (0,2,0)],
       [(0,0,0), (0,0,0), (0,-2,0), (1,0,-1)]] := by
  decide +kernel

def speedSquares (parents height : Nat) : Int :=
  (List.range parents).foldl (fun (total : Int) (index : Nat) =>
    let speed : Int := (height : Int) * (2 * (index : Int) + 1 - (parents : Int))
    total + speed * speed) 0

theorem stackChecks :
    speedSquares 4 1 = 20 ∧ speedSquares 2 2 = 8 ∧
    (List.range 25).all (fun (m : Nat) =>
      decide (3 * speedSquares m 1 = (m : Int) * ((m : Int)^2 - 1))) = true := by
  decide +kernel

theorem normalizedMargins :
    (1/24 - 1/96 : Rat) = 1/32 ∧
    (3/4 : Rat) = 2/3 + 1/12 ∧ (7/32 : Rat) < 1/4 := by
  decide +kernel

#print axioms magneticSecondHarmonic
#print axioms stackChecks
#print axioms normalizedMargins

end IterP4
