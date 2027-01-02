namespace R2456.WardRank1x0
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
def targ : Nat := 1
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
def fEAL (_ : C) (_ : C) (_ : Tr) : Int := 0
def fEAB (u : C) (v : C) (z : Tr) : Int :=
   X 0*d u.2 v.2*(s3 fun a => eps u.1 v.1 a*ha z a 0 0)
def fEBB (_ : C) (_ : C) (_ : Tr) : Int := 0
def fEBL (_ : C) (_ : C) (_ : Tr) : Int := 0
def fELL (u : C) (v : C) (z : Tr) : Int :=
   X 1*eps u.1 u.2 v.1*ha z v.2 0 0 +
   X 2*d v.1 v.2*(s3 fun a => eps u.1 u.2 a*ha z a 0 0)
def fJUA (_ : C) (_ : C) (_ : Tr) : Int := 0
def fJVA (_ : Triple) (_ : C) (_ : Tr) : Int := 0
def fJUB (_ : C) (_ : C) (_ : Tr) : Int := 0
def fJVB (_ : Triple) (_ : C) (_ : Tr) : Int := 0
def fJUL (u : C) (v : C) (z : Tr) : Int :=
   X 3*eps u.1 v.1 v.2*ha z u.2 0 0 +
   X 4*d u.2 v.2*(s3 fun a => eps u.1 v.1 a*ha z a 0 0) +
   X 5*d u.2 v.1*(s3 fun a => eps u.1 v.2 a*ha z a 0 0)
def fJVL (u : Triple) (v : C) (z : Tr) : Int :=
   X 6*d u.1 u.2.1*d u.2.2 v.1*ha z v.2 0 0 +
   X 7*d u.1 u.2.1*d u.2.2 v.2*ha z v.1 0 0 +
   X 8*d u.1 u.2.1*d v.1 v.2*ha z u.2.2 0 0 +
   X 9*d u.1 v.1*d u.2.1 v.2*ha z u.2.2 0 0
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


def q0z2 : Terms := [(-6,0,2,3),(-3,1,1,1),(3,1,2,2),(3,1,3,3),(-6,2,1,2),(-6,3,1,3)]
def q0z18 : Terms := [(-12,0,4,5),(12,1,4,6),(12,2,5,6),(-6,3,4,4),(-6,3,5,5),(6,3,6,6)]
def q3z5 : Terms := [(2,0,3,4),(-2,1,1,5),(-4,1,2,4),(2,2,1,4),(-4,2,2,5),(-8,3,2,6),(-2,3,3,5),(3,4,1,3),(-3,6,3,3)]
def q3z10 : Terms := [(2,0,3,5),(4,1,1,4),(-2,1,2,5),(4,2,1,5),(2,2,2,4),(8,3,1,6),(2,3,3,4),(3,4,2,3),(3,5,3,3)]
def row0 : Int := (-4)*X 2
theorem component0 : tv 1 (1, 5) (2, 0, 0) = row0 := by decide +kernel
#print axioms component0
def row1 : Int := (8)*X 1
theorem component1 : tv 1 (2, 4) (2, 0, 0) = row1 := by decide +kernel
#print axioms component1
def row2 : Int := (4)*X 4 + (-4)*X 6 + (4)*X 8
theorem component2 : zv 1 1 (2, 4) (3, 0, 0) = row2 := by decide +kernel
#print axioms component2
def row3 : Int := (-2)*X 4 + (-2)*X 5 + (-4)*X 6 + (2)*X 9
theorem component3 : zv 1 2 (1, 4) (3, 0, 0) = row3 := by decide +kernel
#print axioms component3
def row4 : Int := (2)*X 3 + (2)*X 4 + (-4)*X 8 + (2)*X 9
theorem component4 : zv 1 2 (3, 4) (1, 0, 0) = row4 := by decide +kernel
#print axioms component4
def row5 : Int := (-2)*X 3 + (2)*X 5 + (-20)*X 7 + (-4)*X 9
theorem component5 : zv 0 1 (2, 4) (2, 0, 0) = row5 := by decide +kernel
#print axioms component5
def row6 : Int := (-2)*X 4 + (-6)*X 5 + (-20)*X 6 + (-4)*X 9
theorem component6 : zv 0 1 (1, 5) (2, 0, 0) = row6 := by decide +kernel
#print axioms component6
def row7 : Int := (8)*X 3 + (-12)*X 6 + (4)*X 7 + (-12)*X 8 + (-4)*X 9
theorem component7 : jv 0 (1, 1, 2) (2, 0, 0) = row7 := by decide +kernel
#print axioms component7
def row8 : Int := (-24)*X 0
theorem component8 : clean (1, 3) (5, 5) = true ∧ ward (1, 3) (5, 5) (1, 0, 0) q0z2 q0z18 = row8 := by decide +kernel
#print axioms component8
def row9 : Int := (6)*X 3 + (6)*X 4 + (-12)*X 6 + (-12)*X 9
theorem component9 : clean (1, 6) (2, 6) = true ∧ ward (1, 6) (2, 6) (3, 0, 0) q3z5 q3z10 = row9 := by decide +kernel
#print axioms component9
theorem inverse0 : (-1)*row8 = 24*X 0 := by decide +kernel
#print axioms inverse0
theorem inverse1 : (1)*row1 = 8*X 1 := by decide +kernel
#print axioms inverse1
theorem inverse2 : (-1)*row0 = 4*X 2 := by decide +kernel
#print axioms inverse2
theorem inverse3 : (-48)*row2 + (483)*row3 + (-3)*row4 + (-3)*row5 + (-162)*row6 + (-15)*row7 + (140)*row9 = 720*X 3 := by decide +kernel
#print axioms inverse3
theorem inverse4 : (4)*row2 + (-19)*row3 + (19)*row4 + (-1)*row5 + (6)*row6 + (-5)*row7 = 80*X 4 := by decide +kernel
#print axioms inverse4
theorem inverse5 : (264)*row2 + (-159)*row3 + (-321)*row4 + (39)*row5 + (-54)*row6 + (195)*row7 + (-140)*row9 = 720*X 5 := by decide +kernel
#print axioms inverse5
theorem inverse6 : (-51)*row2 + (21)*row3 + (39)*row4 + (-6)*row5 + (-9)*row6 + (-30)*row7 + (25)*row9 = 360*X 6 := by decide +kernel
#print axioms inverse6
theorem inverse7 : (12)*row2 + (-87)*row3 + (-33)*row4 + (-33)*row5 + (18)*row6 + (15)*row7 + (-20)*row9 = 720*X 7 := by decide +kernel
#print axioms inverse7
theorem inverse8 : (42)*row2 + (213)*row3 + (-93)*row4 + (-3)*row5 + (-72)*row6 + (-15)*row7 + (50)*row9 = 720*X 8 := by decide +kernel
#print axioms inverse8
theorem inverse9 : (48)*row2 + (57)*row3 + (3)*row4 + (3)*row5 + (-18)*row6 + (15)*row7 + (-20)*row9 = 360*X 9 := by decide +kernel
#print axioms inverse9

end R2456.WardRank1x0
