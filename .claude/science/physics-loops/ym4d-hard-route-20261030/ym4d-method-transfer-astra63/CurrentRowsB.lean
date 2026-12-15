namespace R2456.CurrentRowsB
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


def q1 : Terms := [(6,0,1,1),(-6,0,2,2)]
def q11 : Terms := []
def q20 : Terms := []
def q0 : Terms := [(-12,0,1,2),(12,1,1,3),(12,2,2,3),(-6,3,1,1),(-6,3,2,2),(6,3,3,3)]
def q15 : Terms := [(12,0,4,5),(12,1,4,6),(12,2,5,6),(-6,3,4,4),(-6,3,5,5),(6,3,6,6)]
def q2 : Terms := [(-6,0,2,3),(-3,1,1,1),(3,1,2,2),(3,1,3,3),(-6,2,1,2),(-6,3,1,3)]
def q3 : Terms := [(8,1,1,6),(8,1,3,4),(4,2,2,6),(4,2,3,5),(-10,3,1,4),(-2,3,2,5),(6,3,3,6),(-6,4,1,2)]
def q14 : Terms := []
def q7 : Terms := [(6,0,1,3),(-6,1,1,2),(3,2,1,1),(-3,2,2,2),(3,2,3,3),(-6,3,2,3)]
def q8 : Terms := [(-6,0,3,6),(8,1,2,6),(-4,1,3,5),(-4,2,1,6),(8,2,3,4),(2,3,1,5),(-10,3,2,4),(3,4,1,1),(-3,4,2,2)]
def q9 : Terms := [(4,1,1,6),(4,1,3,4),(8,2,2,6),(8,2,3,5),(-2,3,1,4),(-10,3,2,5),(6,3,3,6),(6,4,1,2)]
def q4 : Terms := [(6,0,3,6),(-4,1,2,6),(8,1,3,5),(8,2,1,6),(-4,2,3,4),(-10,3,1,5),(2,3,2,4),(3,4,1,1),(-3,4,2,2)]
def q13 : Terms := [(-6,0,3,4),(2,1,2,4),(-2,2,1,4),(2,2,3,6),(-2,3,3,5),(3,4,1,3),(3,5,1,2),(3,6,2,2),(3,6,3,3)]
def q5 : Terms := [(-6,0,3,5),(-6,1,1,4),(4,1,2,5),(8,1,3,6),(-6,2,1,5),(-4,2,2,4),(-8,3,1,6),(-6,3,3,4),(-3,4,2,3),(-3,5,1,1),(-3,5,2,2),(-3,5,3,3)]
def q6 : Terms := [(12,0,1,2),(12,1,1,3),(12,2,2,3),(-6,3,1,1),(-6,3,2,2),(6,3,3,3)]
def q12 : Terms := [(6,0,3,5),(-2,1,2,5),(2,1,3,6),(2,2,1,5),(-2,3,3,4),(-3,4,2,3),(3,5,1,1),(3,5,2,2),(3,5,3,3)]
def a1x11 : Terms := []
def a1x20 : Terms := []
def a0x1 : Terms := []
def a1x15 : Terms := [(-12,0,2,4),(4,1,3,4),(-4,2,2,6),(-4,3,1,4),(4,3,2,5),(-6,4,1,2),(6,5,1,3),(6,6,2,3),(6,7,3,3)]
def a1x2 : Terms := []
def a3x14 : Terms := []
def a11x20 : Terms := [(-24,0,3,6),(-8,1,2,6),(-8,1,3,5),(8,2,1,6),(8,2,3,4),(12,4,1,1),(12,4,2,2)]
def a0x7 : Terms := []
def a3x8 : Terms := [(-6,0,2,4),(-2,1,3,4),(2,2,2,6),(2,3,1,4),(-2,3,2,5),(3,4,1,2),(-3,5,1,3),(-3,6,2,3),(-3,7,3,3)]
def a3x9 : Terms := []
def a4x13 : Terms := []
def a4x5 : Terms := []
def a14x1 : Terms := []
def a3x1 : Terms := [(-6,0,1,2),(-6,1,1,3),(-6,2,2,3),(3,3,1,1),(3,3,2,2),(-3,3,3,3)]
def a14x0 : Terms := []
def a3x11 : Terms := []
def a4x11 : Terms := []
def a3x6 : Terms := []
def a5x1 : Terms := []
def a4x2 : Terms := []
def a4x1 : Terms := [(-6,0,1,1)]
def a4x0 : Terms := []
def a3x0 : Terms := [(-12,0,1,1)]
def a12x1 : Terms := [(-6,0,2,3),(3,1,1,1),(-3,1,2,2),(-3,1,3,3),(6,2,1,2),(6,3,1,3)]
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


