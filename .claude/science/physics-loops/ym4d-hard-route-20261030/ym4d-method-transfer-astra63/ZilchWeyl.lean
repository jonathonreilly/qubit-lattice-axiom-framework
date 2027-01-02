namespace R2456.ZilchWeyl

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

-- Traceless diagonal contractions P,P,Q at the three vertices.
def u (a : Nat) : Int := d a 1-d a 2
def v (a : Nat) : Int := d a 1+d a 2-2*d a 3
def sm (f : Nat → Int) := f 1+f 2+f 3
def fA (a b : Nat) : Int :=
  sm fun i => u i * sm fun j => v j * n i j * (dm 0 a i * p j b - m a i * dp 0 j b)
def fB (a b : Nat) : Int :=
  sm fun i => u i * sm fun j => v j * p j i * (-dm 0 i a * n b j + m i a * dn 0 b j)
def fC (l a b : Nat) : Int :=
  sm fun i => u i * sm fun j => u j * m i j * (-dn l j a * p b i + n j a * dp l b i)
def A := fA 1 2 + fA 2 1
def B := fB 1 2 + fB 2 1
def C (l a b : Nat) := fC l a b + fC l b a
def sp := sm fun a => C a a 3
def tr := sm fun a => C 3 a a

theorem first : A = 4 := by decide +kernel
#print axioms first
theorem second : B = 12 := by decide +kernel
#print axioms second
theorem third : [C 1 1 3, C 2 2 3, C 3 3 3, C 3 1 1, C 3 2 2] = [2,2,0,-4,-4] := by decide +kernel
#print axioms third
theorem sum : -2*A-2*B+2*sp-tr = -16 := by decide +kernel
#print axioms sum
end R2456.ZilchWeyl
