namespace R2456.WardRank22x0
set_option maxHeartbeats 0
set_option maxRecDepth 50000

abbrev C := Nat × Nat
abbrev Triple := Nat × Nat × Nat
abbrev Terms := List (Int × Triple)
def d (a b : Nat) : Int := if a == b then 1 else 0
def eps (i j k : Nat) : Int :=
  d i 1*(d j 2*d k 3-d j 3*d k 2)+d i 2*(d j 3*d k 1-d j 1*d k 3)+d i 3*(d j 1*d k 2-d j 2*d k 1)
def sp (i : Nat) := (i-1)%3+1
def sgn (i : Nat) : Int := if i ≤ 3 then 1 else -1
def revC (c : C) : C := (c.2,c.1)
def sC (c : C) : C := (sp c.1,sp c.2)
def co (i : Nat) := if i ≤ 3 then i+3 else i-3
def nxt (i : Nat) := i%3+1
def prev (i : Nat) := (i+1)%3+1
def mate (i j : Nat) : Nat := if i ≤ 3 then j else j+3
def cy (p : Triple) : Triple := (p.2.1,p.2.2,p.1)
def sw (p : Triple) : Triple := (p.1,p.2.2,p.2.1)
def perm3 (f : Triple → Int) (p : Triple) : Int :=
  f p+f (cy p)+f (cy (cy p))+f (sw p)+f (sw (cy p))+f (sw (cy (cy p)))
def s3 (f : Nat → Int) : Int := f 1+f 2+f 3
def s4 (f : Nat → Int) : Int := f 0+s3 f
def tm (a b i j : Nat) : Int :=
  if a == 0 then (if b == 0 then d i j else -eps b i j)
  else if b == 0 then -eps a i j
  else d a i*d b j + d b i*d a j - d a b*d i j
def cv (i j a b : Nat) : Int :=
  if i ≤ 3 then (if j ≤ 3 then 0 else tm a b i (sp j))
  else if j ≤ 3 then tm a b j (sp i) else 0
def sumT (l : Terms) (f : Nat → Nat → Nat → Int) : Int :=
  match l with
  | [] => 0
  | (w,i,j,k)::xs => w*f i j k+sumT xs f
def choices (c : C) (f : Nat → Nat → Int) : Int :=
  f c.1 c.2+f c.2 c.1
def brd (l : Terms) : Bool :=
  decide (l.length ≤ 100) && l.all fun z =>
     decide (z.1.natAbs ≤ 100) &&
     (if z.2.1 < 4 then
       decide (0 < z.2.2.1 ∧ z.2.2.1 ≤ z.2.2.2 ∧ z.2.2.2 ≤ 6)
     else decide (z.2.1 - 4 ≤ z.2.2.1 ∧ 0 < z.2.2.1 ∧
                   z.2.2.1 ≤ z.2.2.2 ∧ z.2.2.2 ≤ 3 ∧ z.2.1 ≤ 7))


def cs (x : C) : C := if x.1 ≤ x.2 then x else revC x
def ty (x : C) := (if x.1 > 3 then 1 else 0) + (if x.2 > 3 then 1 else 0)
def actS (l i : Nat) (f : Nat → Int) : Int :=
  if l == sp i then 0
  else
    let k := 6-l-sp i
    sgn i*eps l (sp i) k*f (mate i k)
def actC (l : Nat) (c : C) (f : C → Int) : Int :=
  actS l c.1 (fun a => f (a,c.2)) + actS l c.2 (fun b => f (c.1,b))
def actB (l : Nat) (c : C) (f : C → Int) : Int :=
  actS l c.1 (fun a => f (a,c.2)) - actS l c.2 (fun b => f (c.1,b))
def actZ (l i : Nat) (f : Nat → Int) : Int :=
  if i == 0 then f l else if i == l then -(f 0) else 0
def targ : Nat := 22
abbrev Tr := Nat × Triple
def tag (i j k : Nat) : Triple :=
   let p := min i (min j k)
   let q := max i (max j k)
   (p,i+j+k-p-q,q)
def stf2 (z : Triple) (i j : Nat) : Int :=
  if i == 3 && j == 3 then -(d z.1 1*d z.2.1 1+d z.1 2*d z.2.1 2)
  else d z.1 (min i j)*d z.2.1 (max i j)
def at3 (z : Triple) (i j k : Nat) : Int := if z == tag i j k then 1 else 0
def stf3 (z : Triple) (i j k : Nat) : Int :=
  let m := tag i j k
  if m.2.1 == 3 then -at3 z m.1 1 1 - at3 z m.1 2 2
  else at3 z i j k
def htwo (z : Triple) (i j : Nat) : Int := if z.2.2 == 0 then stf2 z i j else 0
def hthree (z : Triple) (i j k : Nat) : Int := stf3 z i j k
-- Here hd is three times the tensor X_{aij}, with a a vector index.
def hd (z : Triple) (a i j : Nat) : Int :=
   if a == 0 then 3*htwo z i j else
   3*hthree z a i j + s3 fun m =>
          eps a i m*htwo z m j+eps a j m*htwo z m i
def dhd (z : Tr) (a i j : Nat) : Int :=
   if z.1 == 0 then hd z.2 a i j else
   actZ z.1 a (fun p => hd z.2 p i j)+actS z.1 i (fun p => hd z.2 a p j)+
   actS z.1 j (fun p => hd z.2 a i p)
def hn (z : Triple) (i j k : Nat) : Int :=
  if targ == 1 then d z.1 i
  else if targ == 3 then stf3 z i j k
  else if targ == 22 then d z.1 i * d z.2.1 j
  else stf2 z i j*d z.2.2 k
