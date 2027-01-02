namespace R2456.AxisCenter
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
  tri a (col 2) (col 1) false 1 + tri (col 1) (col 2) a true 1
theorem prod0 : part (((two 2 0 1).drop 0).take 1) = 1025507328 := by decide +kernel
#print axioms prod0
theorem prod1 : part (((two 2 0 1).drop 1).take 1) = 1723858944 := by decide +kernel
#print axioms prod1
theorem prod2 : part (((two 2 0 1).drop 2).take 1) = 13765705728 := by decide +kernel
#print axioms prod2
theorem prod3 : part (((two 2 0 1).drop 3).take 1) = -3711959040 := by decide +kernel
#print axioms prod3
theorem prod4 : part (((two 2 0 1).drop 4).take 1) = -597688320 := by decide +kernel
#print axioms prod4
theorem prod5 : part (((two 2 0 1).drop 5).take 1) = -776994816 := by decide +kernel
#print axioms prod5
theorem sum : (1025507328:Int)+1723858944+13765705728-3711959040-597688320-776994816=11428429824 := by decide +kernel
#print axioms sum
end R2456.AxisCenter
