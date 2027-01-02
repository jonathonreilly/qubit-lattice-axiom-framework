namespace R2456.DiagonalAxis
set_option maxRecDepth 100000
set_option maxHeartbeats 0
abbrev Der := List Nat
def fact : Nat → Nat
| 0 => 1
| k+1 => (k+1)*fact k
def pm (i : Nat) : Int := if i%2==0 then 1 else -1
def pair (i : Nat) : Nat := fact i / fact (i/2)
-- On an edge of positive length r, scale by r^8. From left to right the signed argument is -r.
def gg (ds : Der) (forward : Bool) (r : Nat) : Int :=
  let a := ds.count 1
  let b := ds.count 2
  let c := ds.count 3
  if a%2 + b%2 + c%2 != 0 then 0 else
  let m := ds.count 0
  let d := (a+b+c)/2
  let amp := pair a * pair b * pair c * fact d * fact (2*d+1+m) / fact (2*d+1)
  pm (if forward then d+m else d) * Int.ofNat (amp*r^(6-ds.length))
def g (m n : Der) (f : Bool) (r : Nat) : Int := pm n.length * gg (m++n) f r
abbrev Field := Nat × Nat × Der
abbrev Bil := Int × Field × Field
def both (s : Int) (l r : Field) : List Bil := [(s,l,r),(s,r,l)]
def dd (i j : Nat) : Int := if i==j then 1 else 0
def prop (u v : Field) (d : Bool) (r : Nat) : Int :=
  let (i,j,m) := u
  let (k,l,n) := v
  if i==4 then g m n d r else
    dd j l*g (i::m) (k::n) d r - dd i l*g (j::m) (k::n) d r -
    dd j k*g (i::m) (l::n) d r + dd i k*g (j::m) (l::n) d r

def two (vec : Bool) (r i : Nat) (s : Int) : List Bil :=
 (if vec then [0,1,2,3].filter (· != i) else [4]).flatMap fun k =>
 let j := if vec then i else 4
 let l := if vec then [] else [i]
 both (-2*s) (j,k,r::r::l) (j,k,l) ++ both (-2*s) (j,k,r::l) (j,k,r::l)
def col (vec : Bool) (i : Nat) : List Bil :=
 let j := i%3+1
 two vec 0 i 1 ++ two vec 0 j (-1) ++
 two vec i j 1 ++ two vec i 0 (-1) ++
 two vec j 0 1 ++ two vec j i (-1)
def total {α : Type} (xs : List α) (f : α → Int) : Int :=
  xs.foldl (fun s x => s + f x) 0
def tri (a b c : List Bil) (r : Nat) : Int :=
 total a fun (x,m,n) =>
 total b fun (y,p,q) =>
 let d := prop n p false 1
 if d == 0 then 0 else
 total c fun (z,t,u) =>
 let e := prop q t false r
 if e == 0 then 0 else
 x*y*z*d*e*prop u m true (r+1)
def row (v : Bool) (b c r : Nat) : Int := tri (col v 1) (col v b) (col v c) r
theorem scalar :
 row false 1 2 1 = (-583)*576*2^8 ∧ row false 2 1 1 = (-287)*1152*2^8 ∧
 row false 2 3 2 = 0 := by decide +kernel
#print axioms scalar
theorem vector112 : row true 1 2 1 = 8000*576*2^8 := by decide +kernel
#print axioms vector112
theorem vector121 : row true 2 1 1 = 4288*1152*2^8 := by decide +kernel
#print axioms vector121
theorem vector123 : row true 2 3 2 * 243 = (40*2560)*2^8*3^8 := by decide +kernel
#print axioms vector123
end R2456.DiagonalAxis
