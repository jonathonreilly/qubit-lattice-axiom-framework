namespace R2456.WardRank42x0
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
def targ : Nat := 42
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
   X 0*(s3 fun a => eps u.1 v.1 a*ha z a u.2 v.2) +
   X 1*d u.2 v.1*(s3 fun a => (s3 fun c => eps u.1 a c*ha z a v.2 c))
def fEAL (_ : C) (_ : C) (_ : Tr) : Int := 0
def fEAB (u : C) (v : C) (z : Tr) : Int :=
   X 2*d u.2 v.2*(s3 fun a => eps u.1 v.1 a*(s3 fun c => ha z a c c)) +
   X 3*(s3 fun a => eps u.1 v.1 a*ha z a u.2 v.2) +
   X 4*(s3 fun a => eps u.1 v.1 a*ha z a v.2 u.2) +
   X 5*(s3 fun c => eps u.1 v.1 c*ha z u.2 v.2 c) +
   X 6*d u.2 v.1*(s3 fun a => (s3 fun c => eps u.1 a c*ha z a v.2 c))
def fEBB (u : C) (v : C) (z : Tr) : Int :=
   X 7*(s3 fun a => eps u.1 v.1 a*ha z a u.2 v.2) +
   X 8*d u.2 v.1*(s3 fun a => (s3 fun c => eps u.1 a c*ha z a v.2 c))
def fEBL (_ : C) (_ : C) (_ : Tr) : Int := 0
def fELL (u : C) (v : C) (z : Tr) : Int :=
   X 9*eps u.1 u.2 v.1*(s3 fun c => ha z v.2 c c) +
   X 10*d v.1 v.2*(s3 fun a => eps u.1 u.2 a*(s3 fun c => ha z a c c)) +
   X 11*(s3 fun a => eps u.1 u.2 a*ha z a v.1 v.2) +
   X 12*(s3 fun a => eps u.1 u.2 a*ha z a v.2 v.1) +
   X 13*(s3 fun c => eps u.1 u.2 c*ha z v.1 v.2 c) +
   X 14*(s3 fun a => eps u.1 v.1 a*ha z a u.2 v.2) +
   X 15*d u.2 v.1*(s3 fun a => (s3 fun c => eps u.1 a c*ha z a v.2 c))
def fJUA (_ : C) (_ : C) (_ : Tr) : Int := 0
def fJVA (_ : Triple) (_ : C) (_ : Tr) : Int := 0
def fJUB (_ : C) (_ : C) (_ : Tr) : Int := 0
def fJVB (_ : Triple) (_ : C) (_ : Tr) : Int := 0
def fJUL (u : C) (v : C) (z : Tr) : Int :=
   X 16*eps u.1 v.1 v.2*(s3 fun c => ha z u.2 c c) +
   X 17*d u.2 v.2*(s3 fun a => eps u.1 v.1 a*(s3 fun c => ha z a c c)) +
   X 18*(s3 fun a => eps u.1 v.1 a*ha z a u.2 v.2) +
   X 19*(s3 fun a => eps u.1 v.1 a*ha z a v.2 u.2) +
   X 20*(s3 fun c => eps u.1 v.1 c*ha z u.2 v.2 c) +
   X 21*d u.2 v.1*(s3 fun a => eps u.1 v.2 a*(s3 fun c => ha z a c c)) +
   X 22*(s3 fun a => eps u.1 v.2 a*ha z a u.2 v.1) +
   X 23*(s3 fun c => eps u.1 v.2 c*ha z u.2 v.1 c) +
   X 24*d u.2 v.1*(s3 fun a => (s3 fun c => eps u.1 a c*ha z a v.2 c))
def fJVL (u : Triple) (v : C) (z : Tr) : Int :=
   X 25*d u.1 u.2.1*d u.2.2 v.1*(s3 fun c => ha z v.2 c c) +
   X 26*d u.1 u.2.1*d u.2.2 v.2*(s3 fun c => ha z v.1 c c) +
   X 27*d u.1 u.2.1*d v.1 v.2*(s3 fun c => ha z u.2.2 c c) +
   X 28*d u.1 u.2.1*ha z u.2.2 v.1 v.2 +
   X 29*d u.1 u.2.1*ha z u.2.2 v.2 v.1 +
   X 30*d u.1 u.2.1*ha z v.1 v.2 u.2.2 +
   X 31*d u.1 v.1*d u.2.1 v.2*(s3 fun c => ha z u.2.2 c c) +
   X 32*d u.1 v.1*ha z u.2.1 u.2.2 v.2 +
   X 33*d u.1 v.1*ha z u.2.1 v.2 u.2.2 +
   X 34*d u.1 v.2*ha z u.2.1 u.2.2 v.1 +
   X 35*d u.1 v.2*ha z u.2.1 v.1 u.2.2 +
   X 36*d v.1 v.2*ha z u.1 u.2.1 u.2.2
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


