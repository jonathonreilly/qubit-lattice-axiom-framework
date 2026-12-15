namespace R2456.FlipValue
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


-- Spatial derivative of component i times component j. Substitute the two divergences.
def jt (a i j : Nat) : Int := 2^(32*((a*6+i)*6+j))
def js (a i j : Nat) : Int :=
  if a == 3 && sp i == 3 then -jt 1 (i-2) j - jt 2 (i-1) j else jt a i j
def deriv (a i j : Nat) : Int :=
  if a == 0 then
   sgn i*(js (nxt (sp i)) (mate i (prev (sp i))) j-
          js (prev (sp i)) (mate i (nxt (sp i))) j)
  else js a i j
def zraw (a b c : Nat) : Int :=
  s3 fun i => s3 fun j =>
   if tm a b i j == 0 then 0 else
    tm a b i j*(deriv c i (j+3)-deriv c (j+3) i)
-- Common multiple 3 for Z.
def grade5 (a i j : Nat) : Int :=
  if a < 4 then 3*(deriv a i j + deriv a j i)
  else zraw (a-4) i j + zraw i j (a-4) + zraw j (a-4) i
def qleg (i j : Nat) : Int :=
  sgn i*(d (sp i) 2*deriv 0 (mate i 1) j - d (sp i) 1*deriv 0 (mate i 2) j)
def contracted (c e : C) : Int :=
  choices c fun i j => choices e fun k l =>
     -(cv i k 0 0)*deriv 0 j l
def qok (c : C) (l : Terms) : Bool :=
  brd l && sumT l grade5 == 36 * choices c qleg
def aok (c e : C) (l : Terms) : Bool :=
  brd l && sumT l grade5 == 36 * contracted c e


def X (i : Nat) : Int := 2^(64*i)
def fEaa (u : C) (v w : C) : Int :=
   X 0*d u.1 u.2*d v.1 v.2*d w.1 w.2 +
   X 1*d u.1 u.2*d v.1 w.1*d v.2 w.2 +
   X 2*d u.1 v.1*d u.2 v.2*d w.1 w.2 +
   X 3*d u.1 v.1*d u.2 w.1*d v.2 w.2
def fEab (u : C) (v w : C) : Int :=
   X 4*d u.1 u.2*d v.1 w.1*d v.2 w.2
def fEtt (u : C) (v w : C) : Int :=
   X 5*d u.1 v.1*d u.2 w.1*d v.2 w.2
def fJm (u : C) (v w : C) : Int :=
   X 6*d u.1 u.2*d v.1 v.2*d w.1 w.2 +
   X 7*d u.1 u.2*d v.1 w.1*d v.2 w.2 +
   X 8*d u.1 u.2*d v.1 w.2*d v.2 w.1 +
   X 9*d u.1 v.1*d u.2 v.2*d w.1 w.2 +
   X 10*d u.1 v.1*d u.2 w.1*d v.2 w.2 +
   X 11*d u.1 v.1*d u.2 w.2*d v.2 w.1 +
   X 12*d u.1 w.1*d u.2 w.2*d v.1 v.2
def fKm (u : Triple) (v w : C) : Int :=
   X 13*eps u.1 v.1 v.2*d u.2.1 u.2.2*d w.1 w.2 +
   X 14*eps u.1 v.1 v.2*d u.2.1 w.1*d u.2.2 w.2 +
   X 15*eps u.1 v.1 w.1*d u.2.1 u.2.2*d v.2 w.2 +
   X 16*eps u.1 v.1 w.1*d u.2.1 v.2*d u.2.2 w.2 +
   X 17*eps u.1 v.1 w.2*d u.2.1 u.2.2*d v.2 w.1 +
   X 18*eps u.1 w.1 w.2*d u.2.1 u.2.2*d v.1 v.2
def fEat (u : C) (v w : C) : Int :=
   X 0*d u.1 u.2*d v.1 v.2*d w.1 w.2 +
   X 1*d u.1 u.2*d v.1 w.1*d v.2 w.2 +
   X 2*d u.1 u.2*d v.1 w.2*d v.2 w.1 +
   X 3*d u.1 v.1*d u.2 v.2*d w.1 w.2 +
   X 4*d u.1 v.1*d u.2 w.1*d v.2 w.2 +
   X 5*d u.1 v.1*d u.2 w.2*d v.2 w.1 +
   X 6*d u.1 v.2*d u.2 w.1*d v.1 w.2 +
   X 7*d u.1 v.2*d u.2 w.2*d v.1 w.1 +
   X 8*d u.1 w.1*d u.2 w.2*d v.1 v.2
