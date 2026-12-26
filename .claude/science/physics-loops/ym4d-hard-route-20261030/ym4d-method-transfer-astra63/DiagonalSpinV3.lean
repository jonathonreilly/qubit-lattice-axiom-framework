namespace R2456.DiagonalSpinV3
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
 let t := n++m
 let a := (t.count 1)%2
 let b := (t.count 2)%2
 let c := (t.count 3)%2
 if a+b+c>1 then [] else
 let i := a+2*b+3*c
 [(-pm m.length * gg (i::t) pos r,i)]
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
def part (a : List Term) :=
  tri a (col 2) (col 3) false 2 + tri (col 3) (col 2) a true 2
theorem bit0 : part (two 0 1 1) = 32869711872 := by decide +kernel
#print axioms bit0
theorem bit1 : part (two 0 2 (-1)) = -54952722432 := by decide +kernel
#print axioms bit1
theorem bit2 : part (two 1 2 1) = -45440040960 := by decide +kernel
#print axioms bit2
theorem bit3 : part (two 1 0 (-1)) = -251916189696 := by decide +kernel
#print axioms bit3
theorem bit4 : part (two 2 0 1) = 346363527168 := by decide +kernel
#print axioms bit4
theorem bit5 : part (two 2 1 (-1)) = -20129513472 := by decide +kernel
#print axioms bit5
theorem add : ((32869711872:Int)+(-54952722432)+(-45440040960)+(-251916189696)+(346363527168)+(-20129513472)) *243 = 2560*64*2^9*3^9 := by decide +kernel
#print axioms add
def comb (a b c : Int) := 11433*a-73*b+39728*c
theorem price :
   (1152:Int)*(-287)-576*(-583)=5184 ∧ 1152*(-890)-576*(-1978)=5184*22 ∧
   (1152:Int)*4288-576*8000=5184*64 ∧
   comb 1 (-287) 0=32384 ∧ comb 22 (-890) 1=32384*11 ∧ comb 64 4288 40=32384*62 ∧
   4^3=64 ∧ 3*6=18 ∧ 4+2=6 ∧ 2+1=3 ∧ 9*62=558 ∧
   2*8*17-1*7*8=216 ∧ 1*8*17-2*7*8=24 ∧ 2*7*17-1*8*8=174 ∧
   2*8*8-1*7*17=9 ∧ 8^3=2^5*16 := by decide +kernel
#print axioms price
end R2456.DiagonalSpinV3
