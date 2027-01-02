namespace R2456.CubicScalar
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
def row3 : Int := (-72)*X 1 + (36)*X 2 + (-12)*X 3 + (56)*X 4 + (56)*X 5
def row6 : Int := (144)*X 1 + (72)*X 2 + (324)*X 3 + (-84)*X 4 + (84)*X 5
def row7 : Int := (-108)*X 3
def row10 : Int := (-108)*X 3 + (72)*X 4 + (72)*X 5
def row11 : Int := (-108)*X 0 + (36)*X 4 + (-396)*X 5
def cycleSum (f : Nat → Nat → Nat → Int) (i j k : Nat) : Int :=
  f i j k + f j k i + f k i j
-- Cubic (2275), both signs with the first two legs in cyclic order.
def field (a b : Nat) (f : Nat → Nat → Nat → Int) : Int :=
  s3 fun i => s3 fun j =>
    if tm a b i j == 0 then 0 else tm a b i j *
      (cycleSum f (nxt i) (prev i) (j+3) + cycleSum f (nxt j+3) (prev j+3) i)
def srow0 : Int := 72
def srow1 : Int := 96
def srow2 : Int := 0
def srow3 : Int := -96
def srow4 : Int := -48
def srow5 : Int := 0
def srow6 : Int := -48
def srow7 : Int := 96
def srow8 : Int := -144
def srow9 : Int := 48
def srow10 : Int := 0
def srow11 : Int := -288
def srow12 : Int := 0
def srow13 : Int := 0
def srow14 : Int := -72
def srow15 : Int := 0
def srow16 : Int := 0
def srow17 : Int := 0
def srow18 : Int := 0
def srow19 : Int := 144
def srow20 : Int := 0
def srow21 : Int := 0
theorem previous0 : 160*((62)*srow0 + (18)*srow8 + (31)*srow10 + (29)*srow11 + (22)*srow12 + (-49)*srow13 + (-40)*srow15 + (-36)*srow16 + (38)*srow17 + (-20)*srow19 + (11)*srow20) = (-5:Int)*96*3120 := by decide +kernel
#print axioms previous0
theorem previous1 : 160*((2146)*srow0 + (-6)*srow8 + (-1170)*srow9 + (488)*srow10 + (77)*srow11 + (231)*srow12 + (-677)*srow13 + (780)*srow14 + (-680)*srow15 + (792)*srow16 + (-446)*srow17 + (-390)*srow18 + (-340)*srow19 + (343)*srow20) = (-5:Int)*96*9360 := by decide +kernel
#print axioms previous1
theorem previous2 : 160*((-18)*srow0 + (-22)*srow8 + (-9)*srow10 + (-21)*srow11 + (2)*srow12 + (31)*srow13 + (20)*srow15 + (44)*srow16 + (-32)*srow17 + (10)*srow19 + (1)*srow20) = (5:Int)*96*3120 := by decide +kernel
#print axioms previous2
theorem previous3 : 160*((-274)*srow0 + (-306)*srow8 + (-7)*srow10 + (92)*srow11 + (81)*srow12 + (53)*srow13 + (160)*srow15 + (-168)*srow16 + (134)*srow17 + (80)*srow19 + (-57)*srow20) = (1:Int)*96*15600 := by decide +kernel
#print axioms previous3
theorem previous4 : 160*((-162)*srow0 + (-68)*srow8 + (-16)*srow10 + (6)*srow11 + (18)*srow12 + (19)*srow13 + (-80)*srow15 + (136)*srow16 + (-28)*srow17 + (90)*srow19 + (9)*srow20) = (5:Int)*96*3120 := by decide +kernel
#print axioms previous4
theorem previous5 : 160*((-114)*srow0 + (34)*srow8 + (8)*srow10 + (-3)*srow11 + (-9)*srow12 + (23)*srow13 + (40)*srow15 + (-68)*srow16 + (14)*srow17 + (20)*srow19 + (-37)*srow20) = (-5:Int)*96*3120 := by decide +kernel
#print axioms previous5
theorem previous6 : 160*((-664)*srow0 + (84)*srow8 + (-202)*srow10 + (-38)*srow11 + (16)*srow12 + (183)*srow13 + (160)*srow15 + (352)*srow16 + (-126)*srow17 + (80)*srow19 + (73)*srow20) = (-4:Int)*96*15600 := by decide +kernel
#print axioms previous6
theorem previous7 : 160*((346)*srow0 + (-126)*srow8 + (303)*srow10 + (57)*srow11 + (-24)*srow12 + (-437)*srow13 + (-240)*srow15 + (-528)*srow16 + (514)*srow17 + (-120)*srow19 + (53)*srow20) = (1:Int)*96*15600 := by decide +kernel
#print axioms previous7
theorem previous8 : 160*((1)*srow0) = (5:Int)*96*24 := by decide +kernel
#print axioms previous8
def oldpat (u : C) (v w : C) : Int :=
   (-5)*d u.1 u.2*d v.1 v.2*d w.1 w.2 +
   (-5)*d u.1 u.2*d v.1 w.1*d v.2 w.2 +
   (5)*d u.1 u.2*d v.1 w.2*d v.2 w.1 +
   (1)*d u.1 v.1*d u.2 v.2*d w.1 w.2 +
   (5)*d u.1 v.1*d u.2 w.1*d v.2 w.2 +
   (-5)*d u.1 v.1*d u.2 w.2*d v.2 w.1 +
   (-4)*d u.1 v.2*d u.2 w.1*d v.1 w.2 +
   (1)*d u.1 v.2*d u.2 w.2*d v.1 w.1 +
   (5)*d u.1 w.1*d u.2 w.2*d v.1 v.2