def fJa (u : C) (v w : C) : Int :=
   X 9*d u.1 u.2*d v.1 v.2*d w.1 w.2 +
   X 10*d u.1 u.2*d v.1 w.1*d v.2 w.2 +
   X 11*d u.1 v.1*d u.2 v.2*d w.1 w.2 +
   X 12*d u.1 v.1*d u.2 w.1*d v.2 w.2 +
   X 13*d u.1 v.1*d u.2 w.2*d v.2 w.1 +
   X 14*d u.1 w.1*d u.2 w.2*d v.1 v.2
def fKa (u : Triple) (v w : C) : Int :=
   X 15*eps u.1 v.1 w.1*d u.2.1 u.2.2*d v.2 w.2 +
   X 16*eps u.1 v.1 w.1*d u.2.1 v.2*d u.2.2 w.2 +
   X 17*eps u.1 v.1 w.2*d u.2.1 u.2.2*d v.2 w.1 +
   X 18*eps u.1 v.1 w.2*d u.2.1 v.2*d u.2.2 w.1 +
   X 19*eps u.1 w.1 w.2*d u.2.1 u.2.2*d v.1 v.2
def cs (x : C) : C := if x.1 ≤ x.2 then x else revC x
def ty (x : C) := (if x.1 > 3 then 1 else 0) + (if x.2 > 3 then 1 else 0)
def yp (p : C → C → C → Int) (a b c : C) : Int :=
  p a b c+p a (revC b) c+p (revC a) b c+p (revC a) (revC b) c
def plusT (a b c : C) : Int := fEat a b c + fEat (revC a) b c
def plusPlus (a b c : C) : Int := yp fEaa a b c + yp fEaa b a c
def plusMinus (a b c : C) : Int := yp fEab a b c - yp fEab b a (revC c)
def bothT (a b c : C) : Int := fEtt a b c + fEtt b a c -
    fEtt (revC a) (revC b) (revC c) - fEtt (revC b) (revC a) (revC c)
-- Types in order 0 < 1 < 2. The third slot is the dual on B_ij.
def ordered (s t : Nat) (a b c : C) : Int :=
  if s == 0 then
     if t == 0 then plusPlus a b c
     else if t == 1 then plusT a b c else plusMinus a b c
  else if s == 1 then
     if t == 1 then bothT a b c else -plusT b (revC a) (revC c)
  else -plusPlus a b (revC c)
def ee (x y z : C) : Int :=
  let a := cs x
  let b := cs y
  if ty a ≤ ty b then ordered (ty a) (ty b) (sC a) (sC b) z
  else ordered (ty b) (ty a) (sC b) (sC a) z
def j0 (a : C) (y z : C) : Int :=
  let b := sC (cs y)
  if ty y == 1 then fJm a b z+fJm (revC a) b z+
     fJm a (revC b) (revC z)+fJm (revC a) (revC b) (revC z)
  else yp fJa a b (if ty y == 2 then revC z else z)
def jsp (a : Triple) (y z : C) : Int :=
  let b := sC (cs y)
  if ty y == 1 then perm3 (fun k => fKm k b z - fKm k (revC b) (revC z)) a
  else
    let c := if ty y == 2 then revC z else z
    (if ty y == 2 then (-1 : Int) else 1) *
       perm3 (fun k => fKa k b c+fKa k (revC b) c) a
def jj (a b c : Nat) (y z : C) : Int :=
  if (a == 0 && (b == 0 || c == 0)) || (b == 0 && c == 0) then
    if a+b+c == 0 then -(s3 fun i => j0 (i,i) y z)
    else -(s3 fun i => jsp (i,i,a+b+c) y z)
  else if a == 0 then j0 (b,c) y z
  else if b == 0 then j0 (a,c) y z
  else if c == 0 then j0 (a,b) y z
  else jsp (a,b,c) y z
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
def ed (l : Nat) (x y z : C) : Int :=
  if l == 0 then -2*ee x y z
  else -actC l x (fun a => ee a y z) - actC l y (fun b => ee x b z)
         - actB l z (fun c => ee x y c)
def jd (l a b c : Nat) (y z : C) : Int :=
  if l == 0 then -3*jj a b c y z
  else -actZ l a (fun k => jj k b c y z) - actZ l b (fun k => jj a k c y z)
       -actZ l c (fun k => jj a b k y z)
       -actC l y (fun p => jj a b c p z) -actB l z (fun p => jj a b c y p)
def divOp (b c : Nat) (y z : C) : Int := s4 fun l => jd l l b c y z
def applied (q : Terms) (y z : C) : Int :=
  sumT q fun l i j => if l < 4 then ed l (i,j) y z else jj (l-4) i j y z
