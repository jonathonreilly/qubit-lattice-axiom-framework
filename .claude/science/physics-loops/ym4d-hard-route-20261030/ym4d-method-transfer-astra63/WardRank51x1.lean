namespace R2456.WardRank51x1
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
def fEAA (_ : C) (_ : C) (_ : Tr) : Int := 0
def fEAL (u : C) (v : C) (z : Tr) : Int :=
   X 0*d u.1 u.2*ha z v.1 v.2 0 +
   X 1*d u.1 v.1*ha z u.2 v.2 0 +
   X 2*d u.1 v.2*ha z u.2 v.1 0 +
   X 3*d v.1 v.2*ha z u.1 u.2 0 +
   X 4*(s3 fun a => eps u.1 v.1 a*hb z a u.2 v.2) +
   X 5*(s3 fun a => eps u.1 v.2 a*hb z a u.2 v.1)
def fEAB (_ : C) (_ : C) (_ : Tr) : Int := 0
def fEBB (_ : C) (_ : C) (_ : Tr) : Int := 0
def fEBL (_ : C) (_ : C) (_ : Tr) : Int := 0
def fELL (_ : C) (_ : C) (_ : Tr) : Int := 0
def fJUA (u : C) (v : C) (z : Tr) : Int :=
   X 6*d u.1 u.2*ha z v.1 v.2 0 +
   X 7*d u.1 v.1*ha z u.2 v.2 0 +
   X 8*d v.1 v.2*ha z u.1 u.2 0 +
   X 9*(s3 fun a => eps u.1 v.1 a*hb z a u.2 v.2)
def fJVA (u : Triple) (v : C) (z : Tr) : Int :=
   X 10*d u.2.1 u.2.2*(s3 fun a => eps u.1 v.1 a*ha z a v.2 0) +
   X 11*d u.2.1 v.2*(s3 fun a => eps u.1 v.1 a*ha z a u.2.2 0) +
   X 12*d u.1 u.2.1*hb z u.2.2 v.1 v.2 +
   X 13*d u.1 v.1*hb z u.2.1 u.2.2 v.2 +
   X 14*d v.1 v.2*hb z u.1 u.2.1 u.2.2