def ha (z : Tr) (i j k : Nat) : Int :=
  if targ == 51 then 3*dhd z 0 i j
  else if z.1 == 0 then hn z.2 i j k
  else
   let v := actS z.1 i (fun p => hn z.2 p j k)
   if targ == 1 then v
   else
    let w := actS z.1 j (fun p => hn z.2 i p k)
    if targ == 22 then v-w
    else v+w+(if targ == 3 then (1:Int) else -1)*actS z.1 k (fun p => hn z.2 i j p)
def hb (z : Tr) (i j k : Nat) : Int :=
   dhd z i j k + dhd z j i k + dhd z k i j
def phase : Int := if targ == 51 then -1 else 1
def scale : Int := if targ == 51 then 1 else 2


def yp (p : C → C → Int) (a b : C) : Int :=
  p a b+p a (revC b)+p (revC a) b+p (revC a) (revC b)
def X (i : Nat) : Int := 2^(96*i)
def fEAA (u : C) (v : C) (z : Tr) : Int :=
   X 0*d u.1 u.2*d v.1 v.2*(s3 fun b => ha z b b 0) +
   X 1*d u.1 u.2*ha z v.1 v.2 0 +
   X 2*d u.1 v.1*d u.2 v.2*(s3 fun b => ha z b b 0) +
   X 3*d u.1 v.1*ha z u.2 v.2 0
def fEAL (_ : C) (_ : C) (_ : Tr) : Int := 0
def fEAB (u : C) (v : C) (z : Tr) : Int :=
   X 4*d u.1 u.2*d v.1 v.2*(s3 fun b => ha z b b 0) +
   X 5*d u.1 u.2*ha z v.1 v.2 0 +
   X 6*d u.1 v.1*d u.2 v.2*(s3 fun b => ha z b b 0) +
   X 7*d u.1 v.1*ha z u.2 v.2 0 +
   X 8*d u.1 v.1*ha z v.2 u.2 0 +
   X 9*d v.1 v.2*ha z u.1 u.2 0
def fEBB (u : C) (v : C) (z : Tr) : Int :=
   X 10*d u.1 u.2*d v.1 v.2*(s3 fun b => ha z b b 0) +
   X 11*d u.1 u.2*ha z v.1 v.2 0 +
   X 12*d u.1 v.1*d u.2 v.2*(s3 fun b => ha z b b 0) +
   X 13*d u.1 v.1*ha z u.2 v.2 0
def fEBL (_ : C) (_ : C) (_ : Tr) : Int := 0
def fELL (u : C) (v : C) (z : Tr) : Int :=
   X 14*d u.1 u.2*d v.1 v.2*(s3 fun b => ha z b b 0) +
   X 15*d u.1 u.2*ha z v.1 v.2 0 +
   X 16*d u.1 u.2*ha z v.2 v.1 0 +
   X 17*d u.1 v.1*d u.2 v.2*(s3 fun b => ha z b b 0) +
   X 18*d u.1 v.1*ha z u.2 v.2 0 +
   X 19*d u.1 v.2*d u.2 v.1*(s3 fun b => ha z b b 0) +
   X 20*d u.1 v.2*ha z u.2 v.1 0 +
   X 21*d u.1 v.2*ha z v.1 u.2 0 +
   X 22*d u.2 v.2*ha z u.1 v.1 0
def fJUA (_ : C) (_ : C) (_ : Tr) : Int := 0
def fJVA (_ : Triple) (_ : C) (_ : Tr) : Int := 0
def fJUB (_ : C) (_ : C) (_ : Tr) : Int := 0
def fJVB (_ : Triple) (_ : C) (_ : Tr) : Int := 0
def fJUL (u : C) (v : C) (z : Tr) : Int :=
   X 23*d u.1 u.2*d v.1 v.2*(s3 fun b => ha z b b 0) +
   X 24*d u.1 u.2*ha z v.1 v.2 0 +
   X 25*d u.1 u.2*ha z v.2 v.1 0 +
   X 26*d u.1 v.1*d u.2 v.2*(s3 fun b => ha z b b 0) +
   X 27*d u.1 v.1*ha z u.2 v.2 0 +
   X 28*d u.1 v.1*ha z v.2 u.2 0 +
   X 29*d u.1 v.2*ha z u.2 v.1 0 +
   X 30*d u.1 v.2*ha z v.1 u.2 0 +
   X 31*d v.1 v.2*ha z u.1 u.2 0
def fJVL (u : Triple) (v : C) (z : Tr) : Int :=
   X 32*eps u.1 v.1 v.2*d u.2.1 u.2.2*(s3 fun b => ha z b b 0) +
   X 33*eps u.1 v.1 v.2*ha z u.2.1 u.2.2 0 +
   X 34*d u.2.1 u.2.2*(s3 fun a => eps u.1 v.1 a*ha z a v.2 0) +
   X 35*d u.2.1 v.2*(s3 fun a => eps u.1 v.1 a*ha z a u.2.2 0) +
   X 36*d u.2.1 u.2.2*(s3 fun b => eps u.1 v.1 b*ha z v.2 b 0) +
   X 37*d u.2.1 v.2*(s3 fun b => eps u.1 v.1 b*ha z u.2.2 b 0) +
   X 38*d u.2.1 u.2.2*(s3 fun a => eps u.1 v.2 a*ha z a v.1 0) +
   X 39*d u.2.1 u.2.2*(s3 fun b => eps u.1 v.2 b*ha z v.1 b 0) +
   X 40*d u.2.1 u.2.2*d v.1 v.2*(s3 fun a => (s3 fun b => eps u.1 a b*ha z a b 0))
