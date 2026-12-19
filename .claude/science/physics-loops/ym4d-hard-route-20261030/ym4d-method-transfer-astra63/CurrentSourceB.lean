namespace R2456.CurrentSourceB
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
-- Output coordinates are twice the projection; rotate the three legs cyclically.
def proj0 (z : C) (i j k : Nat) : Int :=
  if i ≤ 3 && j ≤ 3 && k > 3 then eps z.1 i j*d z.2 (sp k)
  else if i > 3 && j > 3 && k ≤ 3 then eps z.2 (sp i) (sp j)*d z.1 k
  else 0
def proj (z : C) (i j k : Nat) : Int :=
  proj0 z i j k + proj0 z j k i + proj0 z k i j
def cycleSum (f : Nat → Nat → Nat → Int) (i j k : Nat) : Int :=
  f i j k + f j k i + f k i j
-- Cubic (2275), both signs with the first two legs in cyclic order.
def field (a b : Nat) (f : Nat → Nat → Nat → Int) : Int :=
  s3 fun i => s3 fun j =>
    if tm a b i j == 0 then 0 else tm a b i j *
      (cycleSum f (nxt i) (prev i) (j+3) + cycleSum f (nxt j+3) (prev j+3) i)
-- Single contraction of the cubic at angular factor t_(ab), times kernel matrix (kd).
def single (a b k l : Nat) (x z : C) : Int :=
  field a b fun i j h => choices x fun u v =>
   if cv i u k l == 0 then 0 else cv i u k l * proj z v j h
-- Signed part of (2281) with factor 96 and with the minus sign from transfer to RHS.
def edge (l : Terms) (z : C) : Int :=
  4 * sumT l (fun k i j =>
    if k < 4 then single 0 2 k 1 (i,j) z - single 0 1 k 2 (i,j) z else 0)
-- Integral (2285) where one contraction is between quadratics.
-- The bracket leg at the shifted edge goes only to q, not v.
def fixedSingle (b d0 q v : Nat) (z : C) : Int :=
  field 0 b fun i j h =>
   if cv i q 0 d0 == 0 then 0 else cv i q 0 d0 * proj z v j h
def halfEdge (d0 b : Nat) (x y z : C) : Int :=
  choices x fun p q => choices y fun u v =>
    if cv p u 0 0 == 0 then 0 else cv p u 0 0 * fixedSingle b d0 q v z
-- Sixteen times (2286), written with the remaining zero contribution separated.
def kernel2 (d0 i p j u : Nat) : Int :=
  (s3 fun k => cv i p d0 k * cv j u k 0 - cv j u d0 k * cv i p k 0)
    + cv i p 0 0 * cv j u d0 0 - cv j u 0 0 * cv i p d0 0
def leg (d0 i p j u : Nat) (r : Int) : Int :=
  if sgn i == sgn p || sgn j == sgn u then 0 else
    if r == 0 then 0 else kernel2 d0 i p j u * r
def triangle (d0 b : Nat) (x y z : C) : Int :=
  field 0 b fun i j h =>
  choices x fun p q => choices y fun u v =>
    leg d0 i p j u (proj z q v h) + leg d0 i p h u (proj z q j v)
def sourceOp (x y z : C) (a5 : Terms) : Int :=
  edge a5 z + 48*(halfEdge 1 2 x y z - halfEdge 2 1 x y z) -
    36*(triangle 1 2 x y z - triangle 2 1 x y z)
def sourceDiv (a b : Nat) (y z : C) : Int := -48 * single a b 0 0 y z


