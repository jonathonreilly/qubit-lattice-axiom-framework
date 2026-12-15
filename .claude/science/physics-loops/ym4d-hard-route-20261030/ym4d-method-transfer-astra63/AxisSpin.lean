namespace R2456.AxisSpin
set_option maxRecDepth 100000
set_option maxHeartbeats 0
abbrev Der := List Nat
def fact : Nat → Nat
| 0 => 1
| k+1 => (k+1)*fact k
def pm (i : Nat) : Int := if i%2==0 then 1 else -1
def pair (i : Nat) : Nat := fact i / fact (i/2)
-- derivative at a signed unit or double separation, scale 128 on the double edge
def gg (ds : Der) (forward double : Bool) : Int :=
  let a := ds.count 1
  let b := ds.count 2
  let c := ds.count 3
  if a%2 + b%2 + c%2 != 0 then 0 else
  let m := ds.count 0
  let d := (a+b+c)/2
  let amp := pair a * pair b * pair c * fact d * fact (2*d+1+m) / fact (2*d+1)
  pm (if forward then d+m else d) * Int.ofNat (amp*(if double then 2^(5-ds.length) else 1))
def g (m n : Der) (dbl : Bool) : Int := pm n.length * gg (m++n) dbl dbl

abbrev Term := Int × Nat × Der × Der
def terms (b a : Nat) : List Term :=
 [(-2,a,[0],[b]),(2,a,[b],[0]),
  (-1,b,[0],[a]),(-1,b,[],[0,a]),(1,b,[0,a],[]),(1,b,[a],[0]),
  (1,0,[b],[a]),(1,0,[],[b,a]),(-1,0,[b,a],[]),(-1,0,[a],[b])]
def spin (n m : Der) (pos big : Bool) : List (Int × Nat) :=
 [0,1,2,3].filterMap fun (i : Nat) =>
  let t := -pm m.length * gg (i::(n++m)) pos big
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
def tri (a b c : List Term) (rev : Bool) : Int :=
 total a fun (x,i,m,n) =>
 total b fun (y,j,p,q) =>
 total (spin n p rev false) fun (d,h) =>
 total c fun (z,k,t,u) =>
 total (spin q t rev false) fun (e,l) =>
 total (spin u m (!rev) true) fun (f,r) =>
 -x*y*z*d*e*f*gt [i,h,j,l,k,r]
def ftri (a b c : List Term) :=
 tri a b c false + tri c b a true
def xx : List Int :=
  [ftri (terms 1 2) (terms 2 3) (terms 3 1), ftri (terms 2 1) (terms 2 3) (terms 3 1),
   ftri (terms 1 2) (terms 3 2) (terms 3 1), ftri (terms 1 2) (terms 2 3) (terms 1 3)]
theorem spinor : xx = [101,46,-107,226].map (128*64 * ·) := by decide +kernel
#print axioms spinor
def zcomb (a b c d : Int) :=
 (2*8*17-1*7*8)*a+(1*8*17-2*7*8)*b+(2*7*17-1*8*8)*c+(2*8*8-1*7*17)*d
theorem measurement : zcomb 16 10 (-20) 40 = 576 ∧
 zcomb 101 46 (-107) 226 = 576*11 ∧ zcomb 368 400 (-320) 256 = 576*62 ∧
 4^3=64 ∧ 576=9*64 ∧ 2^7=128 ∧ 3*5=15 := by decide +kernel
#print axioms measurement
theorem rank :
 (16:Int)*((-107)*256+320*226)-101*((-20)*256+320*40)+368*((-20)*226+107*40)
   = -145152 := by decide +kernel
#print axioms rank
end R2456.AxisSpin