-- Charge M(e_0, e_k; C_ij) represented on the dual z.
def m0 (k i j : Nat) (z : C) : Int :=
  let a := sp i
  let b := sp j
  let p := z.1
  let q := z.2
  if i ≤ 3 && 3 < j then
    X 19 * (s3 fun u => s3 fun v => eps p a u * eps q b v * tm 0 k u v)
  else
    let w := if i ≤ 3 then
      3*(d p a*tm 0 k b q+d p b*tm 0 k a q) - 2*d a b*tm 0 k p q
    else 3*(d q a*tm 0 k p b+d q b*tm 0 k p a) - 2*d a b*tm 0 k p q
    X 20 * d a b*tm 0 k p q + X 21*w
def n0 (z : C) (u : Triple) : Int :=
   d u.1 3*tm u.2.1 u.2.2 z.1 z.2 +
   3*d u.1 0*(d u.2.1 0*tm 3 u.2.2 z.1 z.2 - d u.2.1 3*tm 0 u.2.2 z.1 z.2)
def sn (z : C) (a b c : Nat) : Int := perm3 (n0 z) (a,b,c)
def trn (z : C) (a : Nat) : Int := s4 fun i => sn z i i a
def n1 (a b c : Nat) (z : C) : Int :=
  X 20 * (6*sn z a b c - d a b*trn z c - d b c*trn z a - d a c*trn z b)
def v0 (l : Terms) (z : C) : Int :=
  sumT l fun k i j =>
  if k == 1 then m0 2 i j z
  else if k == 2 then -m0 1 i j z
  else if k < 4 then 0 else n1 (k-4) i j z
def wardOp (x y z : C) (qa qb a5 : Terms) : Int :=
  applied qa y z - applied qb x z - v0 a5 z



def tilt (u j i : Nat) : Int :=
 if j ≤ 3 then 0 else
 if u == 0 then deriv 0 (sp j) i else deriv u (sp j) i+deriv (sp j) u i
