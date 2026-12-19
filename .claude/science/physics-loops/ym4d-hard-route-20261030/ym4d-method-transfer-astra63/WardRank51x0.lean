namespace R2456.WardRank51x0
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
def targ : Nat := 51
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
   X 0*d u.1 u.2*ha z v.1 v.2 0 +
   X 1*(s3 fun a => eps u.1 v.1 a*hb z a u.2 v.2)
def fEAL (_ : C) (_ : C) (_ : Tr) : Int := 0
def fEAB (u : C) (v : C) (z : Tr) : Int :=
   X 2*d u.1 u.2*ha z v.1 v.2 0 +
   X 3*d u.1 v.1*ha z u.2 v.2 0 +
   X 4*d v.1 v.2*ha z u.1 u.2 0 +
   X 5*(s3 fun a => eps u.1 v.1 a*hb z a u.2 v.2)
def fEBB (u : C) (v : C) (z : Tr) : Int :=
   X 6*d u.1 u.2*ha z v.1 v.2 0 +
   X 7*(s3 fun a => eps u.1 v.1 a*hb z a u.2 v.2)
def fEBL (_ : C) (_ : C) (_ : Tr) : Int := 0
def fELL (u : C) (v : C) (z : Tr) : Int :=
   X 8*d u.1 u.2*ha z v.1 v.2 0 +
   X 9*d u.1 v.2*ha z u.2 v.1 0 +
   X 10*(s3 fun a => eps u.1 u.2 a*hb z a v.1 v.2) +
   X 11*(s3 fun a => eps u.1 v.1 a*hb z a u.2 v.2)
def fJUA (_ : C) (_ : C) (_ : Tr) : Int := 0
def fJVA (_ : Triple) (_ : C) (_ : Tr) : Int := 0
def fJUB (_ : C) (_ : C) (_ : Tr) : Int := 0
def fJVB (_ : Triple) (_ : C) (_ : Tr) : Int := 0
def fJUL (u : C) (v : C) (z : Tr) : Int :=
   X 12*d u.1 u.2*ha z v.1 v.2 0 +
   X 13*d u.1 v.1*ha z u.2 v.2 0 +
   X 14*d u.1 v.2*ha z u.2 v.1 0 +
   X 15*d v.1 v.2*ha z u.1 u.2 0 +
   X 16*(s3 fun a => eps u.1 v.1 a*hb z a u.2 v.2) +
   X 17*(s3 fun a => eps u.1 v.2 a*hb z a u.2 v.1)
