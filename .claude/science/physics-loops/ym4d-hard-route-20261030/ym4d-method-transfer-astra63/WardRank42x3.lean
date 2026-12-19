namespace R2456.WardRank42x3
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
def fEAA (_ : C) (_ : C) (_ : Tr) : Int := 0
def fEAL (u : C) (v : C) (z : Tr) : Int :=
   X 0*eps u.1 v.1 v.2*(s3 fun c => ha z u.2 c c) +
   X 1*d u.2 v.2*(s3 fun a => eps u.1 v.1 a*(s3 fun c => ha z a c c)) +
   X 2*(s3 fun a => eps u.1 v.1 a*ha z a u.2 v.2) +
   X 3*(s3 fun a => eps u.1 v.1 a*ha z a v.2 u.2) +
   X 4*(s3 fun c => eps u.1 v.1 c*ha z u.2 v.2 c) +
   X 5*d u.2 v.1*(s3 fun a => eps u.1 v.2 a*(s3 fun c => ha z a c c)) +
   X 6*(s3 fun a => eps u.1 v.2 a*ha z a u.2 v.1) +
   X 7*(s3 fun c => eps u.1 v.2 c*ha z u.2 v.1 c) +
   X 8*d u.2 v.1*(s3 fun a => (s3 fun c => eps u.1 a c*ha z a v.2 c))
def fEAB (_ : C) (_ : C) (_ : Tr) : Int := 0
def fEBB (_ : C) (_ : C) (_ : Tr) : Int := 0
def fEBL (u : C) (v : C) (z : Tr) : Int :=
   X 22*eps u.1 v.1 v.2*(s3 fun c => ha z u.2 c c) +
   X 23*d u.2 v.2*(s3 fun a => eps u.1 v.1 a*(s3 fun c => ha z a c c)) +
   X 24*(s3 fun a => eps u.1 v.1 a*ha z a u.2 v.2) +
   X 25*(s3 fun a => eps u.1 v.1 a*ha z a v.2 u.2) +
   X 26*(s3 fun c => eps u.1 v.1 c*ha z u.2 v.2 c) +
   X 27*d u.2 v.1*(s3 fun a => eps u.1 v.2 a*(s3 fun c => ha z a c c)) +
   X 28*(s3 fun a => eps u.1 v.2 a*ha z a u.2 v.1) +
   X 29*(s3 fun c => eps u.1 v.2 c*ha z u.2 v.1 c) +
   X 30*d u.2 v.1*(s3 fun a => (s3 fun c => eps u.1 a c*ha z a v.2 c))
def fELL (_ : C) (_ : C) (_ : Tr) : Int := 0
def fJUA (u : C) (v : C) (z : Tr) : Int :=
   X 9*d u.2 v.2*(s3 fun a => eps u.1 v.1 a*(s3 fun c => ha z a c c)) +
   X 10*(s3 fun a => eps u.1 v.1 a*ha z a u.2 v.2) +
   X 11*(s3 fun a => eps u.1 v.1 a*ha z a v.2 u.2) +
   X 12*(s3 fun c => eps u.1 v.1 c*ha z u.2 v.2 c) +
   X 13*d u.2 v.1*(s3 fun a => (s3 fun c => eps u.1 a c*ha z a v.2 c))
def fJVA (u : Triple) (v : C) (z : Tr) : Int :=
   X 14*d u.1 u.2.1*d u.2.2 v.1*(s3 fun c => ha z v.2 c c) +
   X 15*d u.1 u.2.1*d v.1 v.2*(s3 fun c => ha z u.2.2 c c) +
   X 16*d u.1 u.2.1*ha z u.2.2 v.1 v.2 +
   X 17*d u.1 u.2.1*ha z v.1 v.2 u.2.2 +
   X 18*d u.1 v.1*d u.2.1 v.2*(s3 fun c => ha z u.2.2 c c) +
   X 19*d u.1 v.1*ha z u.2.1 u.2.2 v.2 +
   X 20*d u.1 v.1*ha z u.2.1 v.2 u.2.2 +
   X 21*d v.1 v.2*ha z u.1 u.2.1 u.2.2
def fJUB (u : C) (v : C) (z : Tr) : Int :=
   X 31*d u.2 v.2*(s3 fun a => eps u.1 v.1 a*(s3 fun c => ha z a c c)) +
   X 32*(s3 fun a => eps u.1 v.1 a*ha z a u.2 v.2) +
   X 33*(s3 fun a => eps u.1 v.1 a*ha z a v.2 u.2) +
   X 34*(s3 fun c => eps u.1 v.1 c*ha z u.2 v.2 c) +
   X 35*d u.2 v.1*(s3 fun a => (s3 fun c => eps u.1 a c*ha z a v.2 c))