def mrow0 : Int := (24)*X 8
def mrow1 : Int := (4)*X 11 + (8)*X 15 + (-8)*X 16
def mrow2 : Int := (8)*X 9 + (8)*X 10 + (32)*X 17 + (32)*X 19
def mrow3 : Int := (8)*X 9 + (-24)*X 15 + (8)*X 16 + (32)*X 19
def mrow4 : Int := (2)*X 12 + (-4)*X 15 + (4)*X 16 + (8)*X 18
def mrow5 : Int := (-8)*X 5 + (-8)*X 7 + (-12)*X 11 + (36)*X 21
def mrow6 : Int := (4)*X 10 + (4)*X 13 + (4)*X 15 + (8)*X 17 + (-4)*X 18
def mrow7 : Int := (8)*X 9 + (8)*X 14 + (-8)*X 15 + (-8)*X 18 + (16)*X 19
def mrow8 : Int := (24)*X 0 + (-24)*X 3 + (24)*X 5 + (24)*X 6 + (24)*X 8
def mrow9 : Int := (-4)*X 11 + (2)*X 12 + (-20)*X 15 + (-8)*X 16 + (4)*X 18
def mrow10 : Int := (24)*X 0 + (96)*X 2 + (-24)*X 3 + (32)*X 5 + (32)*X 7 + (-12)*X 14
def mrow11 : Int := (-24)*X 0 + (-96)*X 2 + (24)*X 3 + (-16)*X 5 + (-16)*X 7 + (-12)*X 14
def mrow12 : Int := (120)*X 0 + (96)*X 2 + (24)*X 3 + (16)*X 5 + (-32)*X 7 + (12)*X 14
def mrow13 : Int := (72)*X 2 + (-16)*X 3 + (-24)*X 6 + (-48)*X 7 + (-24)*X 8 + (-12)*X 12 + (-12)*X 14
def mrow14 : Int := (20)*X 3 + (24)*X 5 + (-28)*X 7 + (-3)*X 12 + (-30)*X 15 + (-12)*X 16 + (6)*X 18
def mrow15 : Int := (20)*X 3 + (-12)*X 4 + (16)*X 5 + (48)*X 6 + (40)*X 7 + (48)*X 8 + (6)*X 12
def mrow16 : Int := (-12)*X 2 + (-20)*X 3 + (8)*X 5 + (12)*X 6 + (20)*X 7 + (48)*X 8 + (6)*X 13
def mrow17 : Int := (-16)*X 3 + (16)*X 5 + (24)*X 6 + (16)*X 7 + (60)*X 8 + (-6)*X 12 + (6)*X 13
def mrow18 : Int := (96)*X 0 + (-24)*X 1 + (72)*X 2 + (8)*X 5 + (-24)*X 6 + (-16)*X 7 + (24)*X 8 + (12)*X 11
def mrow19 : Int := (16)*X 3 + (24)*X 4 + (32)*X 5 + (48)*X 6 + (32)*X 7 + (60)*X 8 + (6)*X 12 + (-6)*X 13
def mrow20 : Int := (72)*X 2 + (16)*X 3 + (-32)*X 5 + (72)*X 6 + (16)*X 7 + (-48)*X 8 + (-12)*X 13 + (-12)*X 14
def mrow21 : Int := (-4)*X 3 + (-4)*X 5 + (-3)*X 12 + (30)*X 15 + (12)*X 16 + (-6)*X 18 + (-3)*X 20 + (-12)*X 21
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
def y15 : Terms := [(24,1,1,4),(8,2,1,5),(-8,2,2,4),(8,3,1,6),(-8,3,3,4),(-12,5,2,2),(-12,5,3,3)]
theorem jet15 : brd y15=true ∧ sumT y15 grade5 = 36*choices (4, 4) (tilt 1) := by decide +kernel
#print axioms jet15
def y16 : Terms := [(2,0,3,4),(8,1,1,5),(6,1,2,4),(6,2,1,4),(-4,2,2,5),(2,2,3,6),(-6,3,3,5),(-3,4,1,3),(9,5,1,2),(-3,6,2,2),(-3,6,3,3)]
theorem jet16 : brd y16=true ∧ sumT y16 grade5 = 36*choices (4, 5) (tilt 1) := by decide +kernel
#print axioms jet16
def yr1 : Int := (16)*X 0 + (24)*X 2 + (24)*X 3 + (-40)*X 5 + (24)*X 7 + (6)*X 12 + (6)*X 14 + (60)*X 15 + (-60)*X 16 + (-24)*X 18 + (-12)*X 19
theorem test1 : applied y15 (4, 5) (1, 3)-applied y16 (4, 4) (1, 3) = yr1 := by decide +kernel
#print axioms test1
theorem inverse1 : (-4016)*mrow0 + (5850)*mrow1 + (-819)*mrow3 + (-2574)*mrow4 + (819)*mrow7 + (-968)*mrow8 + (5850)*mrow9 + (-890)*mrow10 + (454)*mrow11 + (608)*mrow12 + (2040)*mrow13 + (-3744)*mrow14 + (2024)*mrow15 + (-1808)*mrow16 + (828)*mrow17 + (1012)*mrow19 + (-996)*mrow20 = 1092*yr1 := by decide +kernel
#print axioms inverse1
theorem value1 : ((-4016)*srow0 + (5850)*srow1 + (-819)*srow3 + (-2574)*srow4 + (819)*srow7 + (-968)*srow8 + (5850)*srow9 + (-890)*srow10 + (454)*srow11 + (608)*srow12 + (2040)*srow13 + (-3744)*srow14 + (2024)*srow15 + (-1808)*srow16 + (828)*srow17 + (1012)*srow19 + (-996)*srow20)*1 = (1092:Int)*12*96*1 := by decide +kernel
#print axioms value1
def y4 : Terms := [(6,0,1,2),(-6,1,1,3),(-6,2,2,3),(3,3,1,1),(3,3,2,2),(-3,3,3,3)]
theorem jet4 : brd y4=true ∧ sumT y4 grade5 = 36*choices (1, 5) (tilt 0) := by decide +kernel
#print axioms jet4
def y5 : Terms := [(6,0,1,3),(6,1,1,2),(-3,2,1,1),(3,2,2,2),(-3,2,3,3),(6,3,2,3)]
theorem jet5 : brd y5=true ∧ sumT y5 grade5 = 36*choices (1, 6) (tilt 0) := by decide +kernel
#print axioms jet5
def yr0 : Int := (-12)*X 2 + (-24)*X 3 + (12)*X 4 + (-48)*X 5 + (24)*X 6
theorem test0 : applied y4 (1, 6) (3, 2)-applied y5 (1, 5) (3, 2) = yr0 := by decide +kernel
#print axioms test0
theorem inverse0 : (12)*mrow0 + (-2)*mrow8 + (-9)*mrow10 + (-1)*mrow11 + (2)*mrow12 + (-4)*mrow13 + (-20)*mrow15 + (44)*mrow16 + (-12)*mrow17 + (16)*mrow20 = 20*yr0 := by decide +kernel
#print axioms inverse0
theorem value0 : ((12)*srow0 + (-2)*srow8 + (-9)*srow10 + (-1)*srow11 + (2)*srow12 + (-4)*srow13 + (-20)*srow15 + (44)*srow16 + (-12)*srow17 + (16)*srow20)*16 = (20:Int)*12*96*1 := by decide +kernel
#print axioms value0

end R2456.FlipValue