def q0z1 : Terms := [(6,0,1,1),(-6,0,2,2)]
def q0z2 : Terms := [(-6,0,2,3),(-3,1,1,1),(3,1,2,2),(3,1,3,3),(-6,2,1,2),(-6,3,1,3)]
def q0z3 : Terms := [(8,1,1,6),(8,1,3,4),(4,2,2,6),(4,2,3,5),(-10,3,1,4),(-2,3,2,5),(6,3,3,6),(-6,4,1,2)]
def q0z4 : Terms := [(6,0,3,6),(-4,1,2,6),(8,1,3,5),(8,2,1,6),(-4,2,3,4),(-10,3,1,5),(2,3,2,4),(3,4,1,1),(-3,4,2,2)]
def q0z9 : Terms := [(4,1,1,6),(4,1,3,4),(8,2,2,6),(8,2,3,5),(-2,3,1,4),(-10,3,2,5),(6,3,3,6),(6,4,1,2)]
def q0z11 : Terms := []
def q0z14 : Terms := []
def q0z15 : Terms := [(12,0,4,5),(12,1,4,6),(12,2,5,6),(-6,3,4,4),(-6,3,5,5),(6,3,6,6)]
def q0z16 : Terms := [(-6,0,4,4),(6,0,5,5)]
def q0z17 : Terms := [(6,0,5,6),(-3,1,4,4),(3,1,5,5),(3,1,6,6),(-6,2,4,5),(-6,3,4,6)]
def q0z18 : Terms := [(-12,0,4,5),(12,1,4,6),(12,2,5,6),(-6,3,4,4),(-6,3,5,5),(6,3,6,6)]
def q0z19 : Terms := [(-6,0,4,6),(-6,1,4,5),(3,2,4,4),(-3,2,5,5),(3,2,6,6),(-6,3,5,6)]
def q0z20 : Terms := []
def q3z0 : Terms := [(6,0,1,1),(6,0,2,2),(-6,0,3,3),(12,1,2,3),(-12,2,1,3),(-12,3,1,2)]
def q3z3 : Terms := [(-8,0,2,5),(-4,0,3,6),(6,1,2,6),(-6,1,3,5),(-2,2,1,6),(2,2,3,4),(10,3,1,5),(-10,3,2,4),(-6,5,2,3)]
def q3z14 : Terms := []
def q3z20 : Terms := []
def row0 : Int := (-4)*X 10 + (4)*X 11 + (-12)*X 12 + (12)*X 15
theorem component0 : tv 1 (1, 5) (1, 1, 2) = row0 := by decide +kernel
#print axioms component0
def row1 : Int := (-8)*X 9 + (12)*X 10 + (-8)*X 13 + (-20)*X 15
theorem component1 : tv 1 (2, 5) (1, 1, 1) = row1 := by decide +kernel
#print axioms component1
def row2 : Int := (4)*X 11 + (4)*X 12 + (8)*X 13 + (-4)*X 14 + (-8)*X 15
theorem component2 : tv 1 (2, 5) (2, 2, 1) = row2 := by decide +kernel
#print axioms component2
def row3 : Int := (12)*X 9 + (4)*X 10 + (4)*X 11 + (12)*X 12 + (4)*X 14
theorem component3 : tv 1 (2, 4) (2, 2, 2) = row3 := by decide +kernel
#print axioms component3
def row4 : Int := (8)*X 10 + (12)*X 11 + (12)*X 12 + (8)*X 13 + (-16)*X 15
theorem component4 : tv 1 (1, 4) (1, 1, 1) = row4 := by decide +kernel
#print axioms component4
def row5 : Int := (2)*X 18 + (2)*X 22 + (4)*X 27 + (4)*X 29 + (-4)*X 34 + (-4)*X 36
theorem component5 : zv 1 2 (3, 6) (1, 1, 3) = row5 := by decide +kernel
#print axioms component5
def row6 : Int := (-4)*X 17 + (4)*X 25 + (-12)*X 26 + (-4)*X 27 + (4)*X 30 + (4)*X 35
theorem component6 : zv 1 1 (2, 4) (2, 2, 3) = row6 := by decide +kernel
#print axioms component6
def row7 : Int := (4)*X 19 + (-4)*X 25 + (-4)*X 26 + (4)*X 29 + (12)*X 30 + (-4)*X 35
theorem component7 : zv 1 1 (2, 5) (2, 3, 1) = row7 := by decide +kernel
#print axioms component7
def row8 : Int := (-4)*X 9 + (20)*X 10 + (-8)*X 11 + (24)*X 12 + (-8)*X 14 + (-24)*X 15
theorem component8 : tv 0 (1, 5) (2, 2, 3) = row8 := by decide +kernel
#print axioms component8
def row9 : Int := (-2)*X 19 + (-2)*X 20 + (-2)*X 23 + (-8)*X 31 + (-6)*X 33 + (-2)*X 35 + (-4)*X 36
theorem component9 : jv 1 (1, 2, 3) (1, 1, 1) = row9 := by decide +kernel
#print axioms component9
def row10 : Int := (-12)*X 1
theorem component10 : clean (1, 2) (1, 3) = true ∧ ward (1, 2) (1, 3) (2, 2, 2) q0z1 q0z2 = row10 := by decide +kernel
#print axioms component10
def row11 : Int := (12)*X 8
theorem component11 : clean (4, 5) (4, 6) = true ∧ ward (4, 5) (4, 6) (1, 2, 1) q0z16 q0z17 = row11 := by decide +kernel
#print axioms component11
def row12 : Int := (-4)*X 21 + (4)*X 24 + (-24)*X 25 + (4)*X 27 + (4)*X 29 + (4)*X 31 + (4)*X 33
theorem component12 : zv 1 1 (1, 5) (2, 2, 3) = row12 := by decide +kernel
#print axioms component12
def row13 : Int := (-48)*X 0
theorem component13 : clean (1, 2) (3, 3) = true ∧ ward (1, 2) (3, 3) (1, 3, 2) q0z1 q0z11 = row13 := by decide +kernel
#print axioms component13
def row14 : Int := (-48)*X 7
theorem component14 : clean (4, 4) (5, 6) = true ∧ ward (4, 4) (5, 6) (1, 2, 1) q0z15 q0z19 = row14 := by decide +kernel
#print axioms component14
def row15 : Int := (-2)*X 18 + (4)*X 26 + (4)*X 30 + (2)*X 31 + (2)*X 33 + (-4)*X 34 + (-4)*X 35 + (-4)*X 36
theorem component15 : zv 1 2 (1, 5) (1, 3, 2) = row15 := by decide +kernel
#print axioms component15
def row16 : Int := (2)*X 17 + (2)*X 21 + (4)*X 25 + (-4)*X 27 + (-6)*X 31 + (2)*X 33 + (4)*X 34 + (4)*X 36
theorem component16 : zv 1 2 (1, 4) (2, 2, 3) = row16 := by decide +kernel
#print axioms component16
def row17 : Int := (2)*X 16 + (2)*X 17 + (-2)*X 19 + (-2)*X 20 + (-4)*X 27 + (4)*X 29 + (8)*X 34 + (-8)*X 36
theorem component17 : zv 1 2 (3, 4) (1, 2, 2) = row17 := by decide +kernel
#print axioms component17
def row18 : Int := (4)*X 16 + (4)*X 18 + (4)*X 20 + (8)*X 25 + (-12)*X 27 + (-12)*X 29 + (4)*X 31 + (4)*X 33
theorem component18 : zv 1 1 (2, 6) (1, 3, 3) = row18 := by decide +kernel
#print axioms component18
def row19 : Int := (-2)*X 16 + (-2)*X 20 + (-2)*X 21 + (4)*X 22 + (2)*X 24 + (-20)*X 28 + (-8)*X 32 + (-4)*X 35
theorem component19 : zv 0 1 (1, 5) (1, 1, 2) = row19 := by decide +kernel
#print axioms component19
def row20 : Int := (-2)*X 17 + (-2)*X 19 + (-10)*X 21 + (2)*X 22 + (10)*X 24 + (-20)*X 25 + (-4)*X 31 + (-4)*X 33
theorem component20 : zv 0 1 (1, 5) (2, 2, 2) = row20 := by decide +kernel
#print axioms component20
def row21 : Int := (-4)*X 17 + (-4)*X 21 + (4)*X 24 + (-20)*X 25 + (-12)*X 26 + (-4)*X 27 + (8)*X 30 + (-4)*X 31
theorem component21 : jv 1 (2, 2, 3) (1, 2, 1) = row21 := by decide +kernel
#print axioms component21
def row22 : Int := (96)*X 3
theorem component22 : clean (1, 2) (6, 6) = true ∧ ward (1, 2) (6, 6) (1, 2, 3) q0z1 q0z20 = row22 := by decide +kernel
#print axioms component22
def row23 : Int := (-96)*X 4
theorem component23 : clean (3, 3) (4, 5) = true ∧ ward (3, 3) (4, 5) (1, 2, 3) q0z11 q0z16 = row23 := by decide +kernel
#print axioms component23
def row24 : Int := (-24)*X 3 + (-48)*X 6
theorem component24 : clean (1, 3) (5, 5) = true ∧ ward (1, 3) (5, 5) (2, 2, 1) q0z2 q0z18 = row24 := by decide +kernel
#print axioms component24
def row25 : Int := (48)*X 4 + (48)*X 5
theorem component25 : clean (1, 2) (6, 6) = true ∧ ward (1, 2) (6, 6) (1, 3, 2) q0z1 q0z20 = row25 := by decide +kernel
#print axioms component25
def row26 : Int := (-48)*X 2 + (48)*X 6
theorem component26 : clean (1, 1) (6, 6) = true ∧ ward (1, 1) (6, 6) (2, 3, 1) q3z0 q3z20 = row26 := by decide +kernel
#print axioms component26
def row27 : Int := (-2)*X 16 + (-4)*X 17 + (2)*X 19 + (2)*X 21 + (2)*X 23 + (-2)*X 24 + (-20)*X 26 + (-4)*X 31 + (-4)*X 35
theorem component27 : zv 0 1 (2, 4) (2, 2, 2) = row27 := by decide +kernel
#print axioms component27
def row28 : Int := (6)*X 16 + (4)*X 17 + (-2)*X 19 + (2)*X 20 + (2)*X 21 + (-4)*X 22 + (-20)*X 27 + (-4)*X 31 + (-8)*X 36
theorem component28 : zv 0 1 (2, 5) (1, 1, 1) = row28 := by decide +kernel
#print axioms component28
def row29 : Int := (2)*X 16 + (-2)*X 17 + (4)*X 19 + (6)*X 20 + (-6)*X 22 + (-2)*X 24 + (-20)*X 29 + (-4)*X 33 + (-8)*X 34
theorem component29 : zv 0 1 (2, 4) (1, 1, 2) = row29 := by decide +kernel
#print axioms component29
def row30 : Int := (-4)*X 18 + (-2)*X 19 + (-2)*X 20 + (-4)*X 22 + (-2)*X 23 + (8)*X 31 + (-4)*X 32 + (-6)*X 33 + (4)*X 34 + (-2)*X 35
theorem component30 : jv 1 (1, 2, 3) (1, 2, 2) = row30 := by decide +kernel
#print axioms component30
def row31 : Int := (-4)*X 18 + (-4)*X 19 + (-4)*X 20 + (4)*X 22 + (4)*X 23 + (-4)*X 32 + (-12)*X 33 + (-4)*X 34 + (4)*X 35 + (-12)*X 36
theorem component31 : jv 0 (1, 1, 2) (1, 1, 2) = row31 := by decide +kernel
#print axioms component31
def row32 : Int := (8)*X 11 + (8)*X 12 + (-16)*X 14 + (-12)*X 18 + (-12)*X 22
theorem component32 : clean (1, 5) (3, 6) = true ∧ ward (1, 5) (3, 6) (1, 2, 3) q0z4 q0z14 = row32 := by decide +kernel
#print axioms component32
def row33 : Int := (12)*X 20 + (12)*X 23 + (-12)*X 24 + (-24)*X 27 + (-48)*X 28 + (-72)*X 29 + (-24)*X 30 + (-24)*X 31 + (-12)*X 32 + (-12)*X 33 + (-36)*X 34 + (-12)*X 35 + (-12)*X 36
theorem component33 : jv 1 (3, 3, 3) (1, 1, 2) = row33 := by decide +kernel
#print axioms component33
def row34 : Int := (-16)*X 10 + (8)*X 11 + (-24)*X 12 + (16)*X 14 + (16)*X 15 + (-12)*X 32 + (-12)*X 34 + (-12)*X 36
theorem component34 : clean (1, 4) (3, 6) = true ∧ ward (1, 4) (3, 6) (1, 2, 3) q3z3 q3z14 = row34 := by decide +kernel
#print axioms component34
def row35 : Int := (16)*X 11 + (16)*X 12 + (32)*X 13 + (-12)*X 14 + (-8)*X 15 + (6)*X 20 + (6)*X 23 + (6)*X 24
theorem component35 : clean (1, 4) (2, 5) = true ∧ ward (1, 4) (2, 5) (1, 1, 3) q0z3 q0z9 = row35 := by decide +kernel
#print axioms component35
def row36 : Int := (24)*X 9 + (16)*X 11 + (-32)*X 12 + (-16)*X 13 + (40)*X 15 + (-6)*X 19 + (-6)*X 20 + (-6)*X 23
theorem component36 : clean (1, 5) (3, 6) = true ∧ ward (1, 5) (3, 6) (1, 3, 2) q0z4 q0z14 = row36 := by decide +kernel
#print axioms component36
theorem inverse0 : (-1)*row13 = 48*X 0 := by decide +kernel
#print axioms inverse0
theorem inverse1 : (-1)*row10 = 12*X 1 := by decide +kernel
#print axioms inverse1
theorem inverse2 : (-1)*row22 + (-4)*row24 + (-4)*row26 = 192*X 2 := by decide +kernel
#print axioms inverse2
theorem inverse3 : (1)*row22 = 96*X 3 := by decide +kernel
#print axioms inverse3
theorem inverse4 : (-1)*row23 = 96*X 4 := by decide +kernel
#print axioms inverse4
theorem inverse5 : (1)*row23 + (2)*row25 = 96*X 5 := by decide +kernel
#print axioms inverse5
theorem inverse6 : (-1)*row22 + (-4)*row24 = 192*X 6 := by decide +kernel
#print axioms inverse6
theorem inverse7 : (-1)*row14 = 48*X 7 := by decide +kernel
#print axioms inverse7
theorem inverse8 : (1)*row11 = 12*X 8 := by decide +kernel
#print axioms inverse8
theorem inverse9 : (240)*row0 + (496)*row1 + (3504)*row2 + (1664)*row3 + (-1472)*row4 + (1514)*row5 + (-1323)*row6 + (-1077)*row7 + (-128)*row8 + (-2520)*row9 + (-1975)*row12 + (642)*row15 + (720)*row16 + (672)*row17 + (-1192)*row18 + (240)*row19 + (332)*row20 + (1656)*row21 + (144)*row27 + (398)*row28 + (902)*row29 + (408)*row30 + (-84)*row31 + (-360)*row32 + (-100)*row33 + (-168)*row34 + (-272)*row35 + (224)*row36 = 21888*X 9 := by decide +kernel
#print axioms inverse9
theorem inverse10 : (240)*row0 + (-720)*row1 + (-144)*row2 + (-768)*row3 + (960)*row4 + (1514)*row5 + (-1323)*row6 + (-1077)*row7 + (480)*row8 + (-2520)*row9 + (-1975)*row12 + (642)*row15 + (720)*row16 + (672)*row17 + (-1192)*row18 + (240)*row19 + (332)*row20 + (1656)*row21 + (144)*row27 + (398)*row28 + (902)*row29 + (408)*row30 + (-84)*row31 + (-360)*row32 + (-100)*row33 + (-168)*row34 + (-272)*row35 + (224)*row36 = 7296*X 10 := by decide +kernel
#print axioms inverse10
theorem inverse11 : (900)*row0 + (796)*row1 + (-312)*row2 + (920)*row3 + (-428)*row4 + (-1514)*row5 + (1323)*row6 + (1077)*row7 + (-176)*row8 + (2520)*row9 + (1975)*row12 + (-642)*row15 + (-720)*row16 + (-672)*row17 + (1192)*row18 + (-240)*row19 + (-332)*row20 + (-1656)*row21 + (-144)*row27 + (-398)*row28 + (-902)*row29 + (-408)*row30 + (84)*row31 + (360)*row32 + (100)*row33 + (168)*row34 + (272)*row35 + (-224)*row36 = 7296*X 11 := by decide +kernel
#print axioms inverse11
theorem inverse12 : (372)*row0 + (1772)*row1 + (-6744)*row2 + (4312)*row3 + (-2236)*row4 + (-10598)*row5 + (9261)*row6 + (7539)*row7 + (-16)*row8 + (17640)*row9 + (13825)*row12 + (-4494)*row15 + (-5040)*row16 + (-4704)*row17 + (8344)*row18 + (-1680)*row19 + (-2324)*row20 + (-11592)*row21 + (-1008)*row27 + (-2786)*row28 + (-6314)*row29 + (-2856)*row30 + (588)*row31 + (2520)*row32 + (700)*row33 + (1176)*row34 + (1904)*row35 + (-1568)*row36 = 65664*X 12 := by decide +kernel
#print axioms inverse12
theorem inverse13 : (-7140)*row0 + (-12476)*row1 + (3144)*row2 + (-13480)*row3 + (12556)*row4 + (19682)*row5 + (-17199)*row6 + (-14001)*row7 + (1984)*row8 + (-32760)*row9 + (-25675)*row12 + (8346)*row15 + (9360)*row16 + (8736)*row17 + (-15496)*row18 + (3120)*row19 + (4316)*row20 + (21528)*row21 + (1872)*row27 + (5174)*row28 + (11726)*row29 + (5304)*row30 + (-1092)*row31 + (-4680)*row32 + (-1300)*row33 + (-2184)*row34 + (-3536)*row35 + (2912)*row36 = 65664*X 13 := by decide +kernel
#print axioms inverse13
theorem inverse14 : (-1128)*row0 + (-872)*row1 + (-600)*row2 + (-1072)*row3 + (1264)*row4 + (1514)*row5 + (-1323)*row6 + (-1077)*row7 + (-128)*row8 + (-2520)*row9 + (-1975)*row12 + (642)*row15 + (720)*row16 + (672)*row17 + (-1192)*row18 + (240)*row19 + (332)*row20 + (1656)*row21 + (144)*row27 + (398)*row28 + (902)*row29 + (408)*row30 + (-84)*row31 + (-360)*row32 + (-100)*row33 + (-168)*row34 + (-272)*row35 + (224)*row36 = 5472*X 14 := by decide +kernel
#print axioms inverse14
theorem inverse15 : (3864)*row0 + (-2776)*row1 + (-6240)*row2 + (-752)*row3 + (1928)*row4 + (-1514)*row5 + (1323)*row6 + (1077)*row7 + (1952)*row8 + (2520)*row9 + (1975)*row12 + (-642)*row15 + (-720)*row16 + (-672)*row17 + (1192)*row18 + (-240)*row19 + (-332)*row20 + (-1656)*row21 + (-144)*row27 + (-398)*row28 + (-902)*row29 + (-408)*row30 + (84)*row31 + (360)*row32 + (100)*row33 + (168)*row34 + (272)*row35 + (-224)*row36 = 65664*X 15 := by decide +kernel
#print axioms inverse15
theorem inverse16 : (-5748)*row0 + (-14764)*row1 + (3480)*row2 + (-14792)*row3 + (18236)*row4 + (42118)*row5 + (-36909)*row6 + (-25491)*row7 + (-640)*row8 + (-51264)*row9 + (-43817)*row12 + (9726)*row15 + (16128)*row16 + (10992)*row17 + (-16736)*row18 + (7536)*row19 + (4420)*row20 + (42408)*row21 + (3744)*row27 + (6946)*row28 + (18106)*row29 + (8016)*row30 + (1380)*row31 + (-3312)*row32 + (-3140)*row33 + (-5016)*row34 + (-7936)*row35 + (2368)*row36 = 10368*X 16 := by decide +kernel
#print axioms inverse16
theorem inverse17 : (-39540)*row0 + (13588)*row1 + (-26664)*row2 + (-2824)*row3 + (-15812)*row4 + (-31834)*row5 + (172179)*row6 + (120621)*row7 + (-2624)*row8 + (110448)*row9 + (167591)*row12 + (-19842)*row15 + (59904)*row16 + (-8112)*row17 + (30512)*row18 + (-53904)*row19 + (23108)*row20 + (-189720)*row21 + (-17568)*row27 + (-24958)*row28 + (-49510)*row29 + (24096)*row30 + (-8220)*row31 + (2880)*row32 + (22460)*row33 + (8184)*row34 + (16768)*row35 + (5504)*row36 = 196992*X 17 := by decide +kernel
#print axioms inverse17
theorem inverse18 : (-187284)*row0 + (-2828)*row1 + (-92328)*row2 + (-68488)*row3 + (604)*row4 + (-141958)*row5 + (-11475)*row6 + (58035)*row7 + (-2624)*row8 + (61200)*row9 + (15401)*row12 + (-83454)*row15 + (-137088)*row16 + (-8112)*row17 + (16832)*row18 + (-4656)*row19 + (-19300)*row20 + (-33768)*row21 + (-1152)*row27 + (350)*row28 + (-32410)*row29 + (-57984)*row30 + (-12324)*row31 + (2880)*row32 + (1940)*row33 + (24600)*row34 + (38656)*row35 + (32864)*row36 = 196992*X 18 := by decide +kernel
#print axioms inverse18
theorem inverse19 : (43212)*row0 + (38324)*row1 + (7224)*row2 + (49624)*row3 + (-50212)*row4 + (-153314)*row5 + (91935)*row6 + (71025)*row7 + (7232)*row8 + (152640)*row9 + (130939)*row12 + (-29946)*row15 + (-61200)*row16 + (-40704)*row17 + (52072)*row18 + (-3984)*row19 + (-11804)*row20 + (-132552)*row21 + (4176)*row27 + (-9206)*row28 + (-35630)*row29 + (-46992)*row30 + (7140)*row31 + (10080)*row32 + (1660)*row33 + (14280)*row34 + (14912)*row35 + (-10832)*row36 = 98496*X 19 := by decide +kernel
#print axioms inverse19
theorem inverse20 : (91452)*row0 + (34052)*row1 + (30264)*row2 + (61240)*row3 + (-39652)*row4 + (10438)*row5 + (53271)*row6 + (17169)*row7 + (656)*row8 + (58572)*row9 + (53563)*row12 + (3678)*row15 + (21960)*row16 + (-12336)*row17 + (25888)*row18 + (-13200)*row19 + (-4580)*row20 + (-37728)*row21 + (-12024)*row27 + (-14366)*row28 + (-21566)*row29 + (16548)*row30 + (-3588)*row31 + (5436)*row32 + (5500)*row33 + (-1020)*row34 + (1280)*row35 + (-19160)*row36 = 49248*X 20 := by decide +kernel
#print axioms inverse20
theorem inverse21 : (-111)*row0 + (463)*row1 + (-294)*row2 + (338)*row3 + (-515)*row4 + (-1546)*row5 + (837)*row6 + (543)*row7 + (-80)*row8 + (1692)*row9 + (1391)*row12 + (-222)*row15 + (-576)*row16 + (-516)*row17 + (554)*row18 + (24)*row19 + (-352)*row20 + (-1152)*row21 + (36)*row27 + (-70)*row28 + (-322)*row29 + (-456)*row30 + (132)*row31 + (72)*row32 + (-10)*row33 + (102)*row34 + (304)*row35 + (-28)*row36 = 1296*X 21 := by decide +kernel
#print axioms inverse21
theorem inverse22 : (86124)*row0 + (20852)*row1 + (34008)*row2 + (48376)*row3 + (-24484)*row4 + (6946)*row5 + (39105)*row6 + (9375)*row7 + (1856)*row8 + (46800)*row9 + (47533)*row12 + (10698)*row15 + (26496)*row16 + (-15216)*row17 + (26176)*row18 + (-4848)*row19 + (-2420)*row20 + (-32904)*row21 + (-3456)*row27 + (-10730)*row28 + (-13250)*row29 + (8448)*row30 + (6348)*row31 + (3168)*row32 + (2020)*row33 + (-3720)*row34 + (-5632)*row35 + (-16928)*row36 = 65664*X 22 := by decide +kernel
#print axioms inverse22
theorem inverse23 : (-732)*row0 + (-356)*row1 + (-216)*row2 + (-568)*row3 + (436)*row4 + (562)*row5 + (-975)*row6 + (-465)*row7 + (-32)*row8 + (-1224)*row9 + (-1115)*row12 + (42)*row15 + (288)*row17 + (-440)*row18 + (144)*row19 + (76)*row20 + (984)*row21 + (96)*row27 + (166)*row28 + (334)*row29 + (24)*row30 + (12)*row31 + (-72)*row32 + (-60)*row33 + (-48)*row34 + (-64)*row35 + (160)*row36 = 576*X 23 := by decide +kernel
#print axioms inverse23
theorem inverse24 : (-67380)*row0 + (19892)*row1 + (-44616)*row2 + (-7976)*row3 + (-21988)*row4 + (-126062)*row5 + (68121)*row6 + (51639)*row7 + (-6016)*row8 + (107280)*row9 + (95389)*row12 + (-18390)*row15 + (-48240)*row16 + (-28608)*row17 + (30616)*row18 + (336)*row19 + (-5828)*row20 + (-102744)*row21 + (6768)*row27 + (-2042)*row28 + (-19394)*row29 + (-39648)*row30 + (5628)*row31 + (3600)*row32 + (-140)*row33 + (11256)*row34 + (26432)*row35 + (9616)*row36 = 98496*X 24 := by decide +kernel
#print axioms inverse24
theorem inverse25 : (-14448)*row0 + (-8336)*row1 + (-3552)*row2 + (-12256)*row3 + (10000)*row4 + (16610)*row5 + (-11943)*row6 + (-7737)*row7 + (-320)*row8 + (-24768)*row9 + (-22123)*row12 + (4170)*row15 + (5904)*row16 + (7152)*row17 + (-9136)*row18 + (1968)*row19 + (5276)*row20 + (13032)*row21 + (1728)*row27 + (2534)*row28 + (7214)*row29 + (3072)*row30 + (-1236)*row31 + (-1584)*row32 + (-820)*row33 + (-1104)*row34 + (-2048)*row35 + (3296)*row36 = 98496*X 25 := by decide +kernel
#print axioms inverse25
theorem inverse26 : (22980)*row0 + (26972)*row1 + (1032)*row2 + (32104)*row3 + (-34924)*row4 + (-101474)*row5 + (-28737)*row6 + (33)*row7 + (4160)*row8 + (59328)*row9 + (3283)*row12 + (-20010)*row15 + (-84960)*row16 + (-21840)*row17 + (21184)*row18 + (12720)*row19 + (-26636)*row20 + (8424)*row21 + (-11520)*row27 + (-566)*row28 + (-17630)*row29 + (-42672)*row30 + (2388)*row31 + (6912)*row32 + (-5300)*row33 + (10248)*row34 + (12032)*row35 + (-6368)*row36 = 393984*X 26 := by decide +kernel
#print axioms inverse26
theorem inverse27 : (-98220)*row0 + (-123188)*row1 + (1704)*row2 + (-142456)*row3 + (154852)*row4 + (386702)*row5 + (-277353)*row6 + (-197367)*row7 + (-11456)*row8 + (-428688)*row9 + (-349045)*row12 + (83622)*row15 + (167040)*row16 + (114864)*row17 + (-152512)*row18 + (47472)*row19 + (41684)*row20 + (333576)*row21 + (22464)*row27 + (35450)*row28 + (153746)*row29 + (83712)*row30 + (1716)*row31 + (-28800)*row32 + (-19780)*row33 + (-40344)*row34 + (-55808)*row35 + (28256)*row36 = 393984*X 27 := by decide +kernel
#print axioms inverse27
theorem inverse28 : (3588)*row0 + (1564)*row1 + (1416)*row2 + (2792)*row3 + (-2348)*row4 + (-3298)*row5 + (2367)*row6 + (2145)*row7 + (832)*row8 + (5040)*row9 + (3923)*row12 + (-906)*row15 + (-576)*row16 + (-1488)*row17 + (2816)*row18 + (-1488)*row19 + (-268)*row20 + (-3384)*row21 + (-1174)*row28 + (-2110)*row29 + (-384)*row30 + (276)*row31 + (576)*row32 + (188)*row33 + (840)*row34 + (256)*row35 + (-736)*row36 = 20736*X 28 := by decide +kernel
#print axioms inverse28
theorem inverse29 : (76236)*row0 + (-1772)*row1 + (39576)*row2 + (25784)*row3 + (2236)*row4 + (104762)*row5 + (-72531)*row6 + (-53709)*row7 + (2752)*row8 + (-87408)*row9 + (-94423)*row12 + (9282)*row15 + (13248)*row16 + (7440)*row17 + (-32512)*row18 + (12624)*row19 + (2780)*row20 + (96408)*row21 + (-1728)*row27 + (18974)*row28 + (11558)*row29 + (26112)*row30 + (-7428)*row31 + (-1152)*row32 + (-5260)*row33 + (-9384)*row34 + (-17408)*row35 + (-13024)*row36 = 393984*X 29 := by decide +kernel
#print axioms inverse29
theorem inverse30 : (-20904)*row0 + (-8728)*row1 + (-7248)*row2 + (-15248)*row3 + (11384)*row4 + (26602)*row5 + (-15291)*row6 + (-5493)*row7 + (-1984)*row8 + (-30852)*row9 + (-26879)*row12 + (4650)*row15 + (11160)*row16 + (10416)*row17 + (-11408)*row18 + (-384)*row19 + (1612)*row20 + (26352)*row21 + (-4608)*row27 + (70)*row28 + (7198)*row29 + (7692)*row30 + (-1644)*row31 + (-2160)*row32 + (160)*row33 + (-1920)*row34 + (-1024)*row35 + (4384)*row36 = 98496*X 30 := by decide +kernel
#print axioms inverse30
theorem inverse31 : (-948)*row0 + (8468)*row1 + (-4584)*row2 + (6712)*row3 + (-9796)*row4 + (-28710)*row5 + (25629)*row6 + (18051)*row7 + (-832)*row8 + (32184)*row9 + (31689)*row12 + (-6030)*row15 + (-13104)*row16 + (-8400)*row17 + (12240)*row18 + (-4368)*row19 + (-2820)*row20 + (-31416)*row21 + (-1344)*row27 + (-3474)*row28 + (-11370)*row29 + (-3960)*row30 + (252)*row31 + (1536)*row32 + (1820)*row33 + (2328)*row34 + (5376)*row35 + (-672)*row36 = 65664*X 31 := by decide +kernel
#print axioms inverse31
theorem inverse32 : (-1524)*row0 + (244)*row1 + (-1032)*row2 + (-424)*row3 + (-68)*row4 + (-2302)*row5 + (2097)*row6 + (1263)*row7 + (-416)*row8 + (2016)*row9 + (2093)*row12 + (-6)*row15 + (-1008)*row16 + (-336)*row17 + (176)*row18 + (-336)*row19 + (44)*row20 + (-2520)*row21 + (38)*row28 + (-466)*row29 + (-672)*row30 + (-84)*row31 + (-72)*row32 + (140)*row33 + (-96)*row34 + (448)*row35 + (224)*row36 = 5184*X 32 := by decide +kernel
#print axioms inverse32
theorem inverse33 : (-13884)*row0 + (-10788)*row1 + (-1656)*row2 + (-13848)*row3 + (12180)*row4 + (18950)*row5 + (-18093)*row6 + (-14067)*row7 + (960)*row8 + (-31032)*row9 + (-22969)*row12 + (8238)*row15 + (9648)*row16 + (9552)*row17 + (-10288)*row18 + (3216)*row19 + (2564)*row20 + (22008)*row21 + (2112)*row27 + (2354)*row28 + (9290)*row29 + (1272)*row30 + (-1308)*row31 + (-1632)*row32 + (-1340)*row33 + (-792)*row34 + (-3584)*row35 + (3488)*row36 = 65664*X 33 := by decide +kernel
#print axioms inverse33
theorem inverse34 : (10932)*row0 + (4748)*row1 + (3336)*row2 + (7912)*row3 + (-5596)*row4 + (-4326)*row5 + (4857)*row6 + (2103)*row7 + (128)*row8 + (9018)*row9 + (6573)*row12 + (-1098)*row15 + (-36)*row16 + (240)*row17 + (4080)*row18 + (-696)*row19 + (-1548)*row20 + (-4164)*row21 + (-1056)*row27 + (-2526)*row28 + (-2574)*row29 + (162)*row30 + (-144)*row31 + (816)*row32 + (290)*row33 + (168)*row34 + (576)*row35 + (-2352)*row36 = 32832*X 34 := by decide +kernel
#print axioms inverse34
theorem inverse35 : (5508)*row0 + (8860)*row1 + (-888)*row2 + (9704)*row3 + (-11180)*row4 + (-25706)*row5 + (31371)*row6 + (16149)*row7 + (832)*row8 + (32112)*row9 + (31999)*row12 + (-8562)*row15 + (-6048)*row16 + (-6192)*row17 + (9040)*row18 + (-4752)*row19 + (-3260)*row20 + (-29688)*row21 + (-5952)*row27 + (-4430)*row28 + (-9302)*row29 + (-6528)*row30 + (660)*row31 + (2112)*row32 + (1980)*row33 + (3144)*row34 + (4352)*row35 + (-1760)*row36 = 65664*X 35 := by decide +kernel
#print axioms inverse35
theorem inverse36 : (-180)*row0 + (-268)*row1 + (24)*row2 + (-296)*row3 + (332)*row4 + (710)*row5 + (-663)*row6 + (-417)*row7 + (-16)*row8 + (-927)*row9 + (-799)*row12 + (120)*row15 + (270)*row16 + (144)*row17 + (-304)*row18 + (108)*row19 + (80)*row20 + (762)*row21 + (48)*row27 + (116)*row28 + (272)*row29 + (165)*row30 + (6)*row31 + (-60)*row32 + (-45)*row33 + (-84)*row34 + (-128)*row35 + (56)*row36 = 864*X 36 := by decide +kernel
#print axioms inverse36

end R2456.WardRank42x0
