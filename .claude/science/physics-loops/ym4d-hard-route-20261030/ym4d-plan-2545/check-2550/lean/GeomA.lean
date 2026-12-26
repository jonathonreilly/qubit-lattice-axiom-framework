import Std
/-! Finite geometry behind 14 partners, base sites one step apart, and the decorated torus of (K15).
    Everything is an enumeration; no statement about a general side is made here. -/
namespace GeomA
def co (n s c : Nat) : Nat := (s / n ^ c) % n
def put (n s c v : Nat) : Nat := s - co n s c * n ^ c + (v % n) * n ^ c
def up (n s c : Nat) : Nat := put n s c (co n s c + 1)
/-- links of the spatial plaquette at `s` in the plane `(i,j)`; link code `3*site+direction` -/
def plaq (n s i j : Nat) : List Nat := [3*s+i, 3*up n s i+j, 3*up n s j+i, 3*s+j]
def planes3 : List (Nat × Nat) := [(0,1),(0,2),(1,2)]
def allPlaq (n : Nat) : List (List Nat) :=
  (List.range (n^3)).flatMap fun s => planes3.map fun p => plaq n s p.1 p.2
/-- plaquettes through each link of row k, and partners in them counted with multiplicity -/
theorem partners : ((List.range (3*4^3)).all fun l =>
    let ps := (allPlaq 4).filter fun q => q.contains l
    ps.length == 4 && (ps.map fun q => (q.filter (· != l)).length).sum == 12) = true := by decide +kernel
#print axioms partners
def near (n a b : Nat) : Bool := (List.range 3).all fun c =>
  let d := (co n a c + n - co n b c) % n; d == 0 || d == 1 || d == n-1
/-- base sites of any two links of one spatial plaquette are at sup distance at most one -/
theorem baseSites : ((allPlaq 5).all fun q => q.all fun a => q.all fun b => near 5 (a/3) (b/3)) = true := by
  decide +kernel
#print axioms baseSites

/-! Decorated torus of (K15), one coordinate at a time. A cube has lower corner k in each coordinate. In a direction of the
    plaquette plane the plaquette keeps the base k. In another direction it sits at k+o or, for odd k, at k+1-o.
    Cubes and plaquettes are products over the four coordinates, so multiplicities multiply: 2*2*1*1 = 4 or 0. -/
def off (n o k : Nat) : Nat := (k + (if k % 2 == 0 then o else 1 - o)) % n
theorem twoFold : ((List.range 12).all fun i => let n := 2*(i+1)
    [0,1].all fun o => (List.range n).all fun s =>
      let m := ((List.range n).filter fun k => off n o k == s).length
      m == 0 || m == 2) = true := by decide +kernel
#print axioms twoFold
/-- reflecting the cube across the integer plane j (k to 2j-1-k) reflects the off-plane position (s to 2j-s) -/
theorem consistent : ((List.range 12).all fun i => let n := 2*(i+1)
    [0,1].all fun o => (List.range n).all fun j => (List.range n).all fun k =>
      off n o ((2*j + 2*n - 1 - k) % n) == (2*j + 2*n - off n o k) % n) = true := by decide +kernel
#print axioms consistent
theorem quarter : 2*2*1*1 = (4 : Nat) := by decide
#print axioms quarter
end GeomA
