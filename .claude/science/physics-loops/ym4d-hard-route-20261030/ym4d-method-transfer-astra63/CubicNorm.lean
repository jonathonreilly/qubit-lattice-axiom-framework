namespace R2456.CubicNorm
-- For l=w=e0, component x1 of the vector contraction for D2.
-- Just the imaginary coefficients before multiplication by i.
def d (x y : Nat) : Int := if x == y then 1 else 0
def eps (i j k : Nat) : Int :=
  d i 1*(d j 2*d k 3-d j 3*d k 2)+d i 2*(d j 3*d k 1-d j 1*d k 3)+d i 3*(d j 1*d k 2-d j 2*d k 1)
def nr (k a b : Nat) : Int :=
 if a == 0 then d b k else if b == 0 then -d a k else -eps a b k
theorem chiral :
  -(nr 3 2 1 - (-nr 1 0 1 + nr 2 3 1)) = -3 := by decide +kernel
#print axioms chiral
-- Null-spinor complex arithmetic using Int pairs.
abbrev Z := Int × Int
def xx (m i j : Nat) : Z :=
 if m == 0 then (0,d i 1*d j 0-d i 0*d j 1)
 else if m == 1 then (d i 0*d j 0-d i 1*d j 1,0)
 else if m == 2 then (0,d i 0*d j 0+d i 1*d j 1)
 else (d i 1*d j 0+d i 0*d j 1,0)
def conjSign (m i j : Nat) : Bool :=
 let z := xx m i j
 let a := xx m (1-i) (1-j)
 let s : Int := (-1)^(i+j)
 s*a.1 == -z.1 && s*a.2 == z.2
theorem conjugate :
  ([0,1,2,3].all fun m => [0,1].all fun i => [0,1].all fun j => conjSign m i j) = true := by decide +kernel
#print axioms conjugate
def aa : Nat := 2
def la : Nat := 2*1*3*2*aa
def laa : Nat := 2*2*4*2*la
def y9 : Nat := 9*aa*laa+16*2*la*la
def d1 : Nat := la*2
def d2 : Nat := la*aa*(1+2)
theorem norm :
 [la,laa,y9,d1,d2] = [24,768,9*3584,48,144] := by decide +kernel
#print axioms norm
theorem polarization :
  2*7*3 = 24*7/4 ∧ 6*2*2 = 24 ∧
  16*6*2 = 8*24 ∧ (2*3+2*4)*12 = 7*24 ∧
  3+4=7 ∧ 2*3=6 ∧ 3*7*4=7*12 := by decide +kernel
#print axioms polarization
theorem kappa :
  8*35*d1*112*9 = 5*7*12*y9 ∧
  8*7*d2*112*9 = 3*7*12*y9 := by decide +kernel
#print axioms kappa
theorem coefficient :
 (5*35+3*7)*96 = 2*7*112*12 ∧
 4*7*5*5*192 = 25*4*12*112 ∧
 25*96 = 7*192 + 11*96 ∧ 192=4^2*12 ∧ 2*12*2=48 := by decide +kernel
#print axioms coefficient
end R2456.CubicNorm