def srow0 : Int := 72
theorem rhs0 : sourceOp (3, 6) (1, 2) (1, 1) a14x1 = srow0 := by decide +kernel
#print axioms rhs0
def srow1 : Int := 96
theorem rhs1 : sourceDiv 1 2 (1, 2) (3, 3) = srow1 := by decide +kernel
#print axioms rhs1
def srow2 : Int := 0
theorem rhs2 : sourceDiv 1 1 (2, 2) (2, 2) = srow2 := by decide +kernel
#print axioms rhs2
def srow3 : Int := -96
theorem rhs3 : sourceDiv 1 1 (2, 2) (3, 3) = srow3 := by decide +kernel
#print axioms rhs3
def srow4 : Int := -48
theorem rhs4 : sourceDiv 1 2 (1, 3) (2, 3) = srow4 := by decide +kernel
#print axioms rhs4
def srow5 : Int := 0
theorem rhs5 : sourceOp (1, 4) (1, 2) (3, 3) a3x1 = srow5 := by decide +kernel
#print axioms rhs5
def srow6 : Int := -48
theorem rhs6 : sourceDiv 1 1 (1, 2) (2, 1) = srow6 := by decide +kernel
#print axioms rhs6
def srow7 : Int := 96
theorem rhs7 : sourceDiv 1 1 (2, 2) (1, 1) = srow7 := by decide +kernel
#print axioms rhs7
def srow8 : Int := -144
theorem rhs8 : sourceOp (3, 6) (1, 1) (2, 1) a14x0 = srow8 := by decide +kernel
#print axioms rhs8
def srow9 : Int := 48
theorem rhs9 : sourceDiv 0 1 (1, 2) (3, 1) = srow9 := by decide +kernel
#print axioms rhs9
def srow10 : Int := 0
theorem rhs10 : sourceOp (1, 4) (3, 3) (1, 2) a3x11 = srow10 := by decide +kernel
#print axioms rhs10
def srow11 : Int := -288
theorem rhs11 : sourceOp (1, 4) (3, 3) (2, 1) a3x11 = srow11 := by decide +kernel
#print axioms rhs11
def srow12 : Int := 0
theorem rhs12 : sourceOp (1, 5) (3, 3) (1, 1) a4x11 = srow12 := by decide +kernel
#print axioms rhs12
def srow13 : Int := 0
theorem rhs13 : sourceOp (1, 4) (2, 2) (1, 2) a3x6 = srow13 := by decide +kernel
#print axioms rhs13
def srow14 : Int := -72
theorem rhs14 : sourceOp (1, 6) (1, 2) (3, 1) a5x1 = srow14 := by decide +kernel
#print axioms rhs14
def srow15 : Int := 0
theorem rhs15 : sourceOp (1, 5) (1, 3) (1, 3) a4x2 = srow15 := by decide +kernel
#print axioms rhs15
def srow16 : Int := 0
theorem rhs16 : sourceOp (1, 5) (1, 3) (3, 1) a4x2 = srow16 := by decide +kernel
#print axioms rhs16
def srow17 : Int := 0
theorem rhs17 : sourceOp (1, 5) (1, 2) (2, 1) a4x1 = srow17 := by decide +kernel
#print axioms rhs17
def srow18 : Int := 0
theorem rhs18 : sourceOp (1, 5) (1, 1) (3, 3) a4x0 = srow18 := by decide +kernel
#print axioms rhs18
def srow19 : Int := 144
theorem rhs19 : sourceOp (1, 5) (1, 2) (1, 2) a4x1 = srow19 := by decide +kernel
#print axioms rhs19
def srow20 : Int := 0
theorem rhs20 : sourceOp (1, 4) (1, 1) (1, 2) a3x0 = srow20 := by decide +kernel
#print axioms rhs20
def srow21 : Int := 0
theorem rhs21 : sourceOp (3, 4) (1, 2) (3, 1) a12x1 = srow21 := by decide +kernel
#print axioms rhs21
theorem pair : (-2272)*srow0 + (-390)*srow5 + (177)*srow8 + (1170)*srow9 + (-551)*srow10 + (166)*srow11 + (108)*srow12 + (1154)*srow13 + (-1950)*srow14 + (950)*srow15 + (-1914)*srow16 + (1067)*srow17 + (475)*srow19 + (-661)*srow20 + (-1170)*srow21 * 1 = 3510*8 := by decide +kernel
#print axioms pair
theorem projFactor : 2*6*(3510*8) = 3510*(96:Int) := by decide +kernel
#print axioms projFactor
theorem mom : (30*2*2*8=960 ∧ 30*2*4=240 ∧ 48*20=960 ∧ 8*30=240 ∧ 4*6=24 ∧ 2*12=24 ∧ 4*24=96 ∧ 48*24=96*12 ∧ 36*32=96*12 ∧ 48*2=96) := by decide +kernel
#print axioms mom

end R2456.CurrentSourceB
