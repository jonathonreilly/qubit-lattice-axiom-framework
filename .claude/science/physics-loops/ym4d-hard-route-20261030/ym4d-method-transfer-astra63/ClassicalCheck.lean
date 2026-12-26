namespace R2456.ClassicalCheck
-- Z sign components, no summing over cyclic indices externally.
def d (x y : Nat) : Int := if x == y then 1 else 0
def eps (i j k : Nat) : Int :=
  d i 1*(d j 2*d k 3-d j 3*d k 2)+d i 2*(d j 3*d k 1-d j 1*d k 3)+d i 3*(d j 1*d k 2-d j 2*d k 1)
def s (f : Nat → Int) : Int := f 1+f 2+f 3
def all3 (f : Nat → Bool) : Bool := f 1 && f 2 && f 3
theorem curl :
 (all3 fun i => all3 fun j => all3 fun l => all3 fun m =>
     (s fun k => eps i j k*eps k l m) == d i l*d j m - d i m*d j l) = true := by decide +kernel
#print axioms curl
theorem third : (4:Int)+8=3*4 := by decide +kernel
#print axioms third
-- Complex null-coordinate vectors and the curvature in their planes.
abbrev Z := Int × Int
def add (u v : Z) : Z := (u.1+v.1,u.2+v.2)
def mul (u v : Z) : Z := (u.1*v.1-u.2*v.2,u.1*v.2+u.2*v.1)
def sub (u v : Z) : Z := (u.1-v.1,u.2-v.2)
def x (z m : Nat) : Z :=
 let i := z/2
 let j := z%2
 if m == 0 then (0,d i 1*d j 0-d i 0*d j 1)
 else if m == 1 then (d i 0*d j 0-d i 1*d j 1,0)
 else if m == 2 then (0,d i 0*d j 0+d i 1*d j 1)
 else (d i 1*d j 0+d i 0*d j 1,0)
def coef (p q i : Nat) (sgn : Int) : Z :=
 let j := i%3+1
 let k := j%3+1
 add (sub (mul (x p 0) (x q i)) (mul (x q 0) (x p i)))
  (mul (sgn,0) (sub (mul (x p j) (x q k)) (mul (x p k) (x q j))))
def row (p q : Nat) (a b : Int) : Bool :=
 all3 fun i => coef p q i 1 == mul (0,2*a) (x (p/2*2+q/2) i) &&
    coef p q i (-1) == mul (0,2*b) (x (p%2*2+q%2) i)
theorem comm :
 (row 0 1 1 0 && row 0 2 0 (-1) && row 0 3 1 (-1) && row 1 2 (-1) (-1)) = true := by decide +kernel
#print axioms comm
theorem deriv :
 [(12:Int),-6,-2,1]=[6*2,-6,-2,1] ∧
  [2+1+1,2*2+4,8*3,2*4,8*3]=[4,8,24,8,24] := by decide +kernel
#print axioms deriv
theorem cancel :
 [(12:Int)-4-8, -12+4-8+16, 16-8-8, 8-8] = [0,0,0,0] ∧
 [-32-16-32,32-16,12*(-3-1)-8,12*(-1:Int)] = [-80,16,-56,-12] ∧
 [-80-4-56,16+12,(-16:Int)-12] = [-140,28,-28] := by decide +kernel
#print axioms cancel
theorem ratios :
  [(-140:Int)*2*3,28*2*3,(-28)*2*3] = [-24*35,24*7,-24*7] ∧
  (4:Int)*35*3 = 35*12 ∧ (4:Int)*7*3 = 7*12 := by decide +kernel
#print axioms ratios
end R2456.ClassicalCheck