def ordE (x y : C) (z : Tr) : Int :=
  let a := sC x
  let b := sC y
  if ty x == 0 then
    if ty y == 0 then yp (fun u v => fEAA u v z) a b + phase*yp (fun u v => fEAA u v z) b a
    else if ty y == 1 then fEAL a b z + fEAL (revC a) b z
    else yp (fun u v => fEAB u v z) a b
  else if ty x == 1 then
     if ty y == 1 then fELL a b z + phase*fELL b a z
     else phase*(fEBL b a z + fEBL (revC b) a z)
  else yp (fun u v => fEBB u v z) a b + phase*yp (fun u v => fEBB u v z) b a
def ee (x y : C) (z : Tr) : Int :=
  if ty x ≤ ty y then ordE (cs x) (cs y) z
  else phase*ordE (cs y) (cs x) z
def j0 (a y : C) (z : Tr) : Int :=
  let b := sC (cs y)
  if ty y == 0 then yp (fun u v => fJUA u v z) a b
  else if ty y == 2 then yp (fun u v => fJUB u v z) a b
  else fJUL a b z + fJUL (revC a) b z
def jsp (a : Triple) (y : C) (z : Tr) : Int :=
  let b := sC (cs y)
  if ty y == 0 then perm3 (fun k => fJVA k b z+fJVA k (revC b) z) a
  else if ty y == 2 then perm3 (fun k => fJVB k b z+fJVB k (revC b) z) a
  else perm3 (fun k => fJVL k b z) a
def jj (a b c : Nat) (y : C) (z : Tr) : Int :=
  if (a == 0 && (b == 0 || c == 0)) || (b == 0 && c == 0) then
    if a+b+c == 0 then -(s3 fun i => j0 (i,i) y z)
    else -(s3 fun i => jsp (i,i,a+b+c) y z)
  else if a == 0 then j0 (b,c) y z
  else if b == 0 then j0 (a,c) y z
  else if c == 0 then j0 (a,b) y z
  else jsp (a,b,c) y z
def ed (l : Nat) (x y : C) (z : Triple) : Int :=
  if l == 0 then -scale*ee x y (0,z)
  else -actC l x (fun a => ee a y (0,z)) - actC l y (fun b => ee x b (0,z))
         + ee x y (l,z)
def jd (l a b c : Nat) (y : C) (z : Triple) : Int :=
  if l == 0 then -(scale+1)*jj a b c y (0,z)
  else -actZ l a (fun k => jj k b c y (0,z)) - actZ l b (fun k => jj a k c y (0,z))
       -actZ l c (fun k => jj a b k y (0,z))
       -actC l y (fun p => jj a b c p (0,z)) + jj a b c y (l,z)
def zv (b c : Nat) (y : C) (z : Triple) : Int := s4 fun l => jd l l b c y z
def tv (b : Nat) (y : C) (z : Triple) : Int :=
  s4 fun l => s3 fun i => s3 fun j =>
   if tm l b i j == 0 then 0 else -2*tm l b i j * ed l (i,j+3) y z
def jv (b : Nat) (y z : Triple) : Int :=
  s4 fun l => s3 fun i => s3 fun j =>
   if tm l b i j == 0 then 0 else -2*tm l b i j * jd l y.1 y.2.1 y.2.2 (i,j+3) z
def applied (q : Terms) (y : C) (z : Triple) : Int :=
  sumT q fun l i j => if l < 4 then ed l (i,j) y z else jj (l-4) i j y (0,z)
def clean (x y : C) : Bool :=
   choices x (fun i _ => choices y (fun j _ => d (co i) j)) == 0
def ward (x y : C) (z : Triple) (p q : Terms) : Int :=
   applied p y z - phase*applied q x z


