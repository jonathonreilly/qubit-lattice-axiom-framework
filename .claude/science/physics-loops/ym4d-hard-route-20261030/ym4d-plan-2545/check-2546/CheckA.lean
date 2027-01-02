import Std
/-! Row 2546, check 0.  Incidence on the periodic lattice 3^4, by enumeration.  Point p = a+3b+9c+27d,
time is direction 3, link code 4p+m.  Links based at the origin; the rest by translation. -/
namespace CheckA
def cnt (P : Nat → Bool) (n : Nat) : Nat := Nat.rec 0 (fun k r => (bif P k then 1 else 0) + r) n
def all (P : Nat → Bool) (n : Nat) : Bool := Nat.rec true (fun k r => (P k) && r) n
def w (m : Nat) : Nat := 3 ^ m
def sh (p m : Nat) : Nat := bif (p / w m) % 3 == 2 then p - 2 * w m else p + w m
def lk (p m : Nat) : Nat := 4 * p + m
def dm (k : Nat) : Nat := bif k == 2 then 1 else bif k == 4 then 1 else bif k == 5 then 2 else 0
def dn (k : Nat) : Nat := bif k == 0 then 1 else bif k == 1 then 2 else bif k == 2 then 2 else 3
-- the four links of plaquette number q = 6p+k
def e1 (q : Nat) : Nat := lk (q/6) (dm (q%6))
def e2 (q : Nat) : Nat := lk (sh (q/6) (dm (q%6))) (dn (q%6))
def e3 (q : Nat) : Nat := lk (sh (q/6) (dn (q%6))) (dm (q%6))
def e4 (q : Nat) : Nat := lk (q/6) (dn (q%6))
def has (q l : Nat) : Bool := e1 q == l || e2 q == l || e3 q == l || e4 q == l
def temporal (q : Nat) : Bool := dn (q%6) == 3
def row (l : Nat) : Nat := l / 4 / 27
def isSpatial (l : Nat) : Bool := !(l % 4 == 3)

theorem spatial_incidence :
    cnt (fun q => has q (lk 0 0) && !temporal q) 486 = 4 ∧
    cnt (fun q => has q (lk 0 1) && !temporal q) 486 = 4 ∧
    cnt (fun q => has q (lk 0 2) && !temporal q) 486 = 4 := by decide +kernel
#print axioms spatial_incidence
theorem temporal_incidence :
    cnt (fun q => has q (lk 0 0) && temporal q) 486 = 2 ∧
    cnt (fun q => has q (lk 0 1) && temporal q) 486 = 2 ∧
    cnt (fun q => has q (lk 0 2) && temporal q) 486 = 2 := by decide +kernel
#print axioms temporal_incidence
/-- all 486 plaquettes have four different edges -/
theorem distinct_edges : all (fun q => !(e1 q == e2 q) && !(e1 q == e3 q) && !(e1 q == e4 q) &&
    !(e2 q == e3 q) && !(e2 q == e4 q) && !(e3 q == e4 q)) 486 = true := by decide +kernel
#print axioms distinct_edges
/-- a spatial plaquette lies in one row and has only spatial links; a temporal plaquette has one
spatial link in its base row, one in the next row, and two time bonds based in its base row -/
theorem slices : all (fun q => let r := q/6/27
    bif temporal q then isSpatial (e1 q) && row (e1 q) == r && isSpatial (e3 q) && row (e3 q) == (r+1)%3 &&
        !isSpatial (e2 q) && row (e2 q) == r && !isSpatial (e4 q) && row (e4 q) == r
    else isSpatial (e1 q) && isSpatial (e2 q) && isSpatial (e3 q) && isSpatial (e4 q) &&
        row (e1 q) == r && row (e2 q) == r && row (e3 q) == r && row (e4 q) == r) 486 = true := by decide +kernel
#print axioms slices
end CheckA