def fJUB (_ : C) (_ : C) (_ : Tr) : Int := 0
def fJVB (_ : Triple) (_ : C) (_ : Tr) : Int := 0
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
def q0z3 : Terms := [(8,1,1,6),(8,1,3,4),(4,2,2,6),(4,2,3,5),(-10,3,1,4),(-2,3,2,5),(6,3,3,6),(-6,4,1,2)]
def q0z4 : Terms := [(6,0,3,6),(-4,1,2,6),(8,1,3,5),(8,2,1,6),(-4,2,3,4),(-10,3,1,5),(2,3,2,4),(3,4,1,1),(-3,4,2,2)]
def q0z6 : Terms := [(12,0,1,2),(12,1,1,3),(12,2,2,3),(-6,3,1,1),(-6,3,2,2),(6,3,3,3)]
def q0z14 : Terms := []
def q3z0 : Terms := [(6,0,1,1),(6,0,2,2),(-6,0,3,3),(12,1,2,3),(-12,2,1,3),(-12,3,1,2)]
def q3z1 : Terms := [(6,3,1,1),(-6,3,2,2)]
def q3z3 : Terms := [(-8,0,2,5),(-4,0,3,6),(6,1,2,6),(-6,1,3,5),(-2,2,1,6),(2,2,3,4),(10,3,1,5),(-10,3,2,4),(-6,5,2,3)]
def q3z4 : Terms := [(8,0,2,4),(2,1,1,6),(6,1,3,4),(6,2,2,6),(2,2,3,5),(-10,3,1,4),(-10,3,2,5),(4,3,3,6),(3,5,1,3),(-3,6,2,3)]
def q3z5 : Terms := [(2,0,3,4),(-2,1,1,5),(-4,1,2,4),(2,2,1,4),(-4,2,2,5),(-8,3,2,6),(-2,3,3,5),(3,4,1,3),(-3,6,3,3)]
def q3z7 : Terms := [(6,0,2,3),(3,1,1,1),(-3,1,2,2),(3,1,3,3),(6,2,1,2),(6,3,1,3)]
def row0 : Int := (-36)*X 3 + (60)*X 4 + (-156)*X 5
theorem component0 : tv 1 (1, 1) (1, 1, 1) = row0 := by decide +kernel
#print axioms component0
def row1 : Int := (27)*X 7 + (18)*X 10 + (-18)*X 11 + (-12)*X 12 + (-48)*X 13
theorem component1 : zv 1 2 (1, 2) (1, 1, 0) = row1 := by decide +kernel
#print axioms component1
def row2 : Int := (54)*X 9 + (36)*X 10 + (18)*X 11 + (-24)*X 12 + (12)*X 13
theorem component2 : zv 1 1 (1, 2) (1, 1, 3) = row2 := by decide +kernel
#print axioms component2
def row3 : Int := (-72)*X 1 + (36)*X 2 + (-12)*X 3 + (56)*X 4 + (56)*X 5
theorem component3 : tv 1 (1, 2) (1, 3, 0) = row3 := by decide +kernel
#print axioms component3
def row4 : Int := (108)*X 6 + (-84)*X 10 + (12)*X 11 + (-124)*X 12 + (8)*X 13
theorem component4 : zv 1 1 (2, 2) (2, 2, 0) = row4 := by decide +kernel
#print axioms component4
def row5 : Int := (12)*X 6 + (-3)*X 7 + (-28)*X 9 + (-270)*X 10 + (-54)*X 11
theorem component5 : zv 0 1 (1, 2) (1, 3, 0) = row5 := by decide +kernel
#print axioms component5
def row6 : Int := (144)*X 1 + (72)*X 2 + (324)*X 3 + (-84)*X 4 + (84)*X 5
theorem component6 : tv 0 (1, 1) (1, 1, 0) = row6 := by decide +kernel
#print axioms component6
def row7 : Int := (-108)*X 3
theorem component7 : clean (3, 6) (1, 2) = true ∧ ward (3, 6) (1, 2) (1, 1, 0) q0z14 q0z1 = row7 := by decide +kernel
#print axioms component7
def row8 : Int := (108)*X 8 + (-24)*X 10 + (24)*X 11 + (16)*X 12 + (-20)*X 13 + (-252)*X 14
theorem component8 : zv 1 1 (2, 2) (1, 1, 0) = row8 := by decide +kernel
#print axioms component8
def row9 : Int := (36)*X 6 + (18)*X 7 + (24)*X 9 + (-540)*X 12 + (-216)*X 13
theorem component9 : zv 0 1 (1, 1) (1, 1, 1) = row9 := by decide +kernel
#print axioms component9
def row10 : Int := (-108)*X 3 + (72)*X 4 + (72)*X 5
theorem component10 : clean (1, 4) (2, 3) = true ∧ ward (1, 4) (2, 3) (1, 2, 2) q3z3 q3z7 = row10 := by decide +kernel
#print axioms component10
def row11 : Int := (-108)*X 0 + (36)*X 4 + (-396)*X 5
theorem component11 : clean (1, 4) (2, 2) = true ∧ ward (1, 4) (2, 2) (1, 1, 3) q0z3 q0z6 = row11 := by decide +kernel
#print axioms component11
def row12 : Int := (-18)*X 1 + (-18)*X 2 + (90)*X 4 + (-18)*X 5 + (-54)*X 9
theorem component12 : clean (1, 5) (1, 3) = true ∧ ward (1, 5) (1, 3) (2, 2, 2) q0z4 q0z2 = row12 := by decide +kernel
#print axioms component12
def row13 : Int := (-144)*X 1 + (-12)*X 4 + (-24)*X 5 + (-54)*X 9 + (54)*X 13
theorem component13 : clean (1, 6) (1, 2) = true ∧ ward (1, 6) (1, 2) (1, 1, 1) q3z5 q3z1 = row13 := by decide +kernel
#print axioms component13
def row14 : Int := (108)*X 0 + (-216)*X 1 + (324)*X 4 + (36)*X 5 + (-324)*X 14
theorem component14 : clean (1, 5) (1, 1) = true ∧ ward (1, 5) (1, 1) (2, 2, 3) q3z4 q3z0 = row14 := by decide +kernel
#print axioms component14
theorem inverse0 : (12)*row0 + (3)*row7 + (-7)*row10 + (-6)*row11 = 648*X 0 := by decide +kernel
#print axioms inverse0
theorem inverse1 : (21)*row0 + (-54)*row3 + (27)*row6 + (24)*row7 + (56)*row10 = 7776*X 1 := by decide +kernel
#print axioms inverse1
theorem inverse2 : (21)*row0 + (54)*row3 + (27)*row6 + (96)*row7 + (-28)*row10 = 3888*X 2 := by decide +kernel
#print axioms inverse2
theorem inverse3 : (-1)*row7 = 108*X 3 := by decide +kernel
#print axioms inverse3
theorem inverse4 : (6)*row0 + (-15)*row7 + (13)*row10 = 1296*X 4 := by decide +kernel
#print axioms inverse4
theorem inverse5 : (-6)*row0 + (-3)*row7 + (5)*row10 = 1296*X 5 := by decide +kernel
#print axioms inverse5
theorem inverse6 : (68)*row0 + (-216)*row2 + (-24)*row3 + (81)*row4 + (-54)*row5 + (-36)*row6 + (-288)*row7 + (-9)*row9 + (160)*row10 + (-192)*row12 = 7776*X 6 := by decide +kernel
#print axioms inverse6
theorem inverse7 : (-17)*row0 + (27)*row1 + (54)*row2 + (6)*row3 + (9)*row5 + (9)*row6 + (72)*row7 + (-3)*row9 + (-40)*row10 + (48)*row12 = 648*X 7 := by decide +kernel
#print axioms inverse7
theorem inverse8 : (897)*row0 + (-36)*row1 + (-648)*row2 + (-198)*row3 + (-108)*row5 + (-129)*row6 + (-1956)*row7 + (216)*row8 + (36)*row9 + (1292)*row10 + (-168)*row11 + (-912)*row12 + (336)*row13 + (-168)*row14 = 23328*X 8 := by decide +kernel
#print axioms inverse8
theorem inverse9 : (17)*row0 + (-6)*row3 + (-9)*row6 + (-72)*row7 + (40)*row10 + (-48)*row12 = 2592*X 9 := by decide +kernel
#print axioms inverse9
theorem inverse10 : (151)*row0 + (-18)*row1 + (-292)*row2 + (-138)*row3 + (6)*row4 + (-90)*row5 + (-15)*row6 + (-480)*row7 + (12)*row9 + (400)*row10 + (-336)*row12 + (96)*row13 = 12960*X 10 := by decide +kernel
#print axioms inverse10
theorem inverse11 : (-151)*row0 + (12)*row1 + (264)*row2 + (138)*row3 + (36)*row5 + (15)*row6 + (480)*row7 + (-12)*row9 + (-400)*row10 + (336)*row12 + (-96)*row13 = 2592*X 11 := by decide +kernel
#print axioms inverse11
theorem inverse12 : (-66)*row0 + (18)*row1 + (12)*row2 + (108)*row3 + (9)*row4 + (-30)*row6 + (120)*row7 + (-27)*row9 + (-200)*row10 + (96)*row12 + (-96)*row13 = 12960*X 12 := by decide +kernel
#print axioms inverse12
theorem inverse13 : (33)*row0 + (-54)*row3 + (15)*row6 + (-60)*row7 + (100)*row10 + (-48)*row12 + (48)*row13 = 2592*X 13 := by decide +kernel
#print axioms inverse13
theorem inverse14 : (33)*row0 + (18)*row3 + (-9)*row6 + (-48)*row7 + (8)*row10 + (-12)*row11 + (-12)*row14 = 3888*X 14 := by decide +kernel
#print axioms inverse14

end R2456.WardRank51x1
