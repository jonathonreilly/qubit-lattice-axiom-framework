namespace R2456.WardRank22x3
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
def fEAA (_ : C) (_ : C) (_ : Tr) : Int := 0
def fEAL (u : C) (v : C) (z : Tr) : Int :=
   X 0*d u.1 u.2*d v.1 v.2*(s3 fun b => ha z b b 0) +
   X 1*d u.1 u.2*ha z v.1 v.2 0 +
   X 2*d u.1 u.2*ha z v.2 v.1 0 +
   X 3*d u.1 v.1*d u.2 v.2*(s3 fun b => ha z b b 0) +
   X 4*d u.1 v.1*ha z u.2 v.2 0 +
   X 5*d u.1 v.1*ha z v.2 u.2 0 +
   X 6*d u.1 v.2*ha z u.2 v.1 0 +
   X 7*d u.1 v.2*ha z v.1 u.2 0 +
   X 8*d v.1 v.2*ha z u.1 u.2 0
def fEAB (_ : C) (_ : C) (_ : Tr) : Int := 0
def fEBB (_ : C) (_ : C) (_ : Tr) : Int := 0
def fEBL (u : C) (v : C) (z : Tr) : Int :=
   X 20*d u.1 u.2*d v.1 v.2*(s3 fun b => ha z b b 0) +
   X 21*d u.1 u.2*ha z v.1 v.2 0 +
   X 22*d u.1 u.2*ha z v.2 v.1 0 +
   X 23*d u.1 v.1*d u.2 v.2*(s3 fun b => ha z b b 0) +
   X 24*d u.1 v.1*ha z u.2 v.2 0 +
   X 25*d u.1 v.1*ha z v.2 u.2 0 +
   X 26*d u.1 v.2*ha z u.2 v.1 0 +
   X 27*d u.1 v.2*ha z v.1 u.2 0 +
   X 28*d v.1 v.2*ha z u.1 u.2 0
def fELL (_ : C) (_ : C) (_ : Tr) : Int := 0
def fJUA (u : C) (v : C) (z : Tr) : Int :=
   X 9*d u.1 u.2*d v.1 v.2*(s3 fun b => ha z b b 0) +
   X 10*d u.1 u.2*ha z v.1 v.2 0 +
   X 11*d u.1 v.1*d u.2 v.2*(s3 fun b => ha z b b 0) +
   X 12*d u.1 v.1*ha z u.2 v.2 0 +
   X 13*d u.1 v.1*ha z v.2 u.2 0 +
   X 14*d v.1 v.2*ha z u.1 u.2 0
def fJVA (u : Triple) (v : C) (z : Tr) : Int :=
   X 15*d u.2.1 u.2.2*(s3 fun a => eps u.1 v.1 a*ha z a v.2 0) +
   X 16*d u.2.1 v.2*(s3 fun a => eps u.1 v.1 a*ha z a u.2.2 0) +
   X 17*d u.2.1 u.2.2*(s3 fun b => eps u.1 v.1 b*ha z v.2 b 0) +
   X 18*d u.2.1 v.2*(s3 fun b => eps u.1 v.1 b*ha z u.2.2 b 0) +
   X 19*d u.2.1 u.2.2*d v.1 v.2*(s3 fun a => (s3 fun b => eps u.1 a b*ha z a b 0))
def fJUB (u : C) (v : C) (z : Tr) : Int :=
   X 29*d u.1 u.2*d v.1 v.2*(s3 fun b => ha z b b 0) +
   X 30*d u.1 u.2*ha z v.1 v.2 0 +
   X 31*d u.1 v.1*d u.2 v.2*(s3 fun b => ha z b b 0) +
   X 32*d u.1 v.1*ha z u.2 v.2 0 +
   X 33*d u.1 v.1*ha z v.2 u.2 0 +
   X 34*d v.1 v.2*ha z u.1 u.2 0