def erow0 : Int := (-48)*X 1
theorem echeck0 : wardOp (1, 2) (3, 3) (1, 1) q1 q11 a1x11 = erow0 := by decide +kernel
#print axioms echeck0
def erow1 : Int := (48)*X 4
theorem echeck1 : wardOp (1, 2) (6, 6) (1, 1) q1 q20 a1x20 = erow1 := by decide +kernel
#print axioms echeck1
def erow2 : Int := (192)*X 2
theorem echeck2 : wardOp (1, 1) (1, 2) (3, 3) q0 q1 a0x1 = erow2 := by decide +kernel
#print axioms echeck2
def erow3 : Int := (48)*X 20
theorem echeck3 : wardOp (1, 2) (4, 4) (3, 3) q1 q15 a1x15 = erow3 := by decide +kernel
#print axioms echeck3
def erow4 : Int := (-48)*X 2 + (-24)*X 3
theorem echeck4 : wardOp (1, 2) (1, 3) (3, 1) q1 q2 a1x2 = erow4 := by decide +kernel
#print axioms echeck4
def erow5 : Int := (-8)*X 5 + (-12)*X 12
theorem echeck5 : wardOp (1, 4) (3, 6) (1, 2) q3 q14 a3x14 = erow5 := by decide +kernel
#print axioms echeck5
def erow6 : Int := (-16)*X 19 + (-384)*X 20
theorem echeck6 : wardOp (3, 3) (6, 6) (1, 2) q11 q20 a11x20 = erow6 := by decide +kernel
#print axioms echeck6
def erow7 : Int := (48)*X 0 + (48)*X 1 + (-48)*X 2
theorem echeck7 : wardOp (1, 1) (2, 3) (3, 1) q0 q7 a0x7 = erow7 := by decide +kernel
#print axioms echeck7
def erow8 : Int := (16)*X 5 + (-24)*X 9 + (-24)*X 20
theorem echeck8 : wardOp (1, 4) (2, 4) (3, 3) q3 q8 a3x8 = erow8 := by decide +kernel
#print axioms echeck8
def erow9 : Int := (4)*X 9 + (-8)*X 13 + (-4)*X 16 + (-8)*X 17
theorem echeck9 : divOp 1 2 (1, 5) (3, 3) = erow9 := by decide +kernel
#print axioms echeck9
def erow10 : Int := (8)*X 6 + (32)*X 13 + (24)*X 17 + (32)*X 18
theorem echeck10 : divOp 1 1 (2, 5) (3, 3) = erow10 := by decide +kernel
#print axioms echeck10
def erow11 : Int := (32)*X 5 + (-12)*X 10 + (-12)*X 11 + (-24)*X 12
theorem echeck11 : wardOp (1, 4) (2, 5) (1, 2) q3 q9 a3x9 = erow11 := by decide +kernel
#print axioms echeck11
def erow12 : Int := (-12)*X 5 + (-9)*X 11 + (-12)*X 14 + (30)*X 17
theorem echeck12 : wardOp (1, 5) (3, 5) (2, 3) q4 q13 a4x13 = erow12 := by decide +kernel
#print axioms echeck12
def erow13 : Int := (36)*X 5 + (9)*X 11 + (12)*X 14 + (-30)*X 17
theorem echeck13 : wardOp (1, 5) (1, 6) (3, 1) q4 q5 a4x5 = erow13 := by decide +kernel
#print axioms echeck13
def erow14 : Int := (8)*X 7 + (-24)*X 13 + (8)*X 14 + (-24)*X 17 + (-24)*X 18
theorem echeck14 : divOp 1 1 (2, 6) (2, 3) = erow14 := by decide +kernel
#print axioms echeck14
def erow15 : Int := (8)*X 8 + (24)*X 13 + (-8)*X 14 + (32)*X 17 + (24)*X 18
theorem echeck15 : divOp 1 1 (2, 6) (3, 2) = erow15 := by decide +kernel
#print axioms echeck15
def erow16 : Int := (2)*X 10 + (8)*X 13 + (-8)*X 14 + (8)*X 17 + (8)*X 18
theorem echeck16 : divOp 1 2 (1, 6) (2, 3) = erow16 := by decide +kernel
#print axioms echeck16
def erow17 : Int := (2)*X 11 + (-8)*X 13 + (4)*X 14 + (-4)*X 17 + (-8)*X 18
theorem echeck17 : divOp 1 2 (1, 6) (3, 2) = erow17 := by decide +kernel
#print axioms echeck17
def erow18 : Int := (4)*X 12 + (16)*X 14 + (4)*X 16 + (-8)*X 17 + (-8)*X 18
theorem echeck18 : divOp 1 2 (3, 6) (1, 2) = erow18 := by decide +kernel
#print axioms echeck18
def erow19 : Int := (4)*X 9 + (-4)*X 12 + (-8)*X 14 + (20)*X 15 + (12)*X 16
theorem echeck19 : divOp 0 1 (1, 5) (1, 3) = erow19 := by decide +kernel
#print axioms echeck19
def erow20 : Int := (-8)*X 6 + (-8)*X 9 + (4)*X 11 + (4)*X 12 + (-8)*X 16 + (-40)*X 18
theorem echeck20 : divOp 0 1 (1, 4) (2, 3) = erow20 := by decide +kernel
#print axioms echeck20
theorem einv0 : (4)*erow0 + (1)*erow2 + (4)*erow7 = 192*X 0 := by decide +kernel
#print axioms einv0
theorem einv1 : (-1)*erow0 = 48*X 1 := by decide +kernel
#print axioms einv1
theorem einv2 : (1)*erow2 = 192*X 2 := by decide +kernel
#print axioms einv2
theorem einv3 : (-1)*erow2 + (-4)*erow4 = 96*X 3 := by decide +kernel
#print axioms einv3
theorem einv4 : (1)*erow1 = 48*X 4 := by decide +kernel
#print axioms einv4
theorem einv5 : (1)*erow12 + (1)*erow13 = 24*X 5 := by decide +kernel
#print axioms einv5
theorem einv6 : (5)*erow3 + (-56)*erow5 + (10)*erow8 + (60)*erow9 + (6)*erow10 + (38)*erow11 + (-88)*erow12 + (-80)*erow13 + (228)*erow16 + (192)*erow17 + (60)*erow18 = 48*X 6 := by decide +kernel
#print axioms einv6
theorem einv7 : (-21)*erow3 + (212)*erow5 + (-42)*erow8 + (-252)*erow9 + (-148)*erow11 + (344)*erow12 + (312)*erow13 + (36)*erow14 + (-888)*erow16 + (-744)*erow17 + (-252)*erow18 = 288*X 7 := by decide +kernel
#print axioms einv7
theorem einv8 : (9)*erow3 + (-92)*erow5 + (18)*erow8 + (108)*erow9 + (64)*erow11 + (-152)*erow12 + (-136)*erow13 + (12)*erow15 + (384)*erow16 + (312)*erow17 + (108)*erow18 = 96*X 8 := by decide +kernel
#print axioms einv8
theorem einv9 : (-3)*erow3 + (-6)*erow8 + (4)*erow12 + (4)*erow13 = 144*X 9 := by decide +kernel
#print axioms einv9
theorem einv10 : (1)*erow3 + (-4)*erow5 + (2)*erow8 + (12)*erow9 + (4)*erow11 + (-8)*erow12 + (-8)*erow13 + (36)*erow16 + (24)*erow17 + (12)*erow18 = 24*X 10 := by decide +kernel
#print axioms einv10
theorem einv11 : (-1)*erow3 + (8)*erow5 + (-2)*erow8 + (-12)*erow9 + (-6)*erow11 + (12)*erow12 + (12)*erow13 + (-36)*erow16 + (-24)*erow17 + (-12)*erow18 = 24*X 11 := by decide +kernel
#print axioms einv11
theorem einv12 : (-3)*erow5 + (-1)*erow12 + (-1)*erow13 = 36*X 12 := by decide +kernel
#print axioms einv12
theorem einv13 : (21)*erow3 + (-320)*erow5 + (42)*erow8 + (324)*erow9 + (36)*erow10 + (232)*erow11 + (-564)*erow12 + (-484)*erow13 + (1392)*erow16 + (960)*erow17 + (396)*erow18 + (36)*erow20 = 2016*X 13 := by decide +kernel
#print axioms einv13
theorem einv14 : (-3)*erow3 + (44)*erow5 + (-6)*erow8 + (-36)*erow9 + (-28)*erow11 + (68)*erow12 + (60)*erow13 + (-168)*erow16 + (-132)*erow17 + (-36)*erow18 = 144*X 14 := by decide +kernel
#print axioms einv14
theorem einv15 : (-21)*erow3 + (916)*erow5 + (-42)*erow8 + (-288)*erow9 + (108)*erow10 + (-620)*erow11 + (1472)*erow12 + (1264)*erow13 + (-3720)*erow16 + (-3000)*erow17 + (-828)*erow18 + (252)*erow19 + (108)*erow20 = 5040*X 15 := by decide +kernel
#print axioms einv15
theorem einv16 : (-32)*erow5 + (-18)*erow9 + (-9)*erow10 + (19)*erow11 + (-48)*erow12 + (-40)*erow13 + (114)*erow16 + (96)*erow17 + (27)*erow18 + (-9)*erow20 = 252*X 16 := by decide +kernel
#print axioms einv16
theorem einv17 : (-3)*erow3 + (32)*erow5 + (-6)*erow8 + (-36)*erow9 + (-22)*erow11 + (56)*erow12 + (48)*erow13 + (-132)*erow16 + (-96)*erow17 + (-36)*erow18 = 144*X 17 := by decide +kernel
#print axioms einv17
theorem einv18 : (-21)*erow3 + (286)*erow5 + (-42)*erow8 + (-288)*erow9 + (-18)*erow10 + (-200)*erow11 + (450)*erow12 + (410)*erow13 + (-1200)*erow16 + (-984)*erow17 + (-324)*erow18 + (-18)*erow20 = 1008*X 18 := by decide +kernel
#print axioms einv18
theorem einv19 : (-8)*erow3 + (-1)*erow6 = 16*X 19 := by decide +kernel
#print axioms einv19
theorem einv20 : (1)*erow3 = 48*X 20 := by decide +kernel
#print axioms einv20
def mrow0 : Int := (24)*X 8
theorem mcheck0 : wardOp (3, 6) (1, 2) (1, 1) q14 q1 a14x1 = mrow0 := by decide +kernel
#print axioms mcheck0
def mrow1 : Int := (4)*X 11 + (8)*X 15 + (-8)*X 16
theorem mcheck1 : divOp 1 2 (1, 2) (3, 3) = mrow1 := by decide +kernel
#print axioms mcheck1
def mrow2 : Int := (8)*X 9 + (8)*X 10 + (32)*X 17 + (32)*X 19
theorem mcheck2 : divOp 1 1 (2, 2) (2, 2) = mrow2 := by decide +kernel
#print axioms mcheck2
def mrow3 : Int := (8)*X 9 + (-24)*X 15 + (8)*X 16 + (32)*X 19
theorem mcheck3 : divOp 1 1 (2, 2) (3, 3) = mrow3 := by decide +kernel
#print axioms mcheck3
def mrow4 : Int := (2)*X 12 + (-4)*X 15 + (4)*X 16 + (8)*X 18
theorem mcheck4 : divOp 1 2 (1, 3) (2, 3) = mrow4 := by decide +kernel
#print axioms mcheck4
def mrow5 : Int := (-8)*X 5 + (-8)*X 7 + (-12)*X 11 + (36)*X 21
theorem mcheck5 : wardOp (1, 4) (1, 2) (3, 3) q3 q1 a3x1 = mrow5 := by decide +kernel
#print axioms mcheck5
def mrow6 : Int := (4)*X 10 + (4)*X 13 + (4)*X 15 + (8)*X 17 + (-4)*X 18
theorem mcheck6 : divOp 1 1 (1, 2) (2, 1) = mrow6 := by decide +kernel
#print axioms mcheck6
def mrow7 : Int := (8)*X 9 + (8)*X 14 + (-8)*X 15 + (-8)*X 18 + (16)*X 19
theorem mcheck7 : divOp 1 1 (2, 2) (1, 1) = mrow7 := by decide +kernel
#print axioms mcheck7
def mrow8 : Int := (24)*X 0 + (-24)*X 3 + (24)*X 5 + (24)*X 6 + (24)*X 8
theorem mcheck8 : wardOp (3, 6) (1, 1) (2, 1) q14 q0 a14x0 = mrow8 := by decide +kernel
#print axioms mcheck8
def mrow9 : Int := (-4)*X 11 + (2)*X 12 + (-20)*X 15 + (-8)*X 16 + (4)*X 18
theorem mcheck9 : divOp 0 1 (1, 2) (3, 1) = mrow9 := by decide +kernel
#print axioms mcheck9
def mrow10 : Int := (24)*X 0 + (96)*X 2 + (-24)*X 3 + (32)*X 5 + (32)*X 7 + (-12)*X 14
theorem mcheck10 : wardOp (1, 4) (3, 3) (1, 2) q3 q11 a3x11 = mrow10 := by decide +kernel
#print axioms mcheck10
def mrow11 : Int := (-24)*X 0 + (-96)*X 2 + (24)*X 3 + (-16)*X 5 + (-16)*X 7 + (-12)*X 14
theorem mcheck11 : wardOp (1, 4) (3, 3) (2, 1) q3 q11 a3x11 = mrow11 := by decide +kernel
#print axioms mcheck11
def mrow12 : Int := (120)*X 0 + (96)*X 2 + (24)*X 3 + (16)*X 5 + (-32)*X 7 + (12)*X 14
theorem mcheck12 : wardOp (1, 5) (3, 3) (1, 1) q4 q11 a4x11 = mrow12 := by decide +kernel
#print axioms mcheck12
def mrow13 : Int := (72)*X 2 + (-16)*X 3 + (-24)*X 6 + (-48)*X 7 + (-24)*X 8 + (-12)*X 12 + (-12)*X 14
theorem mcheck13 : wardOp (1, 4) (2, 2) (1, 2) q3 q6 a3x6 = mrow13 := by decide +kernel
#print axioms mcheck13
def mrow14 : Int := (20)*X 3 + (24)*X 5 + (-28)*X 7 + (-3)*X 12 + (-30)*X 15 + (-12)*X 16 + (6)*X 18
theorem mcheck14 : wardOp (1, 6) (1, 2) (3, 1) q5 q1 a5x1 = mrow14 := by decide +kernel
#print axioms mcheck14
def mrow15 : Int := (20)*X 3 + (-12)*X 4 + (16)*X 5 + (48)*X 6 + (40)*X 7 + (48)*X 8 + (6)*X 12
theorem mcheck15 : wardOp (1, 5) (1, 3) (1, 3) q4 q2 a4x2 = mrow15 := by decide +kernel
#print axioms mcheck15
def mrow16 : Int := (-12)*X 2 + (-20)*X 3 + (8)*X 5 + (12)*X 6 + (20)*X 7 + (48)*X 8 + (6)*X 13
theorem mcheck16 : wardOp (1, 5) (1, 3) (3, 1) q4 q2 a4x2 = mrow16 := by decide +kernel
#print axioms mcheck16
def mrow17 : Int := (-16)*X 3 + (16)*X 5 + (24)*X 6 + (16)*X 7 + (60)*X 8 + (-6)*X 12 + (6)*X 13
theorem mcheck17 : wardOp (1, 5) (1, 2) (2, 1) q4 q1 a4x1 = mrow17 := by decide +kernel
#print axioms mcheck17
def mrow18 : Int := (96)*X 0 + (-24)*X 1 + (72)*X 2 + (8)*X 5 + (-24)*X 6 + (-16)*X 7 + (24)*X 8 + (12)*X 11
theorem mcheck18 : wardOp (1, 5) (1, 1) (3, 3) q4 q0 a4x0 = mrow18 := by decide +kernel
#print axioms mcheck18
def mrow19 : Int := (16)*X 3 + (24)*X 4 + (32)*X 5 + (48)*X 6 + (32)*X 7 + (60)*X 8 + (6)*X 12 + (-6)*X 13
theorem mcheck19 : wardOp (1, 5) (1, 2) (1, 2) q4 q1 a4x1 = mrow19 := by decide +kernel
#print axioms mcheck19
def mrow20 : Int := (72)*X 2 + (16)*X 3 + (-32)*X 5 + (72)*X 6 + (16)*X 7 + (-48)*X 8 + (-12)*X 13 + (-12)*X 14
theorem mcheck20 : wardOp (1, 4) (1, 1) (1, 2) q3 q0 a3x0 = mrow20 := by decide +kernel
#print axioms mcheck20
def mrow21 : Int := (-4)*X 3 + (-4)*X 5 + (-3)*X 12 + (30)*X 15 + (12)*X 16 + (-6)*X 18 + (-3)*X 20 + (-12)*X 21
theorem mcheck21 : wardOp (3, 4) (1, 2) (3, 1) q12 q1 a12x1 = mrow21 := by decide +kernel
#print axioms mcheck21
theorem minv0 : (62)*mrow0 + (18)*mrow8 + (31)*mrow10 + (29)*mrow11 + (22)*mrow12 + (-49)*mrow13 + (-40)*mrow15 + (-36)*mrow16 + (38)*mrow17 + (-20)*mrow19 + (11)*mrow20 = 3120*X 0 := by decide +kernel
#print axioms minv0
theorem minv1 : (2146)*mrow0 + (-6)*mrow8 + (-1170)*mrow9 + (488)*mrow10 + (77)*mrow11 + (231)*mrow12 + (-677)*mrow13 + (780)*mrow14 + (-680)*mrow15 + (792)*mrow16 + (-446)*mrow17 + (-390)*mrow18 + (-340)*mrow19 + (343)*mrow20 = 9360*X 1 := by decide +kernel
#print axioms minv1
theorem minv2 : (-18)*mrow0 + (-22)*mrow8 + (-9)*mrow10 + (-21)*mrow11 + (2)*mrow12 + (31)*mrow13 + (20)*mrow15 + (44)*mrow16 + (-32)*mrow17 + (10)*mrow19 + (1)*mrow20 = 3120*X 2 := by decide +kernel
#print axioms minv2
theorem minv3 : (-274)*mrow0 + (-306)*mrow8 + (-7)*mrow10 + (92)*mrow11 + (81)*mrow12 + (53)*mrow13 + (160)*mrow15 + (-168)*mrow16 + (134)*mrow17 + (80)*mrow19 + (-57)*mrow20 = 15600*X 3 := by decide +kernel
#print axioms minv3
theorem minv4 : (-162)*mrow0 + (-68)*mrow8 + (-16)*mrow10 + (6)*mrow11 + (18)*mrow12 + (19)*mrow13 + (-80)*mrow15 + (136)*mrow16 + (-28)*mrow17 + (90)*mrow19 + (9)*mrow20 = 3120*X 4 := by decide +kernel
#print axioms minv4
theorem minv5 : (-114)*mrow0 + (34)*mrow8 + (8)*mrow10 + (-3)*mrow11 + (-9)*mrow12 + (23)*mrow13 + (40)*mrow15 + (-68)*mrow16 + (14)*mrow17 + (20)*mrow19 + (-37)*mrow20 = 3120*X 5 := by decide +kernel
#print axioms minv5
theorem minv6 : (-664)*mrow0 + (84)*mrow8 + (-202)*mrow10 + (-38)*mrow11 + (16)*mrow12 + (183)*mrow13 + (160)*mrow15 + (352)*mrow16 + (-126)*mrow17 + (80)*mrow19 + (73)*mrow20 = 15600*X 6 := by decide +kernel
#print axioms minv6
theorem minv7 : (346)*mrow0 + (-126)*mrow8 + (303)*mrow10 + (57)*mrow11 + (-24)*mrow12 + (-437)*mrow13 + (-240)*mrow15 + (-528)*mrow16 + (514)*mrow17 + (-120)*mrow19 + (53)*mrow20 = 15600*X 7 := by decide +kernel
#print axioms minv7
theorem minv8 : (1)*mrow0 = 24*X 8 := by decide +kernel
#print axioms minv8
theorem minv9 : (2968)*mrow0 + (-5850)*mrow3 + (11700)*mrow4 + (11700)*mrow7 + (-258)*mrow8 + (3499)*mrow10 + (4156)*mrow11 + (183)*mrow12 + (-446)*mrow13 + (-1420)*mrow15 + (-1824)*mrow16 + (2662)*mrow17 + (-710)*mrow19 + (774)*mrow20 = 46800*X 9 := by decide +kernel
#print axioms minv9
theorem minv10 : (23944)*mrow0 + (11700)*mrow1 + (-5850)*mrow2 + (5850)*mrow3 + (11700)*mrow4 + (23400)*mrow6 + (7786)*mrow8 + (11700)*mrow9 + (3717)*mrow10 + (1198)*mrow11 + (-2061)*mrow12 + (-5718)*mrow13 + (-7800)*mrow14 + (-3060)*mrow15 + (-38192)*mrow16 + (18546)*mrow17 + (-1530)*mrow19 + (-1258)*mrow20 = 46800*X 10 := by decide +kernel
#print axioms minv10
theorem minv11 : (1028)*mrow0 + (-58)*mrow8 + (-1170)*mrow9 + (189)*mrow10 + (-79)*mrow11 + (-42)*mrow12 + (-456)*mrow13 + (780)*mrow14 + (-420)*mrow15 + (896)*mrow16 + (-498)*mrow17 + (-210)*mrow19 + (304)*mrow20 = 4680*X 11 := by decide +kernel
#print axioms minv11
theorem minv12 : (-2072)*mrow0 + (82)*mrow8 + (-971)*mrow10 + (-424)*mrow11 + (93)*mrow12 + (1734)*mrow13 + (1580)*mrow15 + (5296)*mrow16 + (-4998)*mrow17 + (790)*mrow19 + (-246)*mrow20 = 23400*X 12 := by decide +kernel
#print axioms minv12
theorem minv13 : (-8038)*mrow0 + (-1822)*mrow8 + (-1159)*mrow10 + (4)*mrow11 + (597)*mrow12 + (2136)*mrow13 + (1420)*mrow15 + (5984)*mrow16 + (-2142)*mrow17 + (710)*mrow19 + (-384)*mrow20 = 23400*X 13 := by decide +kernel
#print axioms minv13
theorem minv14 : (-224)*mrow0 + (44)*mrow8 + (-632)*mrow10 + (-933)*mrow11 + (-69)*mrow12 + (-322)*mrow13 + (-40)*mrow15 + (-868)*mrow16 + (584)*mrow17 + (-20)*mrow19 + (-132)*mrow20 = 23400*X 14 := by decide +kernel
#print axioms minv14
theorem minv15 : (-48332)*mrow0 + (29250)*mrow1 + (11700)*mrow4 + (2692)*mrow8 + (29250)*mrow9 + (-9476)*mrow10 + (3131)*mrow11 + (1983)*mrow12 + (22254)*mrow13 + (-35100)*mrow14 + (20480)*mrow15 + (-35024)*mrow16 + (17412)*mrow17 + (10240)*mrow19 + (-13926)*mrow20 = 655200*X 15 := by decide +kernel
#print axioms minv15
theorem minv16 : (23628)*mrow0 + (-52650)*mrow1 + (11700)*mrow4 + (-1368)*mrow8 + (-52650)*mrow9 + (3754)*mrow10 + (-2399)*mrow11 + (-957)*mrow12 + (-9666)*mrow13 + (19500)*mrow14 + (-8920)*mrow15 + (27696)*mrow16 + (-17448)*mrow17 + (-4460)*mrow19 + (7354)*mrow20 = 655200*X 16 := by decide +kernel
#print axioms minv16
theorem minv17 : (-41648)*mrow0 + (-76050)*mrow1 + (40950)*mrow2 + (-40950)*mrow3 + (-46800)*mrow4 + (-81900)*mrow6 + (-29612)*mrow8 + (-76050)*mrow9 + (-4964)*mrow10 + (-7141)*mrow11 + (5487)*mrow12 + (906)*mrow13 + (58500)*mrow14 + (-6880)*mrow15 + (166864)*mrow16 + (-82332)*mrow17 + (-3440)*mrow19 + (16686)*mrow20 = 655200*X 17 := by decide +kernel
#print axioms minv17
theorem minv18 : (-236)*mrow0 + (450)*mrow1 + (900)*mrow4 + (16)*mrow8 + (450)*mrow9 + (2)*mrow10 + (63)*mrow11 + (9)*mrow12 + (42)*mrow13 + (-300)*mrow14 + (40)*mrow15 + (-752)*mrow16 + (576)*mrow17 + (20)*mrow19 + (-98)*mrow20 = 7200*X 18 := by decide +kernel
#print axioms minv18
theorem minv19 : (-26272)*mrow0 + (17550)*mrow1 + (20475)*mrow3 + (-17550)*mrow4 + (-20475)*mrow7 + (1632)*mrow8 + (17550)*mrow9 + (-10146)*mrow10 + (-5799)*mrow11 + (543)*mrow12 + (10334)*mrow13 + (-15600)*mrow14 + (11280)*mrow15 + (-13404)*mrow16 + (4052)*mrow17 + (5640)*mrow19 + (-7496)*mrow20 = 327600*X 19 := by decide +kernel
#print axioms minv19
theorem minv20 : (-2272)*mrow0 + (-390)*mrow5 + (177)*mrow8 + (1170)*mrow9 + (-551)*mrow10 + (166)*mrow11 + (108)*mrow12 + (1154)*mrow13 + (-1950)*mrow14 + (950)*mrow15 + (-1914)*mrow16 + (1067)*mrow17 + (475)*mrow19 + (-661)*mrow20 + (-1170)*mrow21 = 3510*X 20 := by decide +kernel
#print axioms minv20
theorem minv21 : (4916)*mrow0 + (1950)*mrow5 + (-246)*mrow8 + (-5850)*mrow9 + (1288)*mrow10 + (-353)*mrow11 + (-279)*mrow12 + (-2602)*mrow13 + (3900)*mrow14 + (-2140)*mrow15 + (3612)*mrow16 + (-1906)*mrow17 + (-1070)*mrow19 + (1388)*mrow20 = 70200*X 21 := by decide +kernel
#print axioms minv21

end R2456.CurrentRowsB