def fJVL (u : Triple) (v : C) (z : Tr) : Int :=
   X 18*eps u.1 v.1 v.2*ha z u.2.1 u.2.2 0 +
   X 19*d u.2.1 u.2.2*(s3 fun a => eps u.1 v.1 a*ha z a v.2 0) +
   X 20*d u.2.1 v.2*(s3 fun a => eps u.1 v.1 a*ha z a u.2.2 0) +
   X 21*d u.2.1 u.2.2*(s3 fun a => eps u.1 v.2 a*ha z a v.1 0) +
   X 22*d u.1 u.2.1*hb z u.2.2 v.1 v.2 +
   X 23*d u.1 v.1*hb z u.2.1 u.2.2 v.2 +
   X 24*d u.1 v.2*hb z u.2.1 u.2.2 v.1 +
   X 25*d v.1 v.2*hb z u.1 u.2.1 u.2.2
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
def q0z4 : Terms := [(6,0,3,6),(-4,1,2,6),(8,1,3,5),(8,2,1,6),(-4,2,3,4),(-10,3,1,5),(2,3,2,4),(3,4,1,1),(-3,4,2,2)]
def q0z7 : Terms := [(6,0,1,3),(-6,1,1,2),(3,2,1,1),(-3,2,2,2),(3,2,3,3),(-6,3,2,3)]
def q0z11 : Terms := []
def q0z15 : Terms := [(12,0,4,5),(12,1,4,6),(12,2,5,6),(-6,3,4,4),(-6,3,5,5),(6,3,6,6)]
def q0z16 : Terms := [(-6,0,4,4),(6,0,5,5)]
def q0z19 : Terms := [(-6,0,4,6),(-6,1,4,5),(3,2,4,4),(-3,2,5,5),(3,2,6,6),(-6,3,5,6)]
def q0z20 : Terms := []
def q3z1 : Terms := [(6,3,1,1),(-6,3,2,2)]
def q3z2 : Terms := [(6,0,1,3),(-6,1,1,2),(3,2,1,1),(-3,2,2,2),(-3,2,3,3),(-6,3,2,3)]
def q3z4 : Terms := [(8,0,2,4),(2,1,1,6),(6,1,3,4),(6,2,2,6),(2,2,3,5),(-10,3,1,4),(-10,3,2,5),(4,3,3,6),(3,5,1,3),(-3,6,2,3)]
def q3z9 : Terms := [(8,0,2,5),(4,0,3,6),(-6,1,2,6),(6,1,3,5),(2,2,1,6),(-2,2,3,4),(2,3,1,5),(-2,3,2,4),(6,5,2,3)]
def q3z14 : Terms := []
def q3z18 : Terms := [(6,0,4,4),(6,0,5,5),(-6,0,6,6),(-12,1,5,6),(12,2,4,6),(-12,3,4,5)]
def row0 : Int := (18)*X 8 + (36)*X 10 + (132)*X 11
theorem component0 : tv 1 (1, 4) (1, 1, 1) = row0 := by decide +kernel
#print axioms component0
def row1 : Int := (78)*X 8 + (84)*X 10 + (140)*X 11
theorem component1 : tv 1 (2, 4) (1, 3, 0) = row1 := by decide +kernel
#print axioms component1
def row2 : Int := (48)*X 8 + (144)*X 9 + (112)*X 11
theorem component2 : tv 1 (2, 5) (2, 3, 0) = row2 := by decide +kernel
#print axioms component2
def row3 : Int := (36)*X 16 + (36)*X 17 + (36)*X 20 + (168)*X 23 + (24)*X 24 + (72)*X 25
theorem component3 : jv 1 (1, 1, 2) (1, 1, 3) = row3 := by decide +kernel
#print axioms component3
def row4 : Int := (36)*X 15 + (144)*X 18 + (-120)*X 20 + (28)*X 23 + (28)*X 24 + (-60)*X 25
theorem component4 : jv 1 (1, 2, 2) (2, 2, 0) = row4 := by decide +kernel
#print axioms component4
def row5 : Int := (54)*X 17 + (18)*X 18 + (36)*X 21 + (60)*X 22 + (30)*X 23 + (-54)*X 24 + (-108)*X 25
theorem component5 : zv 1 1 (1, 5) (1, 1, 3) = row5 := by decide +kernel
#print axioms component5
def row6 : Int := (-27)*X 16 + (-27)*X 17 + (-18)*X 19 + (-9)*X 20 + (-18)*X 21 + (-24)*X 22 + (-6)*X 23 + (30)*X 24
theorem component6 : zv 1 2 (1, 4) (1, 1, 3) = row6 := by decide +kernel
#print axioms component6
def row7 : Int := (27)*X 13 + (6)*X 18 + (48)*X 19 + (-39)*X 20 + (6)*X 21 + (-6)*X 22 + (-52)*X 23 + (4)*X 24
theorem component7 : zv 1 2 (1, 5) (2, 2, 0) = row7 := by decide +kernel
#print axioms component7
def row8 : Int := (27)*X 14 + (-42)*X 18 + (42)*X 19 + (-33)*X 20 + (48)*X 21 + (-6)*X 22 + (4)*X 23 + (-52)*X 24
theorem component8 : zv 1 2 (1, 5) (1, 1, 0) = row8 := by decide +kernel
#print axioms component8
def row9 : Int := (216)*X 0
theorem component9 : clean (1, 1) (2, 3) = true ∧ ward (1, 1) (2, 3) (1, 3, 0) q0z0 q0z7 = row9 := by decide +kernel
#print axioms component9
def row10 : Int := (-216)*X 4
theorem component10 : clean (1, 2) (6, 6) = true ∧ ward (1, 2) (6, 6) (1, 1, 0) q0z1 q0z20 = row10 := by decide +kernel
#print axioms component10
def row11 : Int := (-216)*X 2
theorem component11 : clean (3, 3) (4, 5) = true ∧ ward (3, 3) (4, 5) (1, 1, 0) q0z11 q0z16 = row11 := by decide +kernel
#print axioms component11
def row12 : Int := (-216)*X 6
theorem component12 : clean (4, 4) (5, 6) = true ∧ ward (4, 4) (5, 6) (1, 3, 0) q0z15 q0z19 = row12 := by decide +kernel
#print axioms component12
def row13 : Int := (-216)*X 1
theorem component13 : clean (1, 2) (1, 3) = true ∧ ward (1, 2) (1, 3) (1, 1, 1) q3z1 q3z2 = row13 := by decide +kernel
#print axioms component13
def row14 : Int := (54)*X 12 + (-150)*X 19 + (42)*X 20 + (-186)*X 21 + (-62)*X 22 + (4)*X 23 + (4)*X 24
theorem component14 : zv 1 1 (2, 5) (2, 2, 0) = row14 := by decide +kernel
#print axioms component14
def row15 : Int := (-144)*X 4 + (-120)*X 5
theorem component15 : clean (1, 3) (5, 5) = true ∧ ward (1, 3) (5, 5) (1, 3, 0) q3z2 q3z18 = row15 := by decide +kernel
#print axioms component15
def row16 : Int := (432)*X 7
theorem component16 : clean (4, 5) (4, 5) = true ∧ ward (4, 5) (4, 5) (1, 1, 3) q0z16 q0z16 = row16 := by decide +kernel
#print axioms component16
def row17 : Int := (18)*X 12 + (9)*X 13 + (9)*X 14 + (-6)*X 16 + (-42)*X 17 + (-270)*X 22 + (-108)*X 23 + (-108)*X 24
theorem component17 : zv 0 1 (1, 4) (1, 1, 1) = row17 := by decide +kernel
#print axioms component17
def row18 : Int := (108)*X 13 + (36)*X 14 + (48)*X 15 + (-56)*X 16 + (-56)*X 17 + (-216)*X 19 + (-144)*X 20 + (-216)*X 21
theorem component18 : jv 1 (0, 1, 2) (1, 3, 0) = row18 := by decide +kernel
#print axioms component18
def row19 : Int := (48)*X 12 + (-3)*X 13 + (-21)*X 14 + (-28)*X 16 + (-28)*X 17 + (-270)*X 19 + (-54)*X 20 + (-270)*X 21
theorem component19 : zv 0 1 (2, 5) (2, 3, 0) = row19 := by decide +kernel
#print axioms component19
def row20 : Int := (54)*X 15 + (144)*X 18 + (-84)*X 19 + (84)*X 20 + (-12)*X 21 + (8)*X 22 + (-10)*X 23 + (-10)*X 24 + (-126)*X 25
theorem component20 : zv 1 1 (2, 5) (1, 1, 0) = row20 := by decide +kernel
#print axioms component20
def row21 : Int := (42)*X 12 + (21)*X 13 + (-24)*X 14 + (-36)*X 15 + (7)*X 16 + (-35)*X 17 + (-108)*X 18 + (54)*X 20 + (-270)*X 21
theorem component21 : zv 0 1 (1, 5) (1, 3, 0) = row21 := by decide +kernel
#print axioms component21
def row22 : Int := (-96)*X 9 + (16)*X 10 + (16)*X 11 + (-108)*X 20
theorem component22 : clean (1, 5) (3, 6) = true ∧ ward (1, 5) (3, 6) (1, 2, 0) q3z4 q3z14 = row22 := by decide +kernel
#print axioms component22
def row23 : Int := (-240)*X 9 + (-68)*X 10 + (-68)*X 11 + (54)*X 20
theorem component23 : clean (2, 5) (3, 6) = true ∧ ward (2, 5) (3, 6) (1, 1, 0) q3z9 q3z14 = row23 := by decide +kernel
#print axioms component23
def row24 : Int := (-36)*X 9 + (-228)*X 10 + (-120)*X 11 + (108)*X 17
theorem component24 : clean (1, 5) (1, 5) = true ∧ ward (1, 5) (1, 5) (1, 1, 3) q0z4 q0z4 = row24 := by decide +kernel
#print axioms component24
def row25 : Int := (288)*X 2 + (864)*X 3 + (72)*X 4
theorem component25 : clean (1, 1) (5, 6) = true ∧ ward (1, 1) (5, 6) (1, 3, 0) q0z0 q0z19 = row25 := by decide +kernel
#print axioms component25
theorem inverse0 : (1)*row9 = 216*X 0 := by decide +kernel
#print axioms inverse0
theorem inverse1 : (-1)*row13 = 216*X 1 := by decide +kernel
#print axioms inverse1
theorem inverse2 : (-1)*row11 = 216*X 2 := by decide +kernel
#print axioms inverse2
theorem inverse3 : (1)*row10 + (4)*row11 + (3)*row25 = 2592*X 3 := by decide +kernel
#print axioms inverse3
theorem inverse4 : (-1)*row10 = 216*X 4 := by decide +kernel
#print axioms inverse4
theorem inverse5 : (2)*row10 + (-3)*row15 = 360*X 5 := by decide +kernel
#print axioms inverse5
theorem inverse6 : (-1)*row12 = 216*X 6 := by decide +kernel
#print axioms inverse6
theorem inverse7 : (1)*row16 = 432*X 7 := by decide +kernel
#print axioms inverse7
theorem inverse8 : (-154)*row0 + (96)*row1 + (84)*row2 + (21)*row22 + (42)*row23 = 8748*X 8 := by decide +kernel
#print axioms inverse8
theorem inverse9 : (-70)*row0 + (-30)*row1 + (75)*row2 + (-42)*row22 + (-84)*row23 = 34992*X 9 := by decide +kernel
#print axioms inverse9
theorem inverse10 : (-1)*row0 + (15)*row1 + (-24)*row2 + (-6)*row22 + (-12)*row23 = 1944*X 10 := by decide +kernel
#print axioms inverse10
theorem inverse11 : (59)*row0 + (-21)*row1 + (12)*row2 + (3)*row22 + (6)*row23 = 5832*X 11 := by decide +kernel
#print axioms inverse11
theorem inverse12 : (-7420)*row0 + (-5124)*row1 + (11109)*row2 + (26838)*row3 + (-20412)*row4 + (-2016)*row5 + (46116)*row6 + (78219)*row7 + (41877)*row8 + (-4374)*row14 + (-5418)*row17 + (-17658)*row18 + (25569)*row19 + (26784)*row20 + (-3780)*row21 + (15204)*row22 + (924)*row23 + (-2268)*row24 = 734832*X 12 := by decide +kernel
#print axioms inverse12
theorem inverse13 : (-5152)*row0 + (-7392)*row1 + (13944)*row2 + (8946)*row3 + (-6804)*row4 + (9912)*row5 + (4788)*row6 + (28341)*row7 + (-6453)*row8 + (1944)*row14 + (840)*row17 + (2619)*row18 + (585)*row19 + (-144)*row20 + (-3528)*row21 + (1344)*row22 + (8736)*row23 + (-6048)*row24 = 979776*X 13 := by decide +kernel
#print axioms inverse13
theorem inverse14 : (14224)*row0 + (-1680)*row1 + (-2604)*row2 + (-64638)*row3 + (61236)*row4 + (11340)*row5 + (-90720)*row6 + (-138267)*row7 + (-47385)*row8 + (64152)*row14 + (-2268)*row17 + (34263)*row18 + (-65367)*row19 + (-75816)*row20 + (-6804)*row21 + (-56784)*row22 + (22512)*row23 + (-9072)*row24 = 1469664*X 14 := by decide +kernel
#print axioms inverse14
theorem inverse15 : (-12992)*row0 + (25536)*row1 + (-36624)*row2 + (91854)*row3 + (-102060)*row4 + (-66528)*row5 + (145908)*row6 + (186219)*row7 + (143613)*row8 + (-79704)*row14 + (-12096)*row17 + (-46899)*row18 + (78327)*row19 + (158112)*row20 + (18144)*row21 + (109536)*row22 + (-71232)*row23 + (36288)*row24 = 1959552*X 15 := by decide +kernel
#print axioms inverse15
theorem inverse16 : (-4676)*row0 + (-3948)*row1 + (8169)*row2 + (-3402)*row3 + (-11340)*row6 + (-9477)*row7 + (-8019)*row8 + (5832)*row14 + (2187)*row18 + (-6561)*row19 + (-1944)*row20 + (7854)*row22 + (2100)*row23 + (-2268)*row24 = 244944*X 16 := by decide +kernel
#print axioms inverse16
theorem inverse17 : (332)*row0 + (420)*row1 + (-807)*row2 + (-222)*row22 + (-444)*row23 + (324)*row24 = 34992*X 17 := by decide +kernel
#print axioms inverse17
theorem inverse18 : (56672)*row0 + (8736)*row1 + (-35448)*row2 + (-60102)*row3 + (129276)*row4 + (30240)*row5 + (-124740)*row6 + (-97767)*row7 + (-68769)*row8 + (25272)*row14 + (12096)*row17 + (26487)*row18 + (-17091)*row19 + (-121824)*row20 + (-18144)*row21 + (-189168)*row22 + (57120)*row23 + (-18144)*row24 = 5878656*X 18 := by decide +kernel
#print axioms inverse18
theorem inverse19 : (14000)*row0 + (13776)*row1 + (-27636)*row2 + (10206)*row3 + (6804)*row4 + (-9828)*row5 + (22680)*row6 + (28755)*row7 + (31833)*row8 + (-19440)*row14 + (-756)*row17 + (-8991)*row18 + (12231)*row19 + (11016)*row20 + (11340)*row21 + (-18816)*row22 + (-10416)*row23 + (9072)*row24 = 2939328*X 19 := by decide +kernel
#print axioms inverse19
theorem inverse20 : (28)*row0 + (12)*row1 + (-30)*row2 + (-75)*row22 + (12)*row23 = 8748*X 20 := by decide +kernel
#print axioms inverse20
theorem inverse21 : (-40544)*row0 + (-32928)*row1 + (68712)*row2 + (45738)*row3 + (-61236)*row4 + (12600)*row5 + (76356)*row6 + (118449)*row7 + (31023)*row8 + (-1944)*row14 + (-5544)*row17 + (-23409)*row18 + (26757)*row19 + (44496)*row20 + (-25704)*row21 + (71232)*row22 + (15456)*row23 + (-18144)*row24 = 5878656*X 21 := by decide +kernel
#print axioms inverse21
theorem inverse22 : (34720)*row0 + (-672)*row1 + (-11928)*row2 + (4914)*row3 + (20412)*row4 + (-10080)*row5 + (-37044)*row6 + (144693)*row7 + (123363)*row8 + (-64152)*row14 + (-55440)*row17 + (-26325)*row18 + (103545)*row19 + (1728)*row20 + (-12096)*row21 + (-130368)*row22 + (47712)*row23 + (-18144)*row24 = 17635968*X 22 := by decide +kernel
#print axioms inverse22
theorem inverse23 : (-43456)*row0 + (-49728)*row1 + (97104)*row2 + (258174)*row3 + (-20412)*row4 + (106848)*row5 + (327348)*row6 + (124875)*row7 + (141021)*row8 + (-110808)*row14 + (16128)*row17 + (-35883)*row18 + (92151)*row19 + (65664)*row20 + (30240)*row21 + (41664)*row22 + (47040)*row23 + (-36288)*row24 = 35271936*X 23 := by decide +kernel
#print axioms inverse23
theorem inverse24 : (-269248)*row0 + (-146496)*row1 + (339024)*row2 + (-143262)*row3 + (-142884)*row4 + (-20160)*row5 + (150444)*row6 + (-338283)*row7 + (-472797)*row8 + (484056)*row14 + (-110880)*row17 + (85131)*row18 + (-481815)*row19 + (3456)*row20 + (-24192)*row21 + (646464)*row22 + (-49728)*row23 + (-36288)*row24 = 35271936*X 24 := by decide +kernel
#print axioms inverse24
theorem inverse25 : (456064)*row0 + (319872)*row1 + (-690816)*row2 + (270270)*row3 + (142884)*row4 + (-363888)*row5 + (3780)*row6 + (755595)*row7 + (608877)*row8 + (-484056)*row14 + (-1008)*row17 + (-153171)*row18 + (626967)*row19 + (-21600)*row20 + (-93744)*row21 + (-922656)*row22 + (-67200)*row23 + (145152)*row24 = 52907904*X 25 := by decide +kernel
#print axioms inverse25

end R2456.WardRank51x0
