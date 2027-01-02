namespace R2456.DiagonalSpin
set_option maxRecDepth 100000
set_option maxHeartbeats 0
abbrev Der := List Nat
def fact : Nat → Nat
| 0 => 1
| k+1 => (k+1)*fact k
def pm (i : Nat) : Int := if i%2==0 then 1 else -1
def pair (i : Nat) : Nat := fact i / fact (i/2)
-- scale each edge by r^9 (at most seven derivatives on the scalar kernel)
def gg (ds : Der) (forward : Bool) (r : Nat) : Int :=
  let a := ds.count 1
  let b := ds.count 2
  let c := ds.count 3
  if a%2 + b%2 + c%2 != 0 then 0 else
  let m := ds.count 0
  let d := (a+b+c)/2
  let amp := pair a * pair b * pair c * fact d * fact (2*d+1+m) / fact (2*d+1)
  pm (if forward then d+m else d) * Int.ofNat (amp*r^(7-ds.length))

abbrev Term := Int × Nat × Der × Der
def two (r i : Nat) (s : Int) : List Term :=
 [(-2*s,i,[r,r],[i]),(-4*s,i,[r],[i,r]),(-2*s,i,[],[i,r,r]),
  ( 2*s,i,[i,r,r],[]),(4*s,i,[i,r],[r]),(2*s,i,[i],[r,r])]
def col (i : Nat) : List Term :=
 let j := i%3+1
 two 0 i 1 ++ two 0 j (-1) ++ two i j 1 ++ two i 0 (-1) ++ two j 0 1 ++ two j i (-1)
def spin (n m : Der) (pos : Bool) (r : Nat) : List (Int × Nat) :=
 [0,1,2,3].filterMap fun (i : Nat) =>
  let t := -pm m.length * gg (i::(n++m)) pos r
  if t==0 then none else some (t,i)
def inv : Der → Nat
 | [] => 0
 | x::xs => (xs.filter (· < x)).length + inv xs
def gt (m : Der) : Int :=
 if (m.count 0)%2+(m.count 1)%2+(m.count 2)%2+(m.count 3)%2 == 0 then
   4*pm (inv m)
 else 0
def total {α : Type} (xs : List α) (f : α → Int) : Int :=
 xs.foldl (fun s x => s + f x) 0
def tri (a b c : List Term) (rev : Bool) (R : Nat) : Int :=
 total a fun (x,i,m,n) =>
 total b fun (y,j,p,q) =>
 total (spin n p rev (if rev then R else 1)) fun (d,h) =>
 total c fun (z,k,t,u) =>
 total (spin q t rev (if rev then 1 else R)) fun (e,l) =>
 total (spin u m (!rev) (R+1)) fun (f,r) =>
 -x*y*z*d*e*f*gt [i,h,j,l,k,r]
def row (b c r : Nat) :=
 tri (col 1) (col b) (col c) false r + tri (col c) (col b) (col 1) true r
theorem dirac112 : row 1 2 1 = (-1978)*576*64*2^9 := by decide +kernel
#print axioms dirac112
theorem dirac121 : row 2 1 1 = (-890)*1152*64*2^9 := by decide +kernel
#print axioms dirac121
theorem dirac123 : row 2 3 2 * 243 = 2560*64*2^9*3^9 := by decide +kernel
#print axioms dirac123
def comb (a b c : Int) := 11433*a-73*b+39728*c
theorem price :
   (1152:Int)*(-287)-576*(-583)=5184 ∧ 1152*(-890)-576*(-1978)=5184*22 ∧
   (1152:Int)*4288-576*8000=5184*64 ∧
   comb 1 (-287) 0=32384 ∧ comb 22 (-890) 1=32384*11 ∧ comb 64 4288 40=32384*62 ∧
   4^3=64 ∧ 3*6=18 ∧ 4+2=6 ∧ 2+1=3 := by decide +kernel
#print axioms price
end R2456.DiagonalSpin
