namespace R2456.FlipAxisB
set_option maxHeartbeats 0
set_option maxRecDepth 50000
structure G where
 a : Int
 b : Int
 deriving DecidableEq
def r (x : Int) : G := ⟨x,0⟩
def I : G := ⟨0,1⟩
instance : Add G := ⟨fun x y => ⟨x.a+y.a,x.b+y.b⟩⟩
instance : Neg G := ⟨fun x => ⟨-x.a,-x.b⟩⟩
instance : Sub G := ⟨fun x y => x + -y⟩
instance : Mul G := ⟨fun x y => ⟨x.a*y.a-x.b*y.b,x.a*y.b+x.b*y.a⟩⟩
def base : Int := 2^48
def z0 := base
def y0 := base^10
def z := r z0
def y := r y0
def slot : Int := base^40
def l := r slot
def w := r (slot^7)
def get (k : Nat) (x : Int) : Int :=
 let p := slot^k
 ((x+p/2)/p + slot/2)%slot - slot/2
def cf (x : G) (i j : Nat) : G := ⟨get (i+7*j) x.a,get (i+7*j) x.b⟩
def eps (a b c : Nat) : Int :=
 (Int.ofNat b - Int.ofNat a)*(Int.ofNat c - Int.ofNat a)*(Int.ofNat c - Int.ofNat b)/2
def one := r 1
def S (i : Nat) : G :=
 if i == 1 then one-l*l else if i == 2 then I*(one+l*l) else r 2*l
def X (k : Nat) (a b : G) : G :=
 if k == 0 then I*(l*a-b)
 else if k == 1 then a-l*b
 else if k == 2 then I*(a+l*b)
 else b+l*a
def D (k : Nat) : G := X k one w
def n (k : Nat) : G := if k == 0 then one else if k == 3 then z else r 0
def rot (t u : G) (f : Nat → G) (j : Nat) : G :=
 if j == 1 then (t*t-u*u)*f 1 + r 2*t*u*f 2
 else if j == 2 then (t*t-u*u)*f 2 - r 2*t*u*f 1
 else (t*t+u*u)*f 3
def s (f : Nat → G) := f 1+f 2+f 3
def two (f : Nat → Nat → G) := s (fun a => s (f a))
def alt (f : Nat → Nat → Nat → G) : G :=
 f 1 2 3 + f 2 3 1 + f 3 1 2 - f 1 3 2 - f 3 2 1 - f 2 1 3
-- Contract the four coefficients of X_h(l,-1;w,-1) on subscript offsets (2,0).
def B (h : Nat) (f : Nat → Nat → G) : G :=
 if h == 0 then I*(f 3 0-f 2 1)
 else if h == 1 then f 3 1-f 2 0
 else if h == 2 then I*(f 3 1+f 2 0)
 else -f 3 0-f 2 1
-- The factor z^2/60 here is applied outside as z^2, with the 60 cleared.
def Q (h : Nat) (P : G) : G :=
 z*z*B h (fun i j =>
    r (Int.ofNat ((1+i)*(2-j)))*(z-I)*cf P (i+1) j +
    r (Int.ofNat ((6-i)*(1+j)))*(z+I)*cf P i (j+1))
def L := D 0+z*D 3
def raw (j u k : Nat) : G :=
 rot one z S j*S u*(r (-48)*L*L*n k-r 16*L*D k)
def t1 := Q 0 (s fun j => raw j j 0)
def t2 := Q 0 (alt fun j k u => raw j u k)
def t3 := alt fun h j u => Q h (raw j u 0)
def t4 := s fun h => Q h (s fun j => raw h j j)
def t5 := s fun h => Q h (s fun j => raw j h j)
def t6 := s fun h => Q h (s fun j => raw j j h)
def z2 := z0*z0
theorem first : t1 = r (512*z2^2*(28+25*z2)) := by decide +kernel
#print axioms first
theorem second : t2 = r (512*z2^2*(28+25*z2)) := by decide +kernel
#print axioms second
theorem third : t3 = r (-1536*z2^2*(7+6*z2)) := by decide +kernel
#print axioms third
theorem fourth : t4 = r 0 := by decide +kernel
#print axioms fourth
theorem fifth : t5 = r (3584*z2^2*(1+z2)*(5+3*z2)) := by decide +kernel
#print axioms fifth
theorem sixth : t6 = r (512*z2^2*(14+38*z2+21*z2^2)) := by decide +kernel
#print axioms sixth

def U (p : Nat) := rot y z S p
def V (q k : Nat) := rot one z (fun j => s fun m => S m*r (eps m j k)) q
def axis1 := z*z * (s fun h => B h (cf ((y*D 0+z*D 3)*
 (s fun p => U p*V p h + U h*V p p + U p*V h p))))
def Xb (k : Nat) (a b : G) : G :=
 if k == 1 then a-w*b
 else if k == 2 then I*(a+w*b)
 else b+w*a
def vs (a b c d : G) :=
 (y*X 0 a b+z*X 3 a b) * alt (fun p q k => U p*S k*rot one (-z) (fun j => Xb j c d) q)
def axis2 := z*z*B 0 (cf (I*(vs one (r 0) (r 0) one-vs (r 0) one one (r 0))))
theorem volA : axis1 = r (16*z2^2*(-2*y0^2-4*z2+y0^3+3*y0*z2)) := by decide +kernel
#print axioms volA
theorem volB : axis2 = r (16*z2^2*(-y0+2*y0^2+2*z2-y0*z2)) := by decide +kernel
#print axioms volB
end R2456.FlipAxisB
