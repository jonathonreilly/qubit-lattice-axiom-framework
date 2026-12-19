namespace R2456.AxisWick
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
abbrev Field := Nat × Nat × Der
abbrev Bil := Int × Field × Field
def both (s : Int) (l r : Field) : List Bil := [(s,l,r),(s,r,l)]
def dd (i j : Nat) : Int := if i==j then 1 else 0
def prop (u v : Field) (d : Bool) : Int :=
  let (i,j,m) := u
  let (k,l,n) := v
  if i==4 then g m n d else
    dd j l*g (i::m) (k::n) d - dd i l*g (j::m) (k::n) d -
    dd j k*g (i::m) (l::n) d + dd i k*g (j::m) (l::n) d
def st (b a : Nat) : List Bil :=
  both (-1) (4,4,[0,a]) (4,4,[b]) ++ both 1 (4,4,[b,a]) (4,4,[0])
def mw (b a : Nat) : List Bil :=
  [0,1,2,3].flatMap fun (k : Nat) =>
   (if k==a || k==b then [] else
     both (-1) (a,k,[0]) (b,k,[]) ++ both (-1) (a,k,[]) (b,k,[0])) ++
   (if k==a || k==0 then [] else
     both 1 (a,k,[b]) (0,k,[]) ++ both 1 (a,k,[]) (0,k,[b]))
def total {α : Type} (xs : List α) (f : α → Int) : Int :=
  xs.foldl (fun s x => s + f x) 0
def btri (a b c : List Bil) : Int :=
 total a fun (x,m,n) =>
 total b fun (y,p,q) =>
 let d := prop n p false
 if d == 0 then 0 else
 total c fun (z,t,u) =>
 let e := prop q t false
 if e == 0 then 0 else
 x*y*z*d*e*prop u m true
def bx (f : Nat → Nat → List Bil) : List Int :=
  [btri (f 1 2) (f 2 3) (f 3 1), btri (f 2 1) (f 2 3) (f 3 1),
   btri (f 1 2) (f 3 2) (f 3 1), btri (f 1 2) (f 2 3) (f 1 3)]
theorem scalar : bx st = [16,10,-20,40].map (128 * ·) := by decide +kernel
#print axioms scalar
theorem vector : bx mw = [368,400,-320,256].map (128 * ·) := by decide +kernel
#print axioms vector
end R2456.AxisWick
