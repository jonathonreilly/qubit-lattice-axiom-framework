import Std
/-! The hat estimates used before (K9), for radii 2 and 4, scaled by r (psi = r*phi). Claimed for all even r in the
    written proof; here only these radii: sum psi^2 >= r^5/4 and, for every step e in {-1,0,1}^3,
    sum (psi(z)-psi(z-e))^2 <= 16 r^3.  Also the reflection filling of a line for (K15). -/
namespace Hats
def psi (r : Nat) (x y z : Int) : Int := ((r - max x.natAbs (max y.natAbs z.natAbs) : Nat) : Int)
def box (r : Nat) : List Int := (List.range (2*r+3)).map fun (i : Nat) => (Int.ofNat i) - (Int.ofNat (r+1))
def sum3 (r : Nat) (f : Int → Int → Int → Int) : Int :=
  (box r).foldl (fun a x => (box r).foldl (fun b y => (box r).foldl (fun c z => c + f x y z) b) a) 0
def steps : List (Int × Int × Int) := [(1,0,0),(1,1,0),(1,-1,0),(1,1,1),(1,1,-1),(1,-1,1),(1,-1,-1),(0,1,0),(0,0,1),(0,1,1),(0,1,-1),(1,0,1),(1,0,-1)]
def good (r : Nat) : Bool :=
  decide (4 * sum3 r (fun x y z => psi r x y z ^ 2) ≥ (r^5 : Nat)) &&
  steps.all fun e => decide (sum3 r (fun x y z => (psi r x y z - psi r (x-e.1) (y-e.2.1) (z-e.2.2)) ^ 2) ≤ (16*r^3 : Nat))
theorem hats2 : good 2 = true := by decide +kernel
#print axioms hats2
theorem hats4 : good 4 = true := by decide +kernel
#print axioms hats4

/-- occupied set of a cycle of `n` cells; keep the half [j-n/2, j) and reflect it across the plane j -/
def refl (n j : Nat) (A : List Bool) : List Bool := (List.range n).map fun k =>
  let d := (j + n - 1 - k) % n
  if d < n/2 then A.getD k false else A.getD ((2*j + 2*n - 1 - k) % n) false
def fill (n : Nat) : Nat → List Bool → List Bool
  | 0, A => A
  | t+1, A => let l := ((List.range n).takeWhile fun k => A.getD k false).length
              fill n t (refl n (l % n) A)
/-- from one occupied cell the greedy reflections fill the line, for every even n up to 40 -/
theorem filling : ((List.range 20).all fun i => let n := 2*(i+1)
    (fill n 8 ((List.range n).map (· == 0))).all id) = true := by decide +kernel
#print axioms filling
def cnt (A : List Bool) : Nat := (A.filter id).length
def other (n j : Nat) (A : List Bool) : List Bool := refl n ((j + n/2) % n) A
/-- |A+| + |A-| = 2|A| for every subset of a cycle of 8 cells and every plane -/
theorem balance : ((List.range 256).all fun c => let A := (List.range 8).map fun k => c / 2^k % 2 == 1
    (List.range 8).all fun j => cnt (refl 8 j A) + cnt (other 8 j A) == 2 * cnt A) = true := by decide +kernel
#print axioms balance
end Hats
