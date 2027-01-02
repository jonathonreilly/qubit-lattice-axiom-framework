namespace R2456.ZilchPlane

set_option maxRecDepth 8192
set_option maxHeartbeats 3000000

def d (a b : Nat) : Int := if a == b then 1 else 0
def eps (i j k : Nat) : Int :=
  d i 1*(d j 2*d k 3-d j 3*d k 2)+d i 2*(d j 3*d k 1-d j 1*d k 3)+d i 3*(d j 1*d k 2-d j 2*d k 1)
-- [e_j]_x in the row a and column b
def X (j a b : Nat) : Int := eps a j b
-- m and its displacement derivative, both times four, at -e_0-e_3
def m (a b : Nat) : Int := -X 3 a b
def dm (j a b : Nat) : Int := X j a b + 2 * (d j 0 + d j 3) * m a b

-- Both unchanged displacements are unit axes u.
def N (sg : Int) (u a b : Nat) : Int :=
  (2*d u 0-1)*d a b+2*d u a*d u b+2*sg*d u 0*X u a b
def k (sg : Int) (u a b : Nat) : Int := -N sg u a b
def dk (sg : Int) (u j a b : Nat) : Int :=
  -((4*d u 0*d j 0 - 2*d u j)*d a b + 2*(d j a*d u b + d u a*d j b)
     + 2*sg*(d j 0*X u a b + d u 0*X j a b)) + 6*d u j*N sg u a b
def n := k 1 0
def p := k (-1) 3
def dn := dk 1 0
def dp := dk (-1) 3

-- Derivatives in the individual slots (the other two vertices are 11).
-- The factor four from m remains.
def A (j a b : Nat) : Int :=
  n 1 1 * (dm j a 1 * p 1 b - m a 1 * dp j 1 b)
def B (j a b : Nat) : Int :=
  p 1 1 * (-dm j 1 a * n b 1 + m 1 a * dn j b 1)
def C (j a b : Nat) : Int :=
  m 1 1 * (-dn j 1 a * p b 1 + n 1 a * dp j b 1)
abbrev Arr := Nat → Nat → Nat → Int
def h (F : Arr) (j a b : Nat) : Int := F j a b + F j b a
def row (F : Arr) := [h F 1 3 1,h F 2 3 2,h F 0 1 2,h F 3 3 3,h F 3 1 1,h F 3 2 2]
def out (F : Arr) (sg : Int) :=
  2*(h F 1 3 1 + h F 2 3 2 - sg*h F 0 1 2) + h F 3 3 3 - h F 3 1 1 - h F 3 2 2

theorem one : row A = [0,0,2,0,0,0] := by decide +kernel
#print axioms one
theorem two : row B = [0,2,6,0,0,-4] := by decide +kernel
#print axioms two
theorem three : row C = [0,0,0,0,0,0] := by decide +kernel
#print axioms three
theorem response : out A 1 + out B 1 + out C (-1) = -8 := by decide +kernel
#print axioms response

theorem moduleCounts : 4*6=3*8 ∧ 16+8+8+16=2*3*8 ∧
    3*(2*3/2+1)=12 ∧ (3+1)*(3+2)/2*3-6=24 ∧
    3*(2+1)*(2+2)/2-3=15 ∧ 2*(3+3)+3*3=21 := by decide +kernel
#print axioms moduleCounts

end R2456.ZilchPlane