def fJVB (u : Triple) (v : C) (z : Tr) : Int :=
   X 35*d u.2.1 u.2.2*(s3 fun a => eps u.1 v.1 a*ha z a v.2 0) +
   X 36*d u.2.1 v.2*(s3 fun a => eps u.1 v.1 a*ha z a u.2.2 0) +
   X 37*d u.2.1 u.2.2*(s3 fun b => eps u.1 v.1 b*ha z v.2 b 0) +
   X 38*d u.2.1 v.2*(s3 fun b => eps u.1 v.1 b*ha z u.2.2 b 0) +
   X 39*d u.2.1 u.2.2*d v.1 v.2*(s3 fun a => (s3 fun b => eps u.1 a b*ha z a b 0))
def fJUL (_ : C) (_ : C) (_ : Tr) : Int := 0
def fJVL (_ : Triple) (_ : C) (_ : Tr) : Int := 0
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
def q0z3 : Terms := [(8,1,1,6),(8,1,3,4),(4,2,2,6),(4,2,3,5),(-10,3,1,4),(-2,3,2,5),(6,3,3,6),(-6,4,1,2)]
def q0z11 : Terms := []
def q0z14 : Terms := []
def q0z15 : Terms := [(12,0,4,5),(12,1,4,6),(12,2,5,6),(-6,3,4,4),(-6,3,5,5),(6,3,6,6)]
def q0z16 : Terms := [(-6,0,4,4),(6,0,5,5)]
def q0z20 : Terms := []
def q3z0 : Terms := [(6,0,1,1),(6,0,2,2),(-6,0,3,3),(12,1,2,3),(-12,2,1,3),(-12,3,1,2)]
def q3z1 : Terms := [(6,3,1,1),(-6,3,2,2)]
def q3z5 : Terms := [(2,0,3,4),(-2,1,1,5),(-4,1,2,4),(2,2,1,4),(-4,2,2,5),(-8,3,2,6),(-2,3,3,5),(3,4,1,3),(-3,6,3,3)]
def q3z9 : Terms := [(8,0,2,5),(4,0,3,6),(-6,1,2,6),(6,1,3,5),(2,2,1,6),(-2,2,3,4),(2,3,1,5),(-2,3,2,4),(6,5,2,3)]
def q3z11 : Terms := []
def q3z12 : Terms := [(2,0,3,4),(2,1,1,5),(2,2,2,5),(2,2,3,6),(6,3,3,5),(-3,4,1,3),(-3,6,3,3)]
def q3z14 : Terms := []
def q3z15 : Terms := [(6,0,4,4),(6,0,5,5),(-6,0,6,6),(-12,1,5,6),(12,2,4,6),(12,3,4,5)]
def q3z16 : Terms := [(-6,3,4,4),(6,3,5,5)]
def q3z20 : Terms := []
def row0 : Int := (8)*X 3 + (-8)*X 7
theorem component0 : tv 1 (1, 2) (3, 1, 0) = row0 := by decide +kernel
#print axioms component0
def row1 : Int := (-8)*X 23 + (8)*X 24
theorem component1 : tv 1 (4, 5) (1, 3, 0) = row1 := by decide +kernel
#print axioms component1
def row2 : Int := (4)*X 11 + (8)*X 15 + (-8)*X 16
theorem component2 : zv 1 2 (1, 2) (3, 3, 0) = row2 := by decide +kernel
#print axioms component2
def row3 : Int := (4)*X 31 + (-8)*X 37 + (8)*X 38
theorem component3 : zv 1 2 (4, 5) (3, 3, 0) = row3 := by decide +kernel
#print axioms component3
def row4 : Int := (2)*X 12 + (-4)*X 15 + (4)*X 16 + (8)*X 18
theorem component4 : zv 1 2 (1, 3) (2, 3, 0) = row4 := by decide +kernel
#print axioms component4
def row5 : Int := (2)*X 33 + (-8)*X 36 + (4)*X 37 + (-4)*X 38
theorem component5 : zv 1 2 (4, 6) (3, 2, 0) = row5 := by decide +kernel
#print axioms component5
def row6 : Int := (-8)*X 3 + (-4)*X 4 + (-12)*X 6 + (-4)*X 8
theorem component6 : tv 1 (1, 2) (1, 3, 0) = row6 := by decide +kernel
#print axioms component6
def row7 : Int := (8)*X 23 + (12)*X 25 + (4)*X 27 + (4)*X 28
theorem component7 : tv 1 (4, 5) (3, 1, 0) = row7 := by decide +kernel
#print axioms component7
def row8 : Int := (4)*X 4 + (-12)*X 6 + (-8)*X 7 + (-12)*X 8
theorem component8 : tv 0 (1, 2) (1, 2, 0) = row8 := by decide +kernel
#print axioms component8
def row9 : Int := (-8)*X 24 + (-12)*X 25 + (4)*X 27 + (-12)*X 28
theorem component9 : tv 0 (4, 5) (1, 2, 0) = row9 := by decide +kernel
#print axioms component9
def row10 : Int := (4)*X 10 + (12)*X 15 + (-4)*X 16 + (16)*X 17
theorem component10 : zv 1 1 (2, 3) (2, 3, 0) = row10 := by decide +kernel
#print axioms component10
def row11 : Int := (4)*X 30 + (-16)*X 35 + (-12)*X 37 + (4)*X 38
theorem component11 : zv 1 1 (5, 6) (2, 3, 0) = row11 := by decide +kernel
#print axioms component11
def row12 : Int := (8)*X 9 + (-24)*X 15 + (8)*X 16 + (32)*X 19
theorem component12 : zv 1 1 (2, 2) (3, 3, 0) = row12 := by decide +kernel
#print axioms component12
def row13 : Int := (8)*X 29 + (24)*X 37 + (-8)*X 38 + (32)*X 39
theorem component13 : zv 1 1 (5, 5) (3, 3, 0) = row13 := by decide +kernel
#print axioms component13
def row14 : Int := (2)*X 13 + (-4)*X 15 + (2)*X 16 + (-4)*X 17 + (-2)*X 18
theorem component14 : zv 1 2 (1, 3) (3, 2, 0) = row14 := by decide +kernel
#print axioms component14
def row15 : Int := (2)*X 32 + (4)*X 35 + (2)*X 36 + (4)*X 37 + (-2)*X 38
theorem component15 : zv 1 2 (4, 6) (2, 3, 0) = row15 := by decide +kernel
#print axioms component15
def row16 : Int := (4)*X 14 + (8)*X 15 + (-4)*X 16 + (-4)*X 18 + (-8)*X 19
theorem component16 : zv 1 2 (3, 3) (1, 2, 0) = row16 := by decide +kernel
#print axioms component16
def row17 : Int := (4)*X 34 + (4)*X 36 + (-8)*X 37 + (4)*X 38 + (-8)*X 39
theorem component17 : zv 1 2 (6, 6) (1, 2, 0) = row17 := by decide +kernel
#print axioms component17
def row18 : Int := (-4)*X 11 + (2)*X 12 + (-20)*X 15 + (-8)*X 16 + (4)*X 18
theorem component18 : zv 0 1 (1, 2) (3, 1, 0) = row18 := by decide +kernel
#print axioms component18
def row19 : Int := (4)*X 31 + (-2)*X 33 + (4)*X 36 + (-20)*X 37 + (-8)*X 38
theorem component19 : zv 0 1 (4, 5) (1, 3, 0) = row19 := by decide +kernel
#print axioms component19
def row20 : Int := (-8)*X 0 + (-8)*X 1 + (-24)*X 2 + (8)*X 3 + (-8)*X 5 + (-8)*X 7
theorem component20 : tv 1 (1, 1) (2, 3, 0) = row20 := by decide +kernel
#print axioms component20
def row21 : Int := (-8)*X 20 + (-8)*X 21 + (-24)*X 22 + (8)*X 23 + (-8)*X 24 + (-8)*X 26
theorem component21 : tv 1 (4, 4) (2, 3, 0) = row21 := by decide +kernel
#print axioms component21
def row22 : Int := (-24)*X 0 + (8)*X 1 + (-24)*X 2 + (-8)*X 3 + (-8)*X 5 + (8)*X 7
theorem component22 : tv 0 (1, 1) (2, 2, 0) = row22 := by decide +kernel
#print axioms component22
def row23 : Int := (-24)*X 20 + (8)*X 21 + (-24)*X 22 + (-8)*X 23 + (8)*X 24 + (-8)*X 26
theorem component23 : tv 0 (4, 4) (2, 2, 0) = row23 := by decide +kernel
#print axioms component23
def row24 : Int := (-24)*X 8
theorem component24 : clean (1, 2) (3, 6) = true ∧ ward (1, 2) (3, 6) (1, 1, 0) q0z1 q0z14 = row24 := by decide +kernel
#print axioms component24
def row25 : Int := (-24)*X 28
theorem component25 : clean (3, 6) (4, 5) = true ∧ ward (3, 6) (4, 5) (1, 1, 0) q0z14 q0z16 = row25 := by decide +kernel
#print axioms component25
def row26 : Int := (16)*X 3 + (8)*X 5 + (-8)*X 7 + (12)*X 16 + (12)*X 18
theorem component26 : clean (2, 5) (3, 3) = true ∧ ward (2, 5) (3, 3) (1, 1, 0) q3z9 q3z11 = row26 := by decide +kernel
#print axioms component26
def row27 : Int := (16)*X 23 + (-8)*X 24 + (8)*X 26 + (12)*X 36 + (12)*X 38
theorem component27 : clean (2, 5) (6, 6) = true ∧ ward (2, 5) (6, 6) (1, 1, 0) q3z9 q3z20 = row27 := by decide +kernel
#print axioms component27
def row28 : Int := (-24)*X 0 + (24)*X 3 + (-24)*X 5 + (-24)*X 6 + (-24)*X 8
theorem component28 : clean (1, 1) (3, 6) = true ∧ ward (1, 1) (3, 6) (2, 1, 0) q0z0 q0z14 = row28 := by decide +kernel
#print axioms component28
def row29 : Int := (-24)*X 20 + (24)*X 23 + (-24)*X 25 + (-24)*X 26 + (-24)*X 28
theorem component29 : clean (3, 6) (4, 4) = true ∧ ward (3, 6) (4, 4) (1, 2, 0) q0z14 q0z15 = row29 := by decide +kernel
#print axioms component29
def row30 : Int := (-24)*X 0 + (24)*X 3 + (24)*X 5 + (-24)*X 6 + (-24)*X 8
theorem component30 : clean (1, 1) (2, 5) = true ∧ ward (1, 1) (2, 5) (1, 1, 0) q3z0 q3z9 = row30 := by decide +kernel
#print axioms component30
def row31 : Int := (-24)*X 0 + (-24)*X 3 + (-24)*X 5 + (24)*X 6 + (-24)*X 8
theorem component31 : clean (1, 1) (3, 6) = true ∧ ward (1, 1) (3, 6) (1, 1, 0) q3z0 q3z14 = row31 := by decide +kernel
#print axioms component31
def row32 : Int := (24)*X 20 + (-24)*X 23 + (24)*X 25 + (-24)*X 26 + (24)*X 28
theorem component32 : clean (2, 5) (4, 4) = true ∧ ward (2, 5) (4, 4) (1, 1, 0) q3z9 q3z15 = row32 := by decide +kernel
#print axioms component32
def row33 : Int := (24)*X 20 + (24)*X 23 + (-24)*X 25 + (24)*X 26 + (24)*X 28
theorem component33 : clean (3, 6) (4, 4) = true ∧ ward (3, 6) (4, 4) (1, 1, 0) q3z14 q3z15 = row33 := by decide +kernel
#print axioms component33
def row34 : Int := (-4)*X 23 + (-4)*X 24 + (32)*X 26 + (-3)*X 33 + (-6)*X 36 + (6)*X 37
theorem component34 : clean (3, 4) (4, 5) = true ∧ ward (3, 4) (4, 5) (2, 3, 0) q3z12 q3z16 = row34 := by decide +kernel
#print axioms component34
def row35 : Int := (12)*X 3 + (-32)*X 5 + (-4)*X 7 + (-3)*X 12 + (-6)*X 15 + (6)*X 18
theorem component35 : clean (1, 2) (1, 6) = true ∧ ward (1, 2) (1, 6) (3, 2, 0) q3z1 q3z5 = row35 := by decide +kernel
#print axioms component35
def row36 : Int := (4)*X 23 + (-4)*X 26 + (-4)*X 27 + (-8)*X 28 + (-3)*X 32 + (6)*X 35 + (-6)*X 38
theorem component36 : clean (3, 4) (4, 5) = true ∧ ward (3, 4) (4, 5) (3, 2, 0) q3z12 q3z16 = row36 := by decide +kernel
#print axioms component36
def row37 : Int := (-12)*X 3 + (4)*X 5 + (-12)*X 6 + (4)*X 8 + (-3)*X 13 + (6)*X 16 + (-6)*X 17
theorem component37 : clean (1, 2) (1, 6) = true ∧ ward (1, 2) (1, 6) (2, 3, 0) q3z1 q3z5 = row37 := by decide +kernel
#print axioms component37
def row38 : Int := (-24)*X 0 + (-96)*X 2 + (24)*X 3 + (-16)*X 5 + (-16)*X 7 + (-12)*X 14
theorem component38 : clean (1, 4) (3, 3) = true ∧ ward (1, 4) (3, 3) (2, 1, 0) q0z3 q0z11 = row38 := by decide +kernel
#print axioms component38
def row39 : Int := (24)*X 20 + (96)*X 22 + (-24)*X 23 + (16)*X 24 + (16)*X 26 + (-12)*X 34
theorem component39 : clean (1, 4) (6, 6) = true ∧ ward (1, 4) (6, 6) (1, 2, 0) q0z3 q0z20 = row39 := by decide +kernel
#print axioms component39
theorem inverse0 : (2)*row24 + (-1)*row30 + (-1)*row31 = 48*X 0 := by decide +kernel
#print axioms inverse0
theorem inverse1 : (6)*row0 + (-3)*row20 + (3)*row22 + (2)*row24 + (-1)*row30 + (-1)*row31 = 48*X 1 := by decide +kernel
#print axioms inverse1
theorem inverse2 : (-3)*row20 + (-3)*row22 + (-4)*row24 + (1)*row28 + (1)*row30 + (2)*row31 = 144*X 2 := by decide +kernel
#print axioms inverse2
theorem inverse3 : (6)*row0 + (-6)*row6 + (-6)*row8 + (4)*row24 + (3)*row28 + (-3)*row31 = 240*X 3 := by decide +kernel
#print axioms inverse3
theorem inverse4 : (-3)*row0 + (-3)*row6 + (3)*row8 + (-1)*row24 = 24*X 4 := by decide +kernel
#print axioms inverse4
theorem inverse5 : (-1)*row28 + (1)*row30 = 48*X 5 := by decide +kernel
#print axioms inverse5
theorem inverse6 : (3)*row0 + (-3)*row6 + (-3)*row8 + (2)*row24 + (-1)*row28 + (1)*row31 = 120*X 6 := by decide +kernel
#print axioms inverse6
theorem inverse7 : (-24)*row0 + (-6)*row6 + (-6)*row8 + (4)*row24 + (3)*row28 + (-3)*row31 = 240*X 7 := by decide +kernel
#print axioms inverse7
theorem inverse8 : (-1)*row24 = 24*X 8 := by decide +kernel
#print axioms inverse8
theorem inverse9 : (-342)*row0 + (90)*row4 + (42)*row6 + (42)*row8 + (90)*row12 + (360)*row16 + (-240)*row20 + (-240)*row22 + (-228)*row24 + (30)*row26 + (-16)*row28 + (95)*row30 + (121)*row31 + (60)*row35 + (120)*row38 = 720*X 9 := by decide +kernel
#print axioms inverse9
theorem inverse10 : (-66)*row0 + (180)*row2 + (-270)*row4 + (-114)*row6 + (-114)*row8 + (180)*row10 + (360)*row14 + (180)*row18 + (116)*row24 + (210)*row26 + (92)*row28 + (-95)*row30 + (3)*row31 + (-60)*row35 + (240)*row37 = 720*X 10 := by decide +kernel
#print axioms inverse10
theorem inverse11 : (54)*row0 + (-18)*row2 + (90)*row4 + (-6)*row6 + (-6)*row8 + (-36)*row18 + (4)*row24 + (-66)*row26 + (-32)*row28 + (35)*row30 + (-3)*row31 + (36)*row35 = 72*X 11 := by decide +kernel
#print axioms inverse11
theorem inverse12 : (78)*row0 + (90)*row4 + (-18)*row6 + (-18)*row8 + (12)*row24 + (-30)*row26 + (44)*row28 + (-35)*row30 + (-9)*row31 + (-60)*row35 = 360*X 12 := by decide +kernel
#print axioms inverse12
theorem inverse13 : (-138)*row0 + (45)*row2 + (-135)*row4 + (48)*row6 + (48)*row8 + (90)*row14 + (45)*row18 + (-42)*row24 + (120)*row26 + (46)*row28 + (-55)*row30 + (9)*row31 + (-60)*row35 + (-60)*row37 = 360*X 13 := by decide +kernel
#print axioms inverse13
theorem inverse14 : (66)*row0 + (-6)*row6 + (-6)*row8 + (60)*row20 + (60)*row22 + (54)*row24 + (-7)*row28 + (-15)*row30 + (-28)*row31 + (-30)*row38 = 360*X 14 := by decide +kernel
#print axioms inverse14
theorem inverse15 : (-168)*row0 + (90)*row2 + (-270)*row4 + (18)*row6 + (18)*row8 + (90)*row18 + (-12)*row24 + (210)*row26 + (106)*row28 + (-115)*row30 + (9)*row31 + (-120)*row35 = 720*X 15 := by decide +kernel
#print axioms inverse15
theorem inverse16 : (51)*row0 + (-45)*row2 + (90)*row4 + (-6)*row6 + (-6)*row8 + (-45)*row18 + (4)*row24 + (-60)*row26 + (-27)*row28 + (30)*row30 + (-3)*row31 + (30)*row35 = 360*X 16 := by decide +kernel
#print axioms inverse16
theorem inverse17 : (168)*row0 + (-135)*row2 + (315)*row4 + (12)*row6 + (12)*row8 + (-90)*row14 + (-135)*row18 + (-18)*row24 + (-240)*row26 + (-116)*row28 + (125)*row30 + (-9)*row31 + (120)*row35 + (-60)*row37 = 720*X 17 := by decide +kernel
#print axioms inverse17
theorem inverse18 : (-87)*row0 + (45)*row2 + (-90)*row4 + (12)*row6 + (12)*row8 + (45)*row18 + (-8)*row24 + (90)*row26 + (29)*row28 + (-35)*row30 + (6)*row31 + (-30)*row35 = 360*X 18 := by decide +kernel
#print axioms inverse18
theorem inverse19 : (-66)*row0 + (90)*row2 + (-270)*row4 + (6)*row6 + (6)*row8 + (-90)*row16 + (90)*row18 + (60)*row20 + (60)*row22 + (46)*row24 + (180)*row26 + (97)*row28 + (-125)*row30 + (-22)*row31 + (-120)*row35 + (-30)*row38 = 720*X 19 := by decide +kernel
#print axioms inverse19
theorem inverse20 : (2)*row25 + (1)*row32 + (1)*row33 = 48*X 20 := by decide +kernel
#print axioms inverse20
theorem inverse21 : (-6)*row1 + (-3)*row21 + (3)*row23 + (2)*row25 + (1)*row32 + (1)*row33 = 48*X 21 := by decide +kernel
#print axioms inverse21
theorem inverse22 : (-3)*row21 + (-3)*row23 + (-4)*row25 + (1)*row29 + (-1)*row32 + (-2)*row33 = 144*X 22 := by decide +kernel
#print axioms inverse22
theorem inverse23 : (-6)*row1 + (6)*row7 + (-6)*row9 + (4)*row25 + (3)*row29 + (3)*row33 = 240*X 23 := by decide +kernel
#print axioms inverse23
theorem inverse24 : (24)*row1 + (6)*row7 + (-6)*row9 + (4)*row25 + (3)*row29 + (3)*row33 = 240*X 24 := by decide +kernel
#print axioms inverse24
theorem inverse25 : (-3)*row1 + (3)*row7 + (-3)*row9 + (2)*row25 + (-1)*row29 + (-1)*row33 = 120*X 25 := by decide +kernel
#print axioms inverse25
theorem inverse26 : (-1)*row29 + (-1)*row32 = 48*X 26 := by decide +kernel
#print axioms inverse26
theorem inverse27 : (3)*row1 + (3)*row7 + (3)*row9 + (-1)*row25 = 24*X 27 := by decide +kernel
#print axioms inverse27
theorem inverse28 : (-1)*row25 = 24*X 28 := by decide +kernel
#print axioms inverse28
theorem inverse29 : (-282)*row1 + (90)*row5 + (42)*row7 + (-42)*row9 + (90)*row13 + (360)*row17 + (240)*row21 + (240)*row23 + (228)*row25 + (-30)*row27 + (16)*row29 + (95)*row32 + (121)*row33 + (60)*row34 + (120)*row39 = 720*X 29 := by decide +kernel
#print axioms inverse29
theorem inverse30 : (-126)*row1 + (180)*row3 + (-270)*row5 + (126)*row7 + (114)*row9 + (180)*row11 + (360)*row15 + (-180)*row19 + (-116)*row25 + (-210)*row27 + (-92)*row29 + (-95)*row32 + (3)*row33 + (-60)*row34 + (240)*row36 = 720*X 30 := by decide +kernel
#print axioms inverse30
theorem inverse31 : (90)*row1 + (-18)*row3 + (90)*row5 + (-6)*row7 + (6)*row9 + (36)*row19 + (-4)*row25 + (66)*row27 + (32)*row29 + (35)*row32 + (-3)*row33 + (36)*row34 = 72*X 31 := by decide +kernel
#print axioms inverse31
theorem inverse32 : (-198)*row1 + (45)*row3 + (-135)*row5 + (-12)*row7 + (-48)*row9 + (90)*row15 + (-45)*row19 + (42)*row25 + (-120)*row27 + (-46)*row29 + (-55)*row32 + (9)*row33 + (-60)*row34 + (-60)*row36 = 360*X 32 := by decide +kernel
#print axioms inverse32
theorem inverse33 : (18)*row1 + (90)*row5 + (-18)*row7 + (18)*row9 + (-12)*row25 + (30)*row27 + (-44)*row29 + (-35)*row32 + (-9)*row33 + (-60)*row34 = 360*X 33 := by decide +kernel
#print axioms inverse33
theorem inverse34 : (66)*row1 + (-6)*row7 + (6)*row9 + (-60)*row21 + (-60)*row23 + (-54)*row25 + (7)*row29 + (-15)*row32 + (-28)*row33 + (-30)*row39 = 360*X 34 := by decide +kernel
#print axioms inverse34
theorem inverse35 : (-288)*row1 + (135)*row3 + (-315)*row5 + (48)*row7 + (12)*row9 + (90)*row15 + (-135)*row19 + (-18)*row25 + (-240)*row27 + (-116)*row29 + (-125)*row32 + (9)*row33 + (-120)*row34 + (60)*row36 = 720*X 35 := by decide +kernel
#print axioms inverse35
theorem inverse36 : (117)*row1 + (-45)*row3 + (90)*row5 + (-12)*row7 + (12)*row9 + (45)*row19 + (-8)*row25 + (90)*row27 + (29)*row29 + (35)*row32 + (-6)*row33 + (30)*row34 = 360*X 36 := by decide +kernel
#print axioms inverse36
theorem inverse37 : (288)*row1 + (-90)*row3 + (270)*row5 + (-18)*row7 + (18)*row9 + (90)*row19 + (-12)*row25 + (210)*row27 + (106)*row29 + (115)*row32 + (-9)*row33 + (120)*row34 = 720*X 37 := by decide +kernel
#print axioms inverse37
theorem inverse38 : (-81)*row1 + (45)*row3 + (-90)*row5 + (6)*row7 + (-6)*row9 + (-45)*row19 + (4)*row25 + (-60)*row27 + (-27)*row29 + (-30)*row32 + (3)*row33 + (-30)*row34 = 360*X 38 := by decide +kernel
#print axioms inverse38
theorem inverse39 : (-186)*row1 + (90)*row3 + (-270)*row5 + (6)*row7 + (-6)*row9 + (-90)*row17 + (-90)*row19 + (-60)*row21 + (-60)*row23 + (-46)*row25 + (-180)*row27 + (-97)*row29 + (-125)*row32 + (-22)*row33 + (-120)*row34 + (-30)*row39 = 720*X 39 := by decide +kernel
#print axioms inverse39

end R2456.WardRank22x3
