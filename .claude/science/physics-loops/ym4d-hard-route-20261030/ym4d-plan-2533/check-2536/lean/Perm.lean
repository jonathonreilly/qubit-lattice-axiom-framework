import Std

/- Check 2536. Representation claim behind PLAN (5): under the 384 signed permutations of the four axes acting on two-forms,
   Sym^2 of the six faces contains the trivial representation exactly once (the action density P) and the off-diagonal
   symmetric tensors exactly once (so the family r^4 T_ab, a≠b, is ONE scalar times S_ab). Character sums. -/
namespace Perm2536

def perms : List (List Nat) :=
  (List.range 256).filterMap fun n =>
    let p := [n % 4, n/4 % 4, n/16 % 4, n/64 % 4]
    if p.Nodup then some p else none
def signs : List (List Int) :=
  (List.range 16).map fun n => [1-2*((n%2 : Nat):Int), 1-2*((n/2%2 : Nat):Int), 1-2*((n/4%2 : Nat):Int), 1-2*((n/8%2 : Nat):Int)]
def pairs : List (Nat × Nat) := [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
def fixes (p : List Nat) (x : Nat × Nat) : Bool := p.getD x.1 9 == x.1 && p.getD x.2 9 == x.2
def swaps (p : List Nat) (x : Nat × Nat) : Bool := p.getD x.1 9 == x.2 && p.getD x.2 9 == x.1
def sg (s : List Int) (x : Nat × Nat) : Int := s.getD x.1 0 * s.getD x.2 0
/-- trace on two-forms -/
def chi2 (p : List Nat) (s : List Int) : Int :=
  pairs.foldl (fun t x => t + sg s x * ((if fixes p x then 1 else 0) - (if swaps p x then 1 else 0))) 0
/-- trace on off-diagonal symmetric tensors -/
def chiOff (p : List Nat) (s : List Int) : Int :=
  pairs.foldl (fun t x => t + sg s x * ((if fixes p x then 1 else 0) + (if swaps p x then 1 else 0))) 0
def sqP (p : List Nat) : List Nat := (List.range 4).map fun a => p.getD (p.getD a 9) 9
def sqS (p : List Nat) (s : List Int) : List Int := (List.range 4).map fun a => s.getD a 0 * s.getD (p.getD a 9) 0
/-- twice the trace on Sym^2 of two-forms -/
def chiSym (p : List Nat) (s : List Int) : Int := chi2 p s * chi2 p s + chi2 (sqP p) (sqS p s)
def total (f : List Nat → List Int → Int) : Int :=
  perms.foldl (fun t p => signs.foldl (fun u s => u + f p s) t) 0

theorem size : perms.length * signs.length = 384 := by decide +kernel
#print axioms size
/-- multiplicities: 1 for the trivial, 1 for the off-diagonal family, and that family is irreducible. No linear invariants. -/
theorem multiplicities :
    total chiSym = 2*384*1 ∧ total (fun p s => chiOff p s * chiSym p s) = 2*384*1 ∧
    total (fun p s => chiOff p s * chiOff p s) = 384 ∧ total chi2 = 0 := by
  decide +kernel
#print axioms multiplicities

end Perm2536