-- hp is 9 times the projected coefficient for a differentiated first leg.
def nr (k a b : Nat) : Int :=
 if a == 0 then d b k else if b == 0 then -d a k else -eps a b k
def hp (s : Nat) (z : Triple) (k i j m : Nat) : Int :=
 if i > 3 then 0 else
 if s == 1 then
    if j ≤ 3 && m ≤ 3 then 3 * s3 fun r => eps r j m * hd z k i r
    else 0
 else if j ≤ 3 && m > 3 then -(s4 fun l => nr (sp m) k l * hd z l i j)
 else if j > 3 && m ≤ 3 then s4 fun l => nr (sp j) k l * hd z l i m
 else 0
-- 160 times grade-six pseudo coefficient on U^a+U^b. 80 times U^a coefficient.
def ua (x y z : C) : Int := oldpat y (sC x) z + oldpat (revC y) (sC x) z
def ra (s : Nat) (z : Triple) (v i j k : Nat) : Int :=
  if i == 2 then hp s z v 1 j k else if i == 1 then -hp s z v 2 j k else 0
def outer (s : Nat) (z : Triple) (v : Nat) (x y : C) : Int :=
  s3 fun i => s3 fun j =>
    let a := nxt i
    let b := prev i
    ua x y (i,j)*(ra s z v a b (j+3) + ra s z v b (j+3) a)
-- Product and trace of the two kernel matrices.
def ab (i p j u r l : Nat) : Int := s4 fun t => cv i p r t * cv j u t l
def tr4 (i p j u : Nat) : Int := s4 fun t => ab i p j u t t
-- 192 times the first and second kernel moments.
def firstM (m i p j u : Nat) : Int :=
  12*(ab i p j u m 0 - ab j u i p m 0 +
        2*cv i p 0 0*cv j u m 0 - 2*cv j u 0 0*cv i p m 0)
def secondM (m r i p j u : Nat) : Int :=
  d m r*tr4 i p j u + 2* (ab i p j u m r + ab j u i p m r)
    + 4*(cv j u 0 0*cv i p m r+cv i p 0 0*cv j u m r - d m r*ab i p j u 0 0
       - cv i p m 0*cv j u r 0 - cv j u m 0*cv i p r 0 + d m r*cv i p 0 0*cv j u 0 0)
    + 4*d r 0*(2*ab i p j u m 0-ab j u i p m 0+
       2*cv i p 0 0*cv j u m 0-4*cv j u 0 0*cv i p m 0)
-- Cycle picking current leg i contracted to x, j to y, k left.
def one (s : Nat) (z : Triple) (m i j k p q u w : Nat) : Int :=
  if sgn i == sgn p || sgn j == sgn u then 0 else
   firstM m i p j u * hp s z 0 q w k +
    s4 (fun r =>
       let a := hp s z r k q w
       if a == 0 then 0 else secondM m r i p j u * a)
def tri (s : Nat) (z : Triple) (v m b : Nat) (x y : C) : Int :=
  field v b fun i j k =>
    choices x fun p q => choices y fun u w =>
     one s z m i j k p q u w - one s z m i k j p q u w
def vol (s : Nat) (z : Triple) (v : Nat) (x y : C) : Int :=
   tri s z v 1 2 x y - tri s z v 2 1 x y
def correction (x : C) (z : Triple) (q : Terms) : Int :=
  sumT q fun l i j => if l == 0 then 0 else
   choices (i,j) fun u b => d (sp x.2) u*stf3 z l x.1 b
def rule (s : Nat) (z : Triple) (v : Nat) (x y : C) (a b r : Int) : Bool :=
   outer s z v x y == a && vol s z v x y == b && 12*a - 5*b == 20*r
theorem w7 :
   rule 1 (1,1,0) 0 (3,6) (1,2) 0 60 (-15) = true ∧
   rule 2 (1,1,0) 0 (3,6) (1,2) (-5) (-12) 0 = true ∧
   (q0z1.all fun e => e.2.2.1 != 3 && e.2.2.2 != 3) = true := by decide +kernel
#print axioms w7
theorem w10 :
   rule 1 (1,2,2) 3 (1,4) (2,3) 0 36 (-9) = true ∧
   rule 2 (1,2,2) 3 (1,4) (2,3) (-15) (-36) 0 = true ∧
   correction (1,4) (1,2,2) q3z7 = 0 := by decide +kernel
#print axioms w10
theorem w11 :
   rule 1 (1,1,3) 0 (1,4) (2,2) 0 (-72) 18 = true ∧
   rule 2 (1,1,3) 0 (1,4) (2,2) 0 0 0 = true ∧
   correction (1,4) (1,1,3) q0z6 = 0 := by decide +kernel
#print axioms w11
theorem extract :
   (s3 fun i => ee (1,4) (i,i) (0,1,1,0)) = 9*(-6*X 0-2*X 1-2*X 2) ∧
   -55*row0-6*row3-9*row6-36*row7+28*row10+24*row11 =
    432*(-6*X 0-2*X 1-2*X 2) ∧
   12*((-36:Int)*(-15)+28*(-9)+24*18) = 5*432*4 := by decide +kernel
#print axioms extract
theorem factors :
   (30*64=1920 ∧ 10*4*6*8=1920 ∧
    64*6=2*192 ∧ 16*12=192 ∧ 8*6=48 ∧ 32*6=4*48 ∧
    3*720=5*108*4 ∧ 1728=4*108*4 ∧ 720=80*9 ∧ 1728=192*9) := by decide +kernel
#print axioms factors

end R2456.CubicScalar