def q0z0 : Terms := [(-12,0,1,2),(12,1,1,3),(12,2,2,3),(-6,3,1,1),(-6,3,2,2),(6,3,3,3)]
def q0z1 : Terms := [(6,0,1,1),(-6,0,2,2)]
def q0z2 : Terms := [(-6,0,2,3),(-3,1,1,1),(3,1,2,2),(3,1,3,3),(-6,2,1,2),(-6,3,1,3)]
def q0z3 : Terms := [(8,1,1,6),(8,1,3,4),(4,2,2,6),(4,2,3,5),(-10,3,1,4),(-2,3,2,5),(6,3,3,6),(-6,4,1,2)]
def q0z9 : Terms := [(4,1,1,6),(4,1,3,4),(8,2,2,6),(8,2,3,5),(-2,3,1,4),(-10,3,2,5),(6,3,3,6),(6,4,1,2)]
def q0z11 : Terms := []
def q0z16 : Terms := [(-6,0,4,4),(6,0,5,5)]
def q0z17 : Terms := [(6,0,5,6),(-3,1,4,4),(3,1,5,5),(3,1,6,6),(-6,2,4,5),(-6,3,4,6)]
def q0z19 : Terms := [(-6,0,4,6),(-6,1,4,5),(3,2,4,4),(-3,2,5,5),(3,2,6,6),(-6,3,5,6)]
def q0z20 : Terms := []
def q3z0 : Terms := [(6,0,1,1),(6,0,2,2),(-6,0,3,3),(12,1,2,3),(-12,2,1,3),(-12,3,1,2)]
def q3z1 : Terms := [(6,3,1,1),(-6,3,2,2)]
def q3z2 : Terms := [(6,0,1,3),(-6,1,1,2),(3,2,1,1),(-3,2,2,2),(-3,2,3,3),(-6,3,2,3)]
def q3z8 : Terms := [(8,0,2,4),(2,1,1,6),(6,1,3,4),(6,2,2,6),(2,2,3,5),(2,3,1,4),(2,3,2,5),(4,3,3,6),(3,5,1,3),(-3,6,2,3)]
def q3z9 : Terms := [(8,0,2,5),(4,0,3,6),(-6,1,2,6),(6,1,3,5),(2,2,1,6),(-2,2,3,4),(2,3,1,5),(-2,3,2,4),(6,5,2,3)]
def q3z11 : Terms := []
def q3z14 : Terms := []
def q3z16 : Terms := [(-6,3,4,4),(6,3,5,5)]
def q3z17 : Terms := [(6,0,4,6),(6,1,4,5),(-3,2,4,4),(3,2,5,5),(3,2,6,6),(6,3,5,6)]
def q3z18 : Terms := [(6,0,4,4),(6,0,5,5),(-6,0,6,6),(-12,1,5,6),(12,2,4,6),(-12,3,4,5)]
def q3z19 : Terms := [(6,0,5,6),(-3,1,4,4),(3,1,5,5),(-3,1,6,6),(-6,2,4,5),(-6,3,4,6)]
def q3z20 : Terms := []
def row0 : Int := (2)*X 31 + (4)*X 33 + (-2)*X 35 + (6)*X 37
theorem component0 : jv 1 (1, 2, 3) (2, 3, 0) = row0 := by decide +kernel
#print axioms component0
def row1 : Int := (2)*X 26 + (-4)*X 32 + (-2)*X 35 + (-4)*X 36 + (2)*X 37 + (4)*X 38
theorem component1 : zv 1 2 (1, 5) (3, 3, 0) = row1 := by decide +kernel
#print axioms component1
def row2 : Int := (2)*X 28 + (-4)*X 32 + (2)*X 33 + (-2)*X 35 + (-4)*X 36 + (-4)*X 40
theorem component2 : zv 1 2 (1, 6) (3, 2, 0) = row2 := by decide +kernel
#print axioms component2
def row3 : Int := (4)*X 23 + (16)*X 32 + (12)*X 36 + (-4)*X 37 + (-12)*X 38 + (16)*X 40
theorem component3 : zv 1 1 (2, 5) (3, 3, 0) = row3 := by decide +kernel
#print axioms component3
def row4 : Int := (4)*X 25 + (12)*X 32 + (-4)*X 33 + (16)*X 36 + (-16)*X 38 + (12)*X 40
theorem component4 : zv 1 1 (2, 6) (3, 2, 0) = row4 := by decide +kernel
#print axioms component4
def row5 : Int := (2)*X 28 + (2)*X 30 + (2)*X 31 + (6)*X 33 + (-4)*X 36 + (-2)*X 37 + (-4)*X 40
theorem component5 : zv 1 2 (1, 4) (1, 2, 0) = row5 := by decide +kernel
#print axioms component5
def row6 : Int := (2)*X 26 + (2)*X 29 + (2)*X 30 + (-4)*X 32 + (-2)*X 33 + (6)*X 37 + (4)*X 38
theorem component6 : zv 1 2 (1, 5) (1, 1, 0) = row6 := by decide +kernel
#print axioms component6
def row7 : Int := (2)*X 27 + (4)*X 32 + (-4)*X 33 + (4)*X 36 + (-4)*X 37 + (-4)*X 38 + (4)*X 40
theorem component7 : zv 1 2 (1, 6) (2, 3, 0) = row7 := by decide +kernel
#print axioms component7
def row8 : Int := (2)*X 30 + (4)*X 32 + (-4)*X 33 + (4)*X 36 + (-4)*X 37 + (-4)*X 38 + (4)*X 40
theorem component8 : zv 1 2 (3, 4) (3, 2, 0) = row8 := by decide +kernel
#print axioms component8
def row9 : Int := (4)*X 15 + (4)*X 16 + (-8)*X 17 + (4)*X 18 + (-8)*X 19 + (4)*X 21 + (-8)*X 22
theorem component9 : tv 1 (1, 5) (1, 3, 0) = row9 := by decide +kernel
#print axioms component9
def row10 : Int := (-4)*X 15 + (-4)*X 16 + (8)*X 17 + (8)*X 18 + (8)*X 19 + (-4)*X 21 + (-4)*X 22
theorem component10 : tv 1 (2, 4) (3, 1, 0) = row10 := by decide +kernel
#print axioms component10
def row11 : Int := (4)*X 15 + (8)*X 16 + (8)*X 17 + (-4)*X 18 + (8)*X 19 + (8)*X 20 + (4)*X 22
theorem component11 : tv 1 (1, 5) (3, 1, 0) = row11 := by decide +kernel
#print axioms component11
def row12 : Int := (2)*X 26 + (-2)*X 28 + (2)*X 29 + (-2)*X 31 + (-4)*X 33 + (4)*X 37 + (-20)*X 39
theorem component12 : zv 0 1 (1, 5) (1, 3, 0) = row12 := by decide +kernel
#print axioms component12
def row13 : Int := (4)*X 24 + (-12)*X 32 + (4)*X 33 + (-12)*X 36 + (4)*X 37 + (12)*X 38 + (-12)*X 40
theorem component13 : zv 1 1 (2, 6) (2, 3, 0) = row13 := by decide +kernel
#print axioms component13
def row14 : Int := (4)*X 15 + (-16)*X 16 + (8)*X 17 + (4)*X 18 + (-8)*X 19 + (-24)*X 20 + (4)*X 22
theorem component14 : tv 0 (1, 5) (2, 1, 0) = row14 := by decide +kernel
#print axioms component14
def row15 : Int := (-24)*X 14 + (-8)*X 15 + (-24)*X 16 + (8)*X 17 + (-24)*X 19 + (-24)*X 20 + (-8)*X 21
theorem component15 : tv 0 (1, 4) (1, 1, 0) = row15 := by decide +kernel
#print axioms component15
def row16 : Int := (-48)*X 1
theorem component16 : clean (1, 2) (3, 3) = true ∧ ward (1, 2) (3, 3) (1, 1, 0) q0z1 q0z11 = row16 := by decide +kernel
#print axioms component16
def row17 : Int := (-48)*X 9
theorem component17 : clean (1, 2) (6, 6) = true ∧ ward (1, 2) (6, 6) (1, 1, 0) q0z1 q0z20 = row17 := by decide +kernel
#print axioms component17
def row18 : Int := (-48)*X 5
theorem component18 : clean (3, 3) (4, 5) = true ∧ ward (3, 3) (4, 5) (1, 1, 0) q0z11 q0z16 = row18 := by decide +kernel
#print axioms component18
def row19 : Int := (48)*X 11
theorem component19 : clean (4, 5) (6, 6) = true ∧ ward (4, 5) (6, 6) (1, 1, 0) q0z16 q0z20 = row19 := by decide +kernel
#print axioms component19
def row20 : Int := (-8)*X 14 + (-4)*X 15 + (-12)*X 16 + (8)*X 17 + (-4)*X 18 + (8)*X 19 + (-8)*X 20 + (-4)*X 22
theorem component20 : tv 1 (1, 4) (2, 3, 0) = row20 := by decide +kernel
#print axioms component20
def row21 : Int := (-4)*X 23 + (-4)*X 26 + (2)*X 28 + (2)*X 29 + (2)*X 31 + (-4)*X 35 + (4)*X 37 + (-20)*X 40
theorem component21 : zv 0 1 (1, 4) (2, 3, 0) = row21 := by decide +kernel
#print axioms component21
def row22 : Int := (4)*X 25 + (-2)*X 26 + (4)*X 28 + (-2)*X 29 + (-2)*X 31 + (-4)*X 33 + (4)*X 35 + (-20)*X 38
theorem component22 : zv 0 1 (1, 5) (3, 1, 0) = row22 := by decide +kernel
#print axioms component22
def row23 : Int := (-2)*X 26 + (-2)*X 28 + (2)*X 29 + (2)*X 31 + (4)*X 33 + (-20)*X 34 + (-12)*X 35 + (4)*X 37
theorem component23 : zv 0 1 (2, 4) (3, 1, 0) = row23 := by decide +kernel
#print axioms component23
def row24 : Int := (-16)*X 15 + (4)*X 16 + (-8)*X 17 + (-8)*X 18 + (8)*X 19 + (8)*X 20 + (-8)*X 21 + (-8)*X 22
theorem component24 : tv 0 (1, 5) (1, 2, 0) = row24 := by decide +kernel
#print axioms component24
def row25 : Int := (-4)*X 23 + (-4)*X 25 + (2)*X 28 + (2)*X 31 + (-20)*X 36 + (-4)*X 37 + (-20)*X 39 + (-20)*X 40
theorem component25 : zv 0 1 (2, 5) (2, 3, 0) = row25 := by decide +kernel
#print axioms component25
def row26 : Int := (-8)*X 26 + (-4)*X 29 + (-2)*X 31 + (-24)*X 34 + (-2)*X 35 + (-14)*X 37 + (-24)*X 38 + (24)*X 40
theorem component26 : jv 1 (0, 1, 2) (1, 3, 0) = row26 := by decide +kernel
#print axioms component26
def row27 : Int := (-48)*X 2 + (-24)*X 3
theorem component27 : clean (1, 2) (1, 3) = true ∧ ward (1, 2) (1, 3) (3, 1, 0) q0z1 q0z2 = row27 := by decide +kernel
#print axioms component27
def row28 : Int := (48)*X 12 + (24)*X 13
theorem component28 : clean (4, 5) (4, 6) = true ∧ ward (4, 5) (4, 6) (1, 3, 0) q0z16 q0z17 = row28 := by decide +kernel
#print axioms component28
def row29 : Int := (48)*X 2 + (-24)*X 3
theorem component29 : clean (1, 2) (1, 3) = true ∧ ward (1, 2) (1, 3) (3, 2, 0) q3z1 q3z2 = row29 := by decide +kernel
#print axioms component29
def row30 : Int := (48)*X 12 + (-24)*X 13
theorem component30 : clean (4, 5) (4, 6) = true ∧ ward (4, 5) (4, 6) (2, 3, 0) q3z16 q3z17 = row30 := by decide +kernel
#print axioms component30
def row31 : Int := (48)*X 0 + (48)*X 2
theorem component31 : clean (1, 3) (3, 3) = true ∧ ward (1, 3) (3, 3) (3, 1, 0) q3z2 q3z11 = row31 := by decide +kernel
#print axioms component31
def row32 : Int := (48)*X 10 + (48)*X 12
theorem component32 : clean (4, 6) (6, 6) = true ∧ ward (4, 6) (6, 6) (1, 3, 0) q3z17 q3z20 = row32 := by decide +kernel
#print axioms component32
def row33 : Int := (-48)*X 5 + (-48)*X 7 + (-96)*X 8
theorem component33 : clean (1, 1) (5, 5) = true ∧ ward (1, 1) (5, 5) (1, 1, 0) q3z0 q3z18 = row33 := by decide +kernel
#print axioms component33
def row34 : Int := (24)*X 4 + (24)*X 5 + (-24)*X 6 + (24)*X 8
theorem component34 : clean (1, 1) (5, 6) = true ∧ ward (1, 1) (5, 6) (3, 1, 0) q0z0 q0z19 = row34 := by decide +kernel
#print axioms component34
def row35 : Int := (-24)*X 4 + (-72)*X 6 + (24)*X 7 + (-72)*X 8
theorem component35 : clean (1, 1) (5, 6) = true ∧ ward (1, 1) (5, 6) (2, 3, 0) q3z0 q3z19 = row35 := by decide +kernel
#print axioms component35
def row36 : Int := (-48)*X 4 + (-144)*X 6 + (-48)*X 8 + (-48)*X 9
theorem component36 : clean (1, 1) (6, 6) = true ∧ ward (1, 1) (6, 6) (1, 1, 0) q3z0 q3z20 = row36 := by decide +kernel
#print axioms component36
def row37 : Int := (-8)*X 15 + (24)*X 16 + (-16)*X 17 + (48)*X 19 + (48)*X 20 + (16)*X 21
theorem component37 : clean (2, 5) (3, 6) = true ∧ ward (2, 5) (3, 6) (3, 3, 0) q3z9 q3z14 = row37 := by decide +kernel
#print axioms component37
def row38 : Int := (16)*X 18 + (-16)*X 22 + (-6)*X 27 + (-6)*X 28 + (-6)*X 29 + (-6)*X 30 + (-12)*X 31
theorem component38 : clean (1, 4) (2, 5) = true ∧ ward (1, 4) (2, 5) (1, 2, 0) q0z3 q0z9 = row38 := by decide +kernel
#print axioms component38
def row39 : Int := (-16)*X 17 + (-4)*X 18 + (48)*X 19 + (8)*X 20 + (-4)*X 22 + (6)*X 35 + (6)*X 37
theorem component39 : clean (2, 5) (3, 6) = true ∧ ward (2, 5) (3, 6) (1, 1, 0) q3z9 q3z14 = row39 := by decide +kernel
#print axioms component39
def row40 : Int := (-32)*X 14 + (-16)*X 17 + (4)*X 18 + (-16)*X 19 + (24)*X 20 + (4)*X 22 + (-6)*X 35 + (-6)*X 37
theorem component40 : clean (2, 4) (3, 6) = true ∧ ward (2, 4) (3, 6) (1, 2, 0) q3z8 q3z14 = row40 := by decide +kernel
#print axioms component40
theorem inverse0 : (1)*row27 + (-1)*row29 + (2)*row31 = 96*X 0 := by decide +kernel
#print axioms inverse0
theorem inverse1 : (-1)*row16 = 48*X 1 := by decide +kernel
#print axioms inverse1
theorem inverse2 : (-1)*row27 + (1)*row29 = 96*X 2 := by decide +kernel
#print axioms inverse2
theorem inverse3 : (-1)*row27 + (-1)*row29 = 48*X 3 := by decide +kernel
#print axioms inverse3
theorem inverse4 : (2)*row17 + (2)*row18 + (1)*row33 + (6)*row34 + (2)*row35 + (-2)*row36 = 192*X 4 := by decide +kernel
#print axioms inverse4
theorem inverse5 : (-1)*row18 = 48*X 5 := by decide +kernel
#print axioms inverse5
theorem inverse6 : (1)*row17 + (-1)*row18 + (-2)*row34 + (-1)*row36 = 192*X 6 := by decide +kernel
#print axioms inverse6
theorem inverse7 : (1)*row17 + (1)*row18 + (-1)*row33 + (2)*row35 + (-1)*row36 = 96*X 7 := by decide +kernel
#print axioms inverse7
theorem inverse8 : (-1)*row17 + (1)*row18 + (-1)*row33 + (-2)*row35 + (1)*row36 = 192*X 8 := by decide +kernel
#print axioms inverse8
theorem inverse9 : (-1)*row17 = 48*X 9 := by decide +kernel
#print axioms inverse9
theorem inverse10 : (-1)*row28 + (-1)*row30 + (2)*row32 = 96*X 10 := by decide +kernel
#print axioms inverse10
theorem inverse11 : (1)*row19 = 48*X 11 := by decide +kernel
#print axioms inverse11
theorem inverse12 : (1)*row28 + (1)*row30 = 96*X 12 := by decide +kernel
#print axioms inverse12
theorem inverse13 : (1)*row28 + (-1)*row30 = 48*X 13 := by decide +kernel
#print axioms inverse13
theorem inverse14 : (-24)*row9 + (-36)*row11 + (-24)*row14 + (-16)*row15 + (12)*row20 + (-12)*row24 + (-8)*row37 + (-3)*row39 + (-3)*row40 = 384*X 14 := by decide +kernel
#print axioms inverse14
theorem inverse15 : (-2)*row14 + (-2)*row15 + (2)*row20 + (-2)*row24 + (-2)*row37 + (1)*row39 + (1)*row40 = 48*X 15 := by decide +kernel
#print axioms inverse15
theorem inverse16 : (24)*row9 + (36)*row11 + (32)*row14 + (8)*row15 + (-20)*row20 + (20)*row24 + (8)*row37 + (-1)*row39 + (-1)*row40 = 192*X 16 := by decide +kernel
#print axioms inverse16
theorem inverse17 : (-8)*row9 + (16)*row10 + (12)*row11 + (-32)*row14 + (8)*row15 + (20)*row20 + (-20)*row24 + (-11)*row39 + (-11)*row40 = 768*X 17 := by decide +kernel
#print axioms inverse17
theorem inverse18 : (24)*row9 + (48)*row10 + (12)*row11 + (40)*row14 + (16)*row15 + (-52)*row20 + (4)*row24 + (16)*row37 + (1)*row39 + (1)*row40 = 768*X 18 := by decide +kernel
#print axioms inverse18
theorem inverse19 : (40)*row9 + (16)*row10 + (84)*row11 + (120)*row14 + (-16)*row15 + (-12)*row20 + (60)*row24 + (16)*row37 + (15)*row39 + (15)*row40 = 1536*X 19 := by decide +kernel
#print axioms inverse19
theorem inverse20 : (-152)*row9 + (16)*row10 + (-204)*row11 + (-280)*row14 + (-32)*row15 + (100)*row20 + (-148)*row24 + (-48)*row37 + (-1)*row39 + (-1)*row40 = 1536*X 20 := by decide +kernel
#print axioms inverse20
theorem inverse21 : (8)*row9 + (-16)*row10 + (-12)*row11 + (8)*row15 + (12)*row20 + (-12)*row24 + (16)*row37 + (-9)*row39 + (-9)*row40 = 384*X 21 := by decide +kernel
#print axioms inverse21
theorem inverse22 : (-40)*row9 + (-16)*row10 + (12)*row11 + (40)*row14 + (16)*row15 + (-52)*row20 + (4)*row24 + (16)*row37 + (1)*row39 + (1)*row40 = 768*X 22 := by decide +kernel
#print axioms inverse22
theorem inverse23 : (315)*row0 + (-1374)*row1 + (714)*row2 + (-18)*row3 + (-672)*row4 + (-672)*row5 + (-828)*row6 + (-450)*row7 + (1050)*row8 + (200)*row9 + (200)*row10 + (162)*row12 + (-666)*row21 + (510)*row22 + (522)*row23 + (-162)*row25 + (-435)*row26 + (-150)*row38 = 3240*X 23 := by decide +kernel
#print axioms inverse23
theorem inverse24 : (315)*row0 + (-2238)*row1 + (2118)*row2 + (144)*row3 + (1596)*row4 + (-1104)*row5 + (1224)*row6 + (360)*row7 + (240)*row8 + (-160)*row9 + (-160)*row10 + (-756)*row12 + (1620)*row13 + (-612)*row21 + (-840)*row22 + (-126)*row23 + (756)*row25 + (105)*row26 + (120)*row38 = 6480*X 24 := by decide +kernel
#print axioms inverse24
theorem inverse25 : (-2205)*row0 + (7458)*row1 + (-5538)*row2 + (936)*row3 + (-696)*row4 + (2544)*row5 + (-2304)*row6 + (-900)*row7 + (-1140)*row8 + (400)*row9 + (400)*row10 + (1296)*row12 + (2232)*row21 + (1020)*row22 + (-414)*row23 + (-1296)*row25 + (345)*row26 + (-300)*row38 = 6480*X 25 := by decide +kernel
#print axioms inverse25
theorem inverse26 : (315)*row0 + (-2994)*row1 + (2334)*row2 + (-828)*row3 + (948)*row4 + (-672)*row5 + (792)*row6 + (360)*row7 + (240)*row8 + (-160)*row9 + (-160)*row10 + (-648)*row12 + (-1476)*row21 + (-300)*row22 + (522)*row23 + (648)*row25 + (-435)*row26 + (120)*row38 = 3240*X 26 := by decide +kernel
#print axioms inverse26
theorem inverse27 : (315)*row0 + (1002)*row1 + (-1122)*row2 + (144)*row3 + (-564)*row4 + (1056)*row5 + (144)*row6 + (1980)*row7 + (-840)*row8 + (-160)*row9 + (-160)*row10 + (324)*row12 + (468)*row21 + (240)*row22 + (-126)*row23 + (-324)*row25 + (105)*row26 + (120)*row38 = 3240*X 27 := by decide +kernel
#print axioms inverse27
theorem inverse28 : (-2016)*row0 + (6432)*row1 + (4128)*row2 + (1152)*row3 + (384)*row4 + (384)*row5 + (-3168)*row6 + (-576)*row7 + (2208)*row8 + (-2600)*row9 + (-80)*row10 + (-4788)*row11 + (864)*row12 + (-10248)*row14 + (4032)*row15 + (-1092)*row20 + (2016)*row21 + (-1248)*row22 + (-576)*row23 + (-5964)*row24 + (-864)*row25 + (480)*row26 + (-336)*row37 + (-192)*row38 + (1281)*row39 + (-2751)*row40 = 6912*X 28 := by decide +kernel
#print axioms inverse28
theorem inverse29 : (-2016)*row0 + (-2208)*row1 + (-4512)*row2 + (1152)*row3 + (384)*row4 + (384)*row5 + (5472)*row6 + (-576)*row7 + (-6432)*row8 + (3112)*row9 + (592)*row10 + (4788)*row11 + (-864)*row12 + (10248)*row14 + (-4032)*row15 + (1092)*row20 + (288)*row21 + (480)*row22 + (-576)*row23 + (5964)*row24 + (864)*row25 + (480)*row26 + (336)*row37 + (-192)*row38 + (-1281)*row39 + (2751)*row40 = 6912*X 29 := by decide +kernel
#print axioms inverse29
theorem inverse30 : (315)*row0 + (1002)*row1 + (-1122)*row2 + (144)*row3 + (-564)*row4 + (1056)*row5 + (144)*row6 + (360)*row7 + (780)*row8 + (-160)*row9 + (-160)*row10 + (324)*row12 + (468)*row21 + (240)*row22 + (-126)*row23 + (-324)*row25 + (105)*row26 + (120)*row38 = 3240*X 30 := by decide +kernel
#print axioms inverse30
theorem inverse31 : (315)*row0 + (-996)*row1 + (606)*row2 + (-342)*row3 + (192)*row4 + (-618)*row5 + (-342)*row6 + (-450)*row7 + (510)*row8 + (200)*row9 + (200)*row10 + (-162)*row12 + (-504)*row21 + (-30)*row22 + (198)*row23 + (162)*row25 + (-165)*row26 + (-150)*row38 = 1620*X 31 := by decide +kernel
#print axioms inverse31
theorem inverse32 : (-13680)*row0 + (61152)*row1 + (-36192)*row2 + (16704)*row3 + (-7104)*row4 + (18816)*row5 + (-9216)*row6 + (2880)*row7 + (-6720)*row8 + (-7400)*row9 + (-2000)*row10 + (-10260)*row11 + (5184)*row12 + (-21960)*row14 + (8640)*row15 + (-2340)*row20 + (21888)*row21 + (1920)*row22 + (-4896)*row23 + (-12780)*row24 + (-5184)*row25 + (4080)*row26 + (-720)*row37 + (960)*row38 + (2745)*row39 + (-5895)*row40 = 103680*X 32 := by decide +kernel
#print axioms inverse32
theorem inverse33 : (1440)*row0 + (-6528)*row1 + (-192)*row2 + (-576)*row3 + (1536)*row4 + (4416)*row5 + (5184)*row6 + (2880)*row7 + (-6720)*row8 + (760)*row9 + (-1040)*row10 + (3420)*row11 + (-576)*row12 + (7320)*row14 + (-2880)*row15 + (780)*row20 + (-1152)*row21 + (-960)*row22 + (-576)*row23 + (4260)*row24 + (576)*row25 + (480)*row26 + (240)*row37 + (960)*row38 + (-915)*row39 + (1965)*row40 = 34560*X 33 := by decide +kernel
#print axioms inverse33
theorem inverse34 : (360)*row0 + (384)*row1 + (-1344)*row2 + (288)*row3 + (-288)*row4 + (192)*row5 + (528)*row6 + (-720)*row8 + (680)*row9 + (80)*row10 + (1140)*row11 + (48)*row12 + (2440)*row14 + (-960)*row15 + (260)*row20 + (336)*row21 + (240)*row22 + (-432)*row23 + (1420)*row24 + (-48)*row25 + (120)*row26 + (80)*row37 + (-305)*row39 + (655)*row40 = 5760*X 34 := by decide +kernel
#print axioms inverse34
theorem inverse35 : (-5760)*row0 + (-25728)*row1 + (9408)*row2 + (-6336)*row3 + (5376)*row4 + (-3264)*row5 + (2304)*row6 + (-2880)*row7 + (-1920)*row8 + (-4840)*row9 + (560)*row10 + (-10260)*row11 + (-3456)*row12 + (-21960)*row14 + (8640)*row15 + (-2340)*row20 + (-9792)*row21 + (-1920)*row22 + (2304)*row23 + (-12780)*row24 + (3456)*row25 + (-1920)*row26 + (-720)*row37 + (-960)*row38 + (2745)*row39 + (-5895)*row40 = 103680*X 35 := by decide +kernel
#print axioms inverse35
theorem inverse36 : (18720)*row0 + (-96096)*row1 + (112416)*row2 + (-29952)*row3 + (22272)*row4 + (-29568)*row5 + (-16992)*row6 + (2880)*row7 + (49440)*row8 + (-19640)*row9 + (-3440)*row10 + (-30780)*row11 + (-2592)*row12 + (-65880)*row14 + (25920)*row15 + (-7020)*row20 + (-32544)*row21 + (-19680)*row22 + (13248)*row23 + (-38340)*row24 + (2592)*row25 + (-11040)*row26 + (-2160)*row37 + (960)*row38 + (8235)*row39 + (-17685)*row40 = 207360*X 36 := by decide +kernel
#print axioms inverse36
theorem inverse37 : (5760)*row0 + (25728)*row1 + (-9408)*row2 + (6336)*row3 + (-5376)*row4 + (3264)*row5 + (-2304)*row6 + (2880)*row7 + (1920)*row8 + (-7400)*row9 + (-2000)*row10 + (-10260)*row11 + (3456)*row12 + (-21960)*row14 + (8640)*row15 + (-2340)*row20 + (9792)*row21 + (1920)*row22 + (-2304)*row23 + (-12780)*row24 + (-3456)*row25 + (1920)*row26 + (-720)*row37 + (960)*row38 + (2745)*row39 + (-5895)*row40 = 103680*X 37 := by decide +kernel
#print axioms inverse37
theorem inverse38 : (-2016)*row0 + (8160)*row1 + (-1056)*row2 + (1152)*row3 + (-768)*row4 + (1536)*row5 + (-3744)*row6 + (-576)*row7 + (1632)*row8 + (-1784)*row9 + (16)*row10 + (-3420)*row11 + (1440)*row12 + (-7320)*row14 + (2880)*row15 + (-780)*row20 + (2592)*row21 + (-672)*row22 + (-576)*row23 + (-4260)*row24 + (-1440)*row25 + (480)*row26 + (-240)*row37 + (-192)*row38 + (915)*row39 + (-1965)*row40 = 13824*X 38 := by decide +kernel
#print axioms inverse38
theorem inverse39 : (-720)*row0 + (-7104)*row1 + (-11136)*row2 + (1152)*row3 + (-192)*row4 + (-192)*row5 + (14112)*row6 + (2880)*row7 + (-11040)*row8 + (4840)*row9 + (-560)*row10 + (10260)*row11 + (-7776)*row12 + (21960)*row14 + (-8640)*row15 + (2340)*row20 + (-1440)*row21 + (2784)*row22 + (288)*row23 + (12780)*row24 + (2592)*row25 + (-240)*row26 + (720)*row37 + (960)*row38 + (-2745)*row39 + (5895)*row40 = 103680*X 39 := by decide +kernel
#print axioms inverse39
theorem inverse40 : (-90)*row0 + (597)*row1 + (-312)*row2 + (144)*row3 + (-24)*row4 + (111)*row5 + (9)*row6 + (-45)*row7 + (-165)*row8 + (20)*row9 + (20)*row10 + (54)*row12 + (198)*row21 + (-30)*row22 + (-126)*row23 + (-54)*row25 + (105)*row26 + (-15)*row38 = 1620*X 40 := by decide +kernel
#print axioms inverse40

end R2456.WardRank22x0