def fJVB (u : Triple) (v : C) (z : Tr) : Int :=
   X 36*d u.1 u.2.1*d u.2.2 v.1*(s3 fun c => ha z v.2 c c) +
   X 37*d u.1 u.2.1*d v.1 v.2*(s3 fun c => ha z u.2.2 c c) +
   X 38*d u.1 u.2.1*ha z u.2.2 v.1 v.2 +
   X 39*d u.1 u.2.1*ha z v.1 v.2 u.2.2 +
   X 40*d u.1 v.1*d u.2.1 v.2*(s3 fun c => ha z u.2.2 c c) +
   X 41*d u.1 v.1*ha z u.2.1 u.2.2 v.2 +
   X 42*d u.1 v.1*ha z u.2.1 v.2 u.2.2 +
   X 43*d v.1 v.2*ha z u.1 u.2.1 u.2.2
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


def q0z1 : Terms := [(6,0,1,1),(-6,0,2,2)]
def q0z2 : Terms := [(-6,0,2,3),(-3,1,1,1),(3,1,2,2),(3,1,3,3),(-6,2,1,2),(-6,3,1,3)]
def q0z4 : Terms := [(6,0,3,6),(-4,1,2,6),(8,1,3,5),(8,2,1,6),(-4,2,3,4),(-10,3,1,5),(2,3,2,4),(3,4,1,1),(-3,4,2,2)]
def q0z9 : Terms := [(4,1,1,6),(4,1,3,4),(8,2,2,6),(8,2,3,5),(-2,3,1,4),(-10,3,2,5),(6,3,3,6),(6,4,1,2)]
def q0z11 : Terms := []
def q0z14 : Terms := []
def q0z16 : Terms := [(-6,0,4,4),(6,0,5,5)]
def q0z18 : Terms := [(-12,0,4,5),(12,1,4,6),(12,2,5,6),(-6,3,4,4),(-6,3,5,5),(6,3,6,6)]
def q0z20 : Terms := []
def q3z0 : Terms := [(6,0,1,1),(6,0,2,2),(-6,0,3,3),(12,1,2,3),(-12,2,1,3),(-12,3,1,2)]
def q3z3 : Terms := [(-8,0,2,5),(-4,0,3,6),(6,1,2,6),(-6,1,3,5),(-2,2,1,6),(2,2,3,4),(10,3,1,5),(-10,3,2,4),(-6,5,2,3)]
def q3z5 : Terms := [(2,0,3,4),(-2,1,1,5),(-4,1,2,4),(2,2,1,4),(-4,2,2,5),(-8,3,2,6),(-2,3,3,5),(3,4,1,3),(-3,6,3,3)]
def q3z7 : Terms := [(6,0,2,3),(3,1,1,1),(-3,1,2,2),(3,1,3,3),(6,2,1,2),(6,3,1,3)]
def q3z8 : Terms := [(8,0,2,4),(2,1,1,6),(6,1,3,4),(6,2,2,6),(2,2,3,5),(2,3,1,4),(2,3,2,5),(4,3,3,6),(3,5,1,3),(-3,6,2,3)]
def q3z9 : Terms := [(8,0,2,5),(4,0,3,6),(-6,1,2,6),(6,1,3,5),(2,2,1,6),(-2,2,3,4),(2,3,1,5),(-2,3,2,4),(6,5,2,3)]
def q3z11 : Terms := []
def q3z12 : Terms := [(2,0,3,4),(2,1,1,5),(2,2,2,5),(2,2,3,6),(6,3,3,5),(-3,4,1,3),(-3,6,3,3)]
def q3z14 : Terms := []
def q3z15 : Terms := [(6,0,4,4),(6,0,5,5),(-6,0,6,6),(-12,1,5,6),(12,2,4,6),(12,3,4,5)]
def q3z17 : Terms := [(6,0,4,6),(6,1,4,5),(-3,2,4,4),(3,2,5,5),(3,2,6,6),(6,3,5,6)]
def q3z20 : Terms := []
def row0 : Int := (-4)*X 11 + (4)*X 14 + (-4)*X 16
theorem component0 : zv 1 1 (2, 3) (1, 1, 1) = row0 := by decide +kernel
#print axioms component0
def row1 : Int := (4)*X 10 + (8)*X 15 + (-8)*X 21
theorem component1 : zv 1 2 (3, 3) (1, 1, 3) = row1 := by decide +kernel
#print axioms component1
def row2 : Int := (8)*X 0 + (-8)*X 5 + (8)*X 7
theorem component2 : tv 1 (1, 2) (1, 2, 1) = row2 := by decide +kernel
#print axioms component2
def row3 : Int := (-16)*X 3 + (16)*X 5 + (-16)*X 8
theorem component3 : tv 1 (2, 2) (1, 1, 1) = row3 := by decide +kernel
#print axioms component3
def row4 : Int := (-32)*X 25 + (16)*X 27 + (16)*X 28
theorem component4 : tv 1 (5, 5) (1, 2, 2) = row4 := by decide +kernel
#print axioms component4
def row5 : Int := (8)*X 23 + (24)*X 27 + (-32)*X 30
theorem component5 : tv 1 (5, 5) (1, 1, 1) = row5 := by decide +kernel
#print axioms component5
def row6 : Int := (-4)*X 33 + (4)*X 36 + (-24)*X 39 + (4)*X 42
theorem component6 : zv 1 1 (5, 6) (1, 1, 1) = row6 := by decide +kernel
#print axioms component6
def row7 : Int := (-4)*X 9 + (4)*X 13 + (-12)*X 14 + (4)*X 16 + (4)*X 20
theorem component7 : zv 1 1 (1, 2) (2, 2, 3) = row7 := by decide +kernel
#print axioms component7
def row8 : Int := (-4)*X 10 + (-4)*X 12 + (-4)*X 14 + (12)*X 16 + (-4)*X 20
theorem component8 : zv 1 1 (2, 3) (1, 2, 2) = row8 := by decide +kernel
#print axioms component8
def row9 : Int := (4)*X 9 + (-8)*X 15 + (-8)*X 18 + (8)*X 19 + (8)*X 21
theorem component9 : zv 1 2 (1, 1) (2, 2, 3) = row9 := by decide +kernel
#print axioms component9
def row10 : Int := (4)*X 32 + (8)*X 37 + (8)*X 38 + (-8)*X 41 + (-8)*X 43
theorem component10 : zv 1 2 (6, 6) (1, 1, 3) = row10 := by decide +kernel
#print axioms component10
def row11 : Int := (8)*X 1 + (-8)*X 3 + (-16)*X 4 + (8)*X 5 + (-8)*X 8
theorem component11 : tv 1 (2, 2) (2, 2, 1) = row11 := by decide +kernel
#print axioms component11
def row12 : Int := (-8)*X 0 + (8)*X 2 + (8)*X 5 + (24)*X 6 + (8)*X 7
theorem component12 : tv 1 (1, 3) (1, 1, 3) = row12 := by decide +kernel
#print axioms component12
def row13 : Int := (8)*X 34 + (8)*X 36 + (-16)*X 37 + (-16)*X 39 + (16)*X 43
theorem component13 : zv 1 1 (5, 5) (1, 2, 3) = row13 := by decide +kernel
#print axioms component13
def row14 : Int := (4)*X 9 + (-8)*X 10 + (-40)*X 15 + (-8)*X 18 + (-16)*X 21
theorem component14 : zv 0 1 (2, 2) (1, 1, 1) = row14 := by decide +kernel
#print axioms component14
def row15 : Int := (4)*X 31 + (-20)*X 33 + (-4)*X 34 + (-40)*X 39 + (-8)*X 42
theorem component15 : zv 0 1 (5, 5) (2, 2, 1) = row15 := by decide +kernel
#print axioms component15
def row16 : Int := (24)*X 24 + (32)*X 26 + (16)*X 27 + (24)*X 28 + (16)*X 29
theorem component16 : tv 1 (6, 6) (1, 1, 1) = row16 := by decide +kernel
#print axioms component16
def row17 : Int := (-4)*X 31 + (4)*X 34 + (-4)*X 36 + (-8)*X 39 + (16)*X 40 + (-4)*X 42
theorem component17 : zv 1 1 (4, 5) (1, 1, 3) = row17 := by decide +kernel
#print axioms component17
def row18 : Int := (-4)*X 31 + (4)*X 35 + (-20)*X 36 + (8)*X 39 + (8)*X 40 + (4)*X 42
theorem component18 : zv 1 1 (4, 5) (2, 2, 3) = row18 := by decide +kernel
#print axioms component18
def row19 : Int := (4)*X 9 + (-4)*X 10 + (-4)*X 12 + (-4)*X 13 + (-40)*X 17 + (-8)*X 20
theorem component19 : zv 0 1 (2, 2) (2, 2, 1) = row19 := by decide +kernel
#print axioms component19
def row20 : Int := (8)*X 31 + (-4)*X 33 + (4)*X 34 + (-40)*X 37 + (-8)*X 40 + (-16)*X 43
theorem component20 : zv 0 1 (5, 5) (1, 1, 1) = row20 := by decide +kernel
#print axioms component20
def row21 : Int := (16)*X 22 + (-24)*X 23 + (32)*X 26 + (-24)*X 27 + (-16)*X 28 + (16)*X 29
theorem component21 : tv 1 (4, 4) (1, 2, 2) = row21 := by decide +kernel
#print axioms component21
def row22 : Int := (-2)*X 9 + (4)*X 10 + (2)*X 11 + (6)*X 12 + (-20)*X 16 + (-8)*X 19 + (-4)*X 20
theorem component22 : zv 0 1 (1, 2) (1, 1, 2) = row22 := by decide +kernel
#print axioms component22
def row23 : Int := (-10)*X 31 + (2)*X 33 + (2)*X 34 + (8)*X 35 + (-20)*X 36 + (-8)*X 40 + (-4)*X 42
theorem component23 : zv 0 1 (4, 5) (2, 2, 2) = row23 := by decide +kernel
#print axioms component23
def row24 : Int := (8)*X 22 + (4)*X 23 + (16)*X 26 + (-4)*X 27 + (-8)*X 28 + (-8)*X 29 + (16)*X 30
theorem component24 : tv 0 (4, 5) (1, 1, 3) = row24 := by decide +kernel
#print axioms component24
def row25 : Int := (8)*X 0 + (4)*X 1 + (4)*X 2 + (4)*X 3 + (8)*X 4 + (-4)*X 5 + (-12)*X 6 + (4)*X 8
theorem component25 : tv 0 (1, 2) (1, 1, 3) = row25 := by decide +kernel
#print axioms component25
def row26 : Int := (-2)*X 31 + (-6)*X 32 + (4)*X 33 + (-2)*X 34 + (-2)*X 35 + (-20)*X 38 + (-8)*X 41 + (-4)*X 42
theorem component26 : zv 0 1 (4, 5) (1, 1, 2) = row26 := by decide +kernel
#print axioms component26
def row27 : Int := (48)*X 2 + (48)*X 6
theorem component27 : clean (1, 2) (3, 6) = true ∧ ward (1, 2) (3, 6) (1, 2, 3) q0z1 q0z14 = row27 := by decide +kernel
#print axioms component27
def row28 : Int := (48)*X 24 + (48)*X 28
theorem component28 : clean (3, 6) (4, 5) = true ∧ ward (3, 6) (4, 5) (1, 2, 3) q0z14 q0z16 = row28 := by decide +kernel
#print axioms component28
def row29 : Int := (24)*X 3 + (24)*X 4 + (24)*X 7
theorem component29 : clean (1, 2) (3, 6) = true ∧ ward (1, 2) (3, 6) (1, 3, 2) q0z1 q0z14 = row29 := by decide +kernel
#print axioms component29
def row30 : Int := (24)*X 25 + (24)*X 26 + (24)*X 29
theorem component30 : clean (3, 6) (4, 5) = true ∧ ward (3, 6) (4, 5) (1, 3, 2) q0z14 q0z16 = row30 := by decide +kernel
#print axioms component30
def row31 : Int := (16)*X 1 + (48)*X 3 + (16)*X 5 + (-16)*X 8 + (-24)*X 10
theorem component31 : clean (1, 5) (3, 3) = true ∧ ward (1, 5) (3, 3) (1, 2, 3) q0z4 q0z11 = row31 := by decide +kernel
#print axioms component31
def row32 : Int := (16)*X 1 + (-16)*X 3 + (-16)*X 5 + (16)*X 8 + (-24)*X 19 + (-24)*X 21
theorem component32 : clean (1, 4) (3, 3) = true ∧ ward (1, 4) (3, 3) (1, 2, 3) q3z3 q3z11 = row32 := by decide +kernel
#print axioms component32
def row33 : Int := (16)*X 23 + (16)*X 24 + (-16)*X 27 + (-16)*X 28 + (-24)*X 41 + (-24)*X 43
theorem component33 : clean (1, 4) (6, 6) = true ∧ ward (1, 4) (6, 6) (1, 2, 3) q3z3 q3z20 = row33 := by decide +kernel
#print axioms component33
def row34 : Int := (16)*X 23 + (16)*X 24 + (32)*X 25 + (16)*X 27 + (16)*X 28 + (-24)*X 32
theorem component34 : clean (1, 5) (6, 6) = true ∧ ward (1, 5) (6, 6) (1, 2, 3) q0z4 q0z20 = row34 := by decide +kernel
#print axioms component34
def row35 : Int := (16)*X 23 + (16)*X 24 + (-16)*X 25 + (-8)*X 27 + (-56)*X 28 + (12)*X 32
theorem component35 : clean (1, 5) (5, 5) = true ∧ ward (1, 5) (5, 5) (1, 3, 2) q0z4 q0z18 = row35 := by decide +kernel
#print axioms component35
def row36 : Int := (-24)*X 1 + (24)*X 3 + (-24)*X 4 + (-24)*X 5 + (-24)*X 6 + (24)*X 7 + (-24)*X 8
theorem component36 : clean (1, 1) (3, 6) = true ∧ ward (1, 1) (3, 6) (2, 3, 1) q3z0 q3z14 = row36 := by decide +kernel
#print axioms component36
def row37 : Int := (32)*X 0 + (12)*X 4 + (-20)*X 5 + (-48)*X 6 + (-20)*X 7 + (-6)*X 19 + (-6)*X 20
theorem component37 : clean (2, 3) (2, 4) = true ∧ ward (2, 3) (2, 4) (1, 1, 2) q3z7 q3z8 = row37 := by decide +kernel
#print axioms component37
def row38 : Int := (-8)*X 1 + (-8)*X 3 + (48)*X 5 + (-48)*X 8 + (-6)*X 9 + (12)*X 15 + (12)*X 18
theorem component38 : clean (3, 3) (3, 4) = true ∧ ward (3, 3) (3, 4) (1, 2, 1) q3z11 q3z12 = row38 := by decide +kernel
#print axioms component38
def row39 : Int := (24)*X 23 + (-24)*X 25 + (24)*X 26 + (24)*X 27 + (24)*X 28 + (-24)*X 29 + (72)*X 30
theorem component39 : clean (3, 6) (4, 4) = true ∧ ward (3, 6) (4, 4) (1, 3, 2) q3z14 q3z15 = row39 := by decide +kernel
#print axioms component39
def row40 : Int := (8)*X 0 + (8)*X 4 + (-24)*X 5 + (24)*X 8 + (6)*X 12 + (6)*X 13 + (-12)*X 17 + (-12)*X 20 + (-12)*X 21
theorem component40 : clean (3, 3) (3, 4) = true ∧ ward (3, 3) (3, 4) (1, 1, 2) q3z11 q3z12 = row40 := by decide +kernel
#print axioms component40
def row41 : Int := (-8)*X 22 + (32)*X 23 + (-8)*X 24 + (32)*X 27 + (8)*X 29 + (-32)*X 30 + (-6)*X 31 + (-12)*X 37 + (-12)*X 40
theorem component41 : clean (1, 6) (6, 6) = true ∧ ward (1, 6) (6, 6) (1, 2, 1) q3z5 q3z20 = row41 := by decide +kernel
#print axioms component41
def row42 : Int := (32)*X 22 + (32)*X 23 + (12)*X 24 + (-12)*X 25 + (-16)*X 28 + (-40)*X 29 + (12)*X 40 + (12)*X 41 + (6)*X 42
theorem component42 : clean (2, 5) (4, 6) = true ∧ ward (2, 5) (4, 6) (2, 3, 3) q3z9 q3z17 = row42 := by decide +kernel
#print axioms component42
def row43 : Int := (-12)*X 1 + (-8)*X 3 + (-16)*X 4 + (-12)*X 5 + (-36)*X 6 + (-16)*X 7 + (-20)*X 8 + (6)*X 10 + (-6)*X 11 + (6)*X 13
theorem component43 : clean (1, 3) (2, 5) = true ∧ ward (1, 3) (2, 5) (2, 2, 1) q0z2 q0z9 = row43 := by decide +kernel
#print axioms component43
theorem inverse0 : (12)*row2 + (-14)*row3 + (12)*row9 + (-6)*row11 + (12)*row12 + (12)*row25 + (-3)*row27 + (-8)*row29 + (4)*row32 + (8)*row38 = 96*X 0 := by decide +kernel
#print axioms inverse0
theorem inverse1 : (-6)*row2 + (11)*row3 + (-12)*row9 + (18)*row11 + (-30)*row12 + (-24)*row25 + (7)*row27 + (16)*row29 + (-4)*row32 + (-4)*row36 + (-8)*row38 = 144*X 1 := by decide +kernel
#print axioms inverse1
theorem inverse2 : (-6)*row2 + (5)*row3 + (-3)*row9 + (6)*row12 + (12)*row25 + (1)*row27 + (-2)*row29 + (-1)*row32 + (2)*row36 + (-2)*row38 = 144*X 2 := by decide +kernel
#print axioms inverse2
theorem inverse3 : (-5)*row3 + (3)*row9 + (1)*row32 + (2)*row38 = 48*X 3 := by decide +kernel
#print axioms inverse3
theorem inverse4 : (-6)*row2 + (20)*row3 + (-12)*row9 + (-30)*row12 + (-24)*row25 + (7)*row27 + (16)*row29 + (-4)*row32 + (-4)*row36 + (-8)*row38 = 288*X 4 := by decide +kernel
#print axioms inverse4
theorem inverse5 : (3)*row2 + (-16)*row3 + (15)*row9 + (-9)*row11 + (33)*row12 + (30)*row25 + (-8)*row27 + (-14)*row29 + (5)*row32 + (2)*row36 + (10)*row38 = 144*X 5 := by decide +kernel
#print axioms inverse5
theorem inverse6 : (6)*row2 + (-5)*row3 + (3)*row9 + (-6)*row12 + (-12)*row25 + (2)*row27 + (2)*row29 + (1)*row32 + (-2)*row36 + (2)*row38 = 144*X 6 := by decide +kernel
#print axioms inverse6
theorem inverse7 : (6)*row2 + (10)*row3 + (-6)*row9 + (30)*row12 + (24)*row25 + (-7)*row27 + (-4)*row29 + (-2)*row32 + (4)*row36 + (-4)*row38 = 288*X 7 := by decide +kernel
#print axioms inverse7
theorem inverse8 : (3)*row2 + (-10)*row3 + (6)*row9 + (-9)*row11 + (33)*row12 + (30)*row25 + (-8)*row27 + (-14)*row29 + (2)*row32 + (2)*row36 + (4)*row38 = 144*X 8 := by decide +kernel
#print axioms inverse8
theorem inverse9 : (-324)*row0 + (648)*row1 + (-1590)*row2 + (2924)*row3 + (324)*row7 + (-1296)*row8 + (-3180)*row9 + (1530)*row11 + (3030)*row12 + (162)*row14 + (54)*row19 + (-648)*row22 + (-2400)*row25 + (-305)*row27 + (1000)*row29 + (153)*row31 + (-1294)*row32 + (20)*row36 + (1800)*row37 + (-2012)*row38 + (-180)*row40 = 216*X 9 := by decide +kernel
#print axioms inverse9
theorem inverse10 : (-6)*row2 + (-40)*row3 + (24)*row9 + (18)*row11 + (-30)*row12 + (-24)*row25 + (7)*row27 + (16)*row29 + (-9)*row31 + (8)*row32 + (-4)*row36 + (16)*row38 = 216*X 10 := by decide +kernel
#print axioms inverse10
theorem inverse11 : (324)*row0 + (-1404)*row1 + (3930)*row2 + (-6674)*row3 + (-864)*row7 + (2916)*row8 + (7185)*row9 + (-3654)*row11 + (-6306)*row12 + (-351)*row14 + (-108)*row19 + (1512)*row22 + (5820)*row25 + (566)*row27 + (-2440)*row29 + (-297)*row31 + (2917)*row32 + (-92)*row36 + (-4104)*row37 + (4556)*row38 + (360)*row40 + (144)*row43 = 864*X 11 := by decide +kernel
#print axioms inverse11
theorem inverse12 : (-540)*row0 + (1620)*row1 + (-5142)*row2 + (8326)*row3 + (1080)*row7 + (-3780)*row8 + (-8835)*row9 + (4626)*row11 + (7518)*row12 + (405)*row14 + (108)*row19 + (-1944)*row22 + (-7428)*row25 + (-634)*row27 + (3104)*row29 + (351)*row31 + (-3575)*row32 + (172)*row36 + (5112)*row37 + (-5620)*row38 + (-360)*row40 + (-288)*row43 = 864*X 12 := by decide +kernel
#print axioms inverse12
theorem inverse13 : (108)*row0 + (-468)*row1 + (1398)*row2 + (-2278)*row3 + (-288)*row7 + (972)*row8 + (2427)*row9 + (-1266)*row11 + (-1902)*row12 + (-117)*row14 + (-36)*row19 + (504)*row22 + (2052)*row25 + (146)*row27 + (-864)*row29 + (-87)*row31 + (983)*row32 + (-44)*row36 + (-1368)*row37 + (1540)*row38 + (120)*row40 + (96)*row43 = 288*X 13 := by decide +kernel
#print axioms inverse13
theorem inverse14 : (540)*row0 + (-1332)*row1 + (3390)*row2 + (-6062)*row3 + (-756)*row7 + (2592)*row8 + (6555)*row9 + (-3222)*row11 + (-5838)*row12 + (-333)*row14 + (-108)*row19 + (1296)*row22 + (5100)*row25 + (548)*row27 + (-2140)*row29 + (-291)*row31 + (2671)*row32 + (-56)*row36 + (-3672)*row37 + (4148)*row38 + (360)*row40 + (72)*row43 = 864*X 14 := by decide +kernel
#print axioms inverse14
theorem inverse15 : (18)*row1 + (6)*row2 + (16)*row3 + (3)*row9 + (-18)*row11 + (30)*row12 + (-9)*row14 + (24)*row25 + (-7)*row27 + (-16)*row29 + (6)*row31 + (1)*row32 + (4)*row36 + (-4)*row38 = 432*X 15 := by decide +kernel
#print axioms inverse15
theorem inverse16 : (12)*row1 + (-90)*row2 + (102)*row3 + (18)*row7 + (-54)*row8 + (-105)*row9 + (72)*row11 + (78)*row12 + (3)*row14 + (-36)*row22 + (-120)*row25 + (-3)*row27 + (50)*row29 + (1)*row31 + (-41)*row32 + (6)*row36 + (72)*row37 + (-68)*row38 + (-12)*row43 = 144*X 16 := by decide +kernel
#print axioms inverse16
theorem inverse17 : (-108)*row0 + (252)*row1 + (-570)*row2 + (1090)*row3 + (108)*row7 + (-432)*row8 + (-1185)*row9 + (558)*row11 + (1074)*row12 + (63)*row14 + (-216)*row22 + (-876)*row25 + (-106)*row27 + (368)*row29 + (57)*row31 + (-485)*row32 + (4)*row36 + (648)*row37 + (-748)*row38 + (-72)*row40 = 864*X 17 := by decide +kernel
#print axioms inverse17
theorem inverse18 : (-324)*row0 + (630)*row1 + (-1608)*row2 + (2972)*row3 + (324)*row7 + (-1296)*row8 + (-3297)*row9 + (1584)*row11 + (2940)*row12 + (171)*row14 + (54)*row19 + (-648)*row22 + (-2472)*row25 + (-284)*row27 + (1048)*row29 + (147)*row31 + (-1333)*row32 + (8)*row36 + (1800)*row37 + (-2048)*row38 + (-180)*row40 = 432*X 18 := by decide +kernel
#print axioms inverse18
theorem inverse19 : (36)*row1 + (-12)*row2 + (88)*row3 + (-87)*row9 + (36)*row11 + (-60)*row12 + (9)*row14 + (-48)*row25 + (14)*row27 + (32)*row29 + (3)*row31 + (-47)*row32 + (-8)*row36 + (-52)*row38 = 432*X 19 := by decide +kernel
#print axioms inverse19
theorem inverse20 : (-36)*row1 + (78)*row2 + (-134)*row3 + (147)*row9 + (-90)*row11 + (-78)*row12 + (-9)*row14 + (132)*row25 + (2)*row27 + (-64)*row29 + (-3)*row31 + (67)*row32 + (4)*row36 + (-72)*row37 + (92)*row38 = 432*X 20 := by decide +kernel
#print axioms inverse20
theorem inverse21 : (-12)*row1 + (-8)*row3 + (9)*row9 + (-3)*row14 + (-1)*row31 + (3)*row32 + (4)*row38 = 144*X 21 := by decide +kernel
#print axioms inverse21
theorem inverse22 : (-36)*row4 + (222)*row5 + (-282)*row16 + (216)*row21 + (-276)*row24 + (127)*row28 + (112)*row30 + (14)*row34 + (28)*row35 + (160)*row39 = 1248*X 22 := by decide +kernel
#print axioms inverse22
theorem inverse23 : (72)*row4 + (-54)*row5 + (18)*row16 + (-81)*row21 + (162)*row24 + (-7)*row28 + (36)*row30 + (-2)*row34 + (-4)*row35 + (-60)*row39 = 624*X 23 := by decide +kernel
#print axioms inverse23
theorem inverse24 : (-24)*row4 + (18)*row5 + (-6)*row16 + (27)*row21 + (-54)*row24 + (11)*row28 + (-12)*row30 + (5)*row34 + (10)*row35 + (20)*row39 = 624*X 24 := by decide +kernel
#print axioms inverse24
theorem inverse25 : (-75)*row4 + (66)*row5 + (-48)*row16 + (60)*row21 + (-120)*row24 + (23)*row28 + (8)*row30 + (1)*row34 + (2)*row35 + (56)*row39 = 1248*X 25 := by decide +kernel
#print axioms inverse25
theorem inverse26 : (45)*row4 + (-102)*row5 + (138)*row16 + (-114)*row21 + (228)*row24 + (-58)*row28 + (-36)*row30 + (-11)*row34 + (-22)*row35 + (-96)*row39 = 1248*X 26 := by decide +kernel
#print axioms inverse26
theorem inverse27 : (-60)*row4 + (84)*row5 + (-54)*row16 + (87)*row21 + (-174)*row24 + (21)*row28 + (-4)*row30 + (6)*row34 + (12)*row35 + (76)*row39 = 624*X 27 := by decide +kernel
#print axioms inverse27
theorem inverse28 : (24)*row4 + (-18)*row5 + (6)*row16 + (-27)*row21 + (54)*row24 + (2)*row28 + (12)*row30 + (-5)*row34 + (-10)*row35 + (-20)*row39 = 624*X 28 := by decide +kernel
#print axioms inverse28
theorem inverse29 : (30)*row4 + (36)*row5 + (-90)*row16 + (54)*row21 + (-108)*row24 + (35)*row28 + (80)*row30 + (10)*row34 + (20)*row35 + (40)*row39 = 1248*X 29 := by decide +kernel
#print axioms inverse29
theorem inverse30 : (-27)*row4 + (30)*row5 + (-36)*row16 + (45)*row21 + (-90)*row24 + (14)*row28 + (6)*row30 + (4)*row34 + (8)*row35 + (42)*row39 = 624*X 30 := by decide +kernel
#print axioms inverse30
theorem inverse31 : (2205)*row4 + (540)*row5 + (390)*row6 + (-585)*row10 + (-234)*row13 + (-156)*row15 + (-1428)*row16 + (117)*row17 + (39)*row18 + (117)*row20 + (-1452)*row21 + (-78)*row23 + (4932)*row24 + (-234)*row26 + (759)*row28 + (1616)*row30 + (-39)*row33 + (20)*row34 + (118)*row35 + (-1064)*row39 + (-468)*row41 + (-624)*row42 = 3744*X 31 := by decide +kernel
#print axioms inverse31
theorem inverse32 : (-63)*row4 + (96)*row5 + (-84)*row16 + (66)*row21 + (-132)*row24 + (50)*row28 + (40)*row30 + (-34)*row34 + (10)*row35 + (72)*row39 = 936*X 32 := by decide +kernel
#print axioms inverse32
theorem inverse33 : (5502)*row4 + (12390)*row5 + (3042)*row6 + (-7605)*row10 + (-2340)*row13 + (-1404)*row15 + (-17052)*row16 + (2457)*row17 + (-117)*row18 + (-351)*row20 + (3102)*row21 + (-702)*row23 + (11736)*row24 + (-3042)*row26 + (8694)*row28 + (8224)*row30 + (1209)*row33 + (131)*row34 + (1276)*row35 + (2552)*row39 + (-780)*row41 + (-4680)*row42 = 3744*X 33 := by decide +kernel
#print axioms inverse33
theorem inverse34 : (-8337)*row4 + (-28662)*row5 + (-5772)*row6 + (17550)*row10 + (4914)*row13 + (2496)*row15 + (37296)*row16 + (-4914)*row17 + (78)*row18 + (1170)*row20 + (-10350)*row21 + (1716)*row23 + (-16740)*row24 + (7020)*row26 + (-18807)*row28 + (-16304)*row30 + (-3354)*row33 + (-153)*row34 + (-2646)*row35 + (-8464)*row39 + (1248)*row41 + (9672)*row42 = 3744*X 34 := by decide +kernel
#print axioms inverse34
theorem inverse35 : (3801)*row4 + (17790)*row5 + (3042)*row6 + (-11700)*row10 + (-2574)*row13 + (-1404)*row15 + (-21504)*row16 + (2574)*row17 + (-468)*row18 + (-936)*row20 + (6834)*row21 + (-468)*row23 + (6300)*row24 + (-4680)*row26 + (10551)*row28 + (9408)*row30 + (2808)*row33 + (-137)*row34 + (1286)*row35 + (5952)*row39 + (-1248)*row41 + (-5304)*row42 = 3744*X 35 := by decide +kernel
#print axioms inverse35
theorem inverse36 : (-28)*row4 + (3882)*row5 + (494)*row6 + (-2535)*row10 + (-468)*row13 + (-260)*row15 + (-4284)*row16 + (507)*row17 + (-247)*row18 + (-273)*row20 + (2118)*row21 + (-130)*row23 + (-648)*row24 + (-1014)*row26 + (2056)*row28 + (1520)*row30 + (715)*row33 + (-57)*row34 + (224)*row35 + (1800)*row39 + (-156)*row41 + (-936)*row42 = 3744*X 36 := by decide +kernel
#print axioms inverse36
theorem inverse37 : (-3427)*row4 + (-13176)*row5 + (-2548)*row6 + (7995)*row10 + (2106)*row13 + (1144)*row15 + (17028)*row16 + (-2301)*row17 + (-13)*row18 + (429)*row20 + (-5100)*row21 + (806)*row23 + (-6804)*row24 + (3198)*row26 + (-8585)*row28 + (-7232)*row30 + (-1547)*row33 + (-72)*row34 + (-1210)*row35 + (-4136)*row39 + (468)*row41 + (4368)*row42 = 7488*X 37 := by decide +kernel
#print axioms inverse37
theorem inverse38 : (4351)*row4 + (11976)*row5 + (2548)*row6 + (-7059)*row10 + (-2106)*row13 + (-1144)*row15 + (-16212)*row16 + (2301)*row17 + (13)*row18 + (-429)*row20 + (3924)*row21 + (-806)*row23 + (9156)*row24 + (-3198)*row26 + (8233)*row28 + (7200)*row30 + (1235)*row33 + (224)*row34 + (1202)*row35 + (3080)*row39 + (-468)*row41 + (-4368)*row42 = 7488*X 38 := by decide +kernel
#print axioms inverse38
theorem inverse39 : (-98)*row4 + (-174)*row5 + (-56)*row6 + (105)*row10 + (36)*row13 + (20)*row15 + (252)*row16 + (-39)*row17 + (1)*row18 + (3)*row20 + (-30)*row21 + (10)*row23 + (-216)*row24 + (42)*row26 + (-130)*row28 + (-128)*row30 + (-13)*row33 + (-3)*row34 + (-20)*row35 + (-24)*row39 + (12)*row41 + (72)*row42 = 288*X 39 := by decide +kernel
#print axioms inverse39
theorem inverse40 : (1463)*row4 + (5874)*row5 + (1079)*row6 + (-3705)*row10 + (-936)*row13 + (-494)*row15 + (-7392)*row16 + (1092)*row17 + (-13)*row18 + (-273)*row20 + (2220)*row21 + (-364)*row23 + (2736)*row24 + (-1482)*row26 + (3685)*row28 + (3208)*row30 + (793)*row33 + (-2)*row34 + (490)*row35 + (1864)*row39 + (-312)*row41 + (-1872)*row42 = 3744*X 40 := by decide +kernel
#print axioms inverse40
theorem inverse41 : (-859)*row4 + (-3948)*row5 + (-637)*row6 + (2145)*row10 + (468)*row13 + (286)*row15 + (4956)*row16 + (-546)*row17 + (-91)*row18 + (195)*row20 + (-1632)*row21 + (260)*row23 + (-1572)*row24 + (858)*row26 + (-2469)*row28 + (-2048)*row30 + (-533)*row33 + (-22)*row34 + (-330)*row35 + (-1336)*row39 + (156)*row41 + (1248)*row42 = 3744*X 41 := by decide +kernel
#print axioms inverse41
theorem inverse42 : (-1057)*row4 + (-2532)*row5 + (-442)*row6 + (1560)*row10 + (468)*row13 + (208)*row15 + (3444)*row16 + (-546)*row17 + (104)*row18 + (78)*row20 + (-678)*row21 + (104)*row23 + (-2232)*row24 + (624)*row26 + (-1751)*row28 + (-1640)*row30 + (-260)*row33 + (-23)*row34 + (-254)*row35 + (-560)*row39 + (156)*row41 + (936)*row42 = 1872*X 42 := by decide +kernel
#print axioms inverse42
theorem inverse43 : (1195)*row4 + (3540)*row5 + (637)*row6 + (-2145)*row10 + (-468)*row13 + (-286)*row15 + (-4716)*row16 + (546)*row17 + (91)*row18 + (-195)*row20 + (1176)*row21 + (-260)*row23 + (2484)*row24 + (-858)*row26 + (2393)*row28 + (2112)*row30 + (377)*row33 + (30)*row34 + (346)*row35 + (952)*row39 + (-156)*row41 + (-1248)*row42 = 3744*X 43 := by decide +kernel
#print axioms inverse43

end R2456.WardRank42x3
