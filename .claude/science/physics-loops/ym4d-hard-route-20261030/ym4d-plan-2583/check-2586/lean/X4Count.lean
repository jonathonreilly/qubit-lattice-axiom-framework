import Std
/-! Check 2586.  Finite core of (X4), computed from the lattice curl square itself.
H = d^* d on one-cochains of Z^4 (one colour).  A cell is a natural number
`dir + 4*(x0 + 16*x1 + 256*x2 + 4096*x3)`, coordinates shifted by 8, so that every path used
here (at most four steps) stays inside the digits.  Vectors are lists of (cell, coefficient);
repeated cells are allowed, all quantities below are bilinear. -/
namespace Check2586

def stepUp (m : Nat) (c : Nat) : Nat := c + 4 * 16 ^ m
def stepDn (m : Nat) (c : Nat) : Nat := c - 4 * 16 ^ m
def turn (m c : Nat) : Nat := c / 4 * 4 + m
def other (n : Nat) : List Nat := [0, 1, 2, 3].filter (fun m => !(m == n))

/-- `H` on the unit vector at a cell of direction `n`:
`6` on the cell, `-1` on its six transverse neighbours, and for each other direction `m`
the four entries of `-(tau_m tau_n^{-1} - tau_n^{-1} - tau_m + 1)`. -/
def Hcell (c : Nat) : List (Nat × Int) :=
  let n := c % 4
  (c, 6) :: (other n).flatMap (fun m =>
    [(stepUp m c, -1), (stepDn m c, -1),
     (turn m (stepUp n (stepDn m c)), -1), (turn m (stepUp n c), 1),
     (turn m (stepDn m c), 1), (turn m c, -1)])

def H (v : List (Nat × Int)) : List (Nat × Int) :=
  v.flatMap (fun p => (Hcell p.1).map (fun q => (q.1, p.2 * q.2)))

def coef (c : Nat) (v : List (Nat × Int)) : Int :=
  v.foldl (fun s q => if Nat.beq q.1 c then s + q.2 else s) 0
def dot (u v : List (Nat × Int)) : Int := u.foldl (fun s p => s + p.2 * coef p.1 v) 0

def origin : Nat := 4 * (8 + 16 * 8 + 256 * 8 + 4096 * 8)
def cell (n : Nat) : Nat := origin + n
def odd (c : Nat) : Bool :=
  let x := c / 4
  (x % 16 + x / 16 % 16 + x / 256 % 16 + x / 4096 % 16) % 2 == 1
/-- Pinching to the direction and the parity of the starting cell. -/
def pinch (n : Nat) (v : List (Nat × Int)) : List (Nat × Int) :=
  v.filter (fun p => p.1 % 4 == n && !(odd p.1))

def e (n : Nat) : List (Nat × Int) := [(cell n, 1)]
def dirs : List Nat := [0, 1, 2, 3]
def total (f : Nat → Int) : Int := dirs.foldl (fun s n => s + f n) 0

/-- Symmetry of the rows used, on all cells reached in one step. -/
theorem symm_one : dirs.all (fun n => (Hcell (cell n)).all (fun q =>
    coef (cell n) (Hcell q.1) == coef q.1 (Hcell (cell n)))) = true := by decide +kernel
#print axioms symm_one

/-- `D H = 6 I`: no other cell of the same direction and parity in the first row. -/
theorem pinch_one : dirs.all (fun n => pinch n (Hcell (cell n)) == [(cell n, 6)]) = true := by
  decide +kernel
#print axioms pinch_one

/-- Traces over the four directions: `4*54`, `4*528`. -/
theorem traces : total (fun n => dot (H (e n)) (H (e n))) = 4 * 54 ∧
    total (fun n => dot (H (e n)) (H (H (e n)))) = 4 * 528 := by decide +kernel
#print axioms traces

/-- `tr (D H^2)^2`, summed over the four directions: `4*2982`. -/
theorem pinched_square :
    total (fun n => dot (pinch n (H (H (e n)))) (pinch n (H (H (e n))))) = 4 * 2982 := by
  decide +kernel
#print axioms pinched_square

/-- The linear coefficient of (X4) per component is `-528 + 2982/6 = -31`, and the return's bound
of the quadratic part keeps the total below `-20` at `eps = 1/4096`. -/
theorem coefficient : (6 * (-528) + 2982 : Int) = 6 * (-31) ∧
    (-31) * 4096 + 24 ^ 2 * 54 < (-20 : Int) * 4096 := by decide +kernel
#print axioms coefficient

end Check2586
