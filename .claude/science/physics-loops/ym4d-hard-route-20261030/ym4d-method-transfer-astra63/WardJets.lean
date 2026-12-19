namespace R2456.WardJets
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
def qleg (v i j : Nat) : Int :=
  sgn i*(d (sp i) 2*deriv v (mate i 1) j - d (sp i) 1*deriv v (mate i 2) j)
def contracted (c e : C) : Int :=
  choices c fun i j => choices e fun k l =>
     -(cv i k 0 0)*deriv 0 j l
def qok (v : Nat) (c : C) (l : Terms) : Bool :=
  brd l && sumT l grade5 == 36 * choices c (qleg v)
def aok (c e : C) (l : Terms) : Bool :=
  brd l && sumT l grade5 == 36 * contracted c e


def q0z0 : Terms := [(-12,0,1,2),(12,1,1,3),(12,2,2,3),(-6,3,1,1),(-6,3,2,2),(6,3,3,3)]
theorem jet0z0 : qok 0 (1, 1) q0z0 = true := by decide +kernel
#print axioms jet0z0
def q0z1 : Terms := [(6,0,1,1),(-6,0,2,2)]
theorem jet0z1 : qok 0 (1, 2) q0z1 = true := by decide +kernel
#print axioms jet0z1
def q0z2 : Terms := [(-6,0,2,3),(-3,1,1,1),(3,1,2,2),(3,1,3,3),(-6,2,1,2),(-6,3,1,3)]
theorem jet0z2 : qok 0 (1, 3) q0z2 = true := by decide +kernel
#print axioms jet0z2
def q0z3 : Terms := [(8,1,1,6),(8,1,3,4),(4,2,2,6),(4,2,3,5),(-10,3,1,4),(-2,3,2,5),(6,3,3,6),(-6,4,1,2)]
theorem jet0z3 : qok 0 (1, 4) q0z3 = true := by decide +kernel
#print axioms jet0z3
def q0z4 : Terms := [(6,0,3,6),(-4,1,2,6),(8,1,3,5),(8,2,1,6),(-4,2,3,4),(-10,3,1,5),(2,3,2,4),(3,4,1,1),(-3,4,2,2)]
theorem jet0z4 : qok 0 (1, 5) q0z4 = true := by decide +kernel
#print axioms jet0z4
def q0z5 : Terms := [(-6,0,3,5),(-6,1,1,4),(4,1,2,5),(8,1,3,6),(-6,2,1,5),(-4,2,2,4),(-8,3,1,6),(-6,3,3,4),(-3,4,2,3),(-3,5,1,1),(-3,5,2,2),(-3,5,3,3)]
theorem jet0z5 : qok 0 (1, 6) q0z5 = true := by decide +kernel
#print axioms jet0z5
def q0z6 : Terms := [(12,0,1,2),(12,1,1,3),(12,2,2,3),(-6,3,1,1),(-6,3,2,2),(6,3,3,3)]
theorem jet0z6 : qok 0 (2, 2) q0z6 = true := by decide +kernel
#print axioms jet0z6
def q0z7 : Terms := [(6,0,1,3),(-6,1,1,2),(3,2,1,1),(-3,2,2,2),(3,2,3,3),(-6,3,2,3)]
theorem jet0z7 : qok 0 (2, 3) q0z7 = true := by decide +kernel
#print axioms jet0z7
def q0z8 : Terms := [(-6,0,3,6),(8,1,2,6),(-4,1,3,5),(-4,2,1,6),(8,2,3,4),(2,3,1,5),(-10,3,2,4),(3,4,1,1),(-3,4,2,2)]
theorem jet0z8 : qok 0 (2, 4) q0z8 = true := by decide +kernel
#print axioms jet0z8
def q0z9 : Terms := [(4,1,1,6),(4,1,3,4),(8,2,2,6),(8,2,3,5),(-2,3,1,4),(-10,3,2,5),(6,3,3,6),(6,4,1,2)]
theorem jet0z9 : qok 0 (2, 5) q0z9 = true := by decide +kernel
#print axioms jet0z9
def q0z10 : Terms := [(6,0,3,4),(-4,1,1,5),(-6,1,2,4),(4,2,1,4),(-6,2,2,5),(8,2,3,6),(-8,3,2,6),(-6,3,3,5),(3,4,1,3),(-3,5,1,2),(-3,6,2,2),(-3,6,3,3)]
theorem jet0z10 : qok 0 (2, 6) q0z10 = true := by decide +kernel
#print axioms jet0z10
def q0z11 : Terms := []
theorem jet0z11 : qok 0 (3, 3) q0z11 = true := by decide +kernel
#print axioms jet0z11
def q0z12 : Terms := [(6,0,3,5),(-2,1,2,5),(2,1,3,6),(2,2,1,5),(-2,3,3,4),(-3,4,2,3),(3,5,1,1),(3,5,2,2),(3,5,3,3)]
theorem jet0z12 : qok 0 (3, 4) q0z12 = true := by decide +kernel
#print axioms jet0z12
def q0z13 : Terms := [(-6,0,3,4),(2,1,2,4),(-2,2,1,4),(2,2,3,6),(-2,3,3,5),(3,4,1,3),(3,5,1,2),(3,6,2,2),(3,6,3,3)]
theorem jet0z13 : qok 0 (3, 5) q0z13 = true := by decide +kernel
#print axioms jet0z13
def q0z14 : Terms := []
theorem jet0z14 : qok 0 (3, 6) q0z14 = true := by decide +kernel
#print axioms jet0z14
def q0z15 : Terms := [(12,0,4,5),(12,1,4,6),(12,2,5,6),(-6,3,4,4),(-6,3,5,5),(6,3,6,6)]
theorem jet0z15 : qok 0 (4, 4) q0z15 = true := by decide +kernel
#print axioms jet0z15
def q0z16 : Terms := [(-6,0,4,4),(6,0,5,5)]
theorem jet0z16 : qok 0 (4, 5) q0z16 = true := by decide +kernel
#print axioms jet0z16
def q0z17 : Terms := [(6,0,5,6),(-3,1,4,4),(3,1,5,5),(3,1,6,6),(-6,2,4,5),(-6,3,4,6)]
theorem jet0z17 : qok 0 (4, 6) q0z17 = true := by decide +kernel
#print axioms jet0z17
def q0z18 : Terms := [(-12,0,4,5),(12,1,4,6),(12,2,5,6),(-6,3,4,4),(-6,3,5,5),(6,3,6,6)]
theorem jet0z18 : qok 0 (5, 5) q0z18 = true := by decide +kernel
#print axioms jet0z18
def q0z19 : Terms := [(-6,0,4,6),(-6,1,4,5),(3,2,4,4),(-3,2,5,5),(3,2,6,6),(-6,3,5,6)]
theorem jet0z19 : qok 0 (5, 6) q0z19 = true := by decide +kernel
#print axioms jet0z19
def q0z20 : Terms := []
theorem jet0z20 : qok 0 (6, 6) q0z20 = true := by decide +kernel
#print axioms jet0z20
def q3z0 : Terms := [(6,0,1,1),(6,0,2,2),(-6,0,3,3),(12,1,2,3),(-12,2,1,3),(-12,3,1,2)]
theorem jet3z0 : qok 3 (1, 1) q3z0 = true := by decide +kernel
#print axioms jet3z0
def q3z1 : Terms := [(6,3,1,1),(-6,3,2,2)]
theorem jet3z1 : qok 3 (1, 2) q3z1 = true := by decide +kernel
#print axioms jet3z1
def q3z2 : Terms := [(6,0,1,3),(-6,1,1,2),(3,2,1,1),(-3,2,2,2),(-3,2,3,3),(-6,3,2,3)]
theorem jet3z2 : qok 3 (1, 3) q3z2 = true := by decide +kernel
#print axioms jet3z2
def q3z3 : Terms := [(-8,0,2,5),(-4,0,3,6),(6,1,2,6),(-6,1,3,5),(-2,2,1,6),(2,2,3,4),(10,3,1,5),(-10,3,2,4),(-6,5,2,3)]
theorem jet3z3 : qok 3 (1, 4) q3z3 = true := by decide +kernel
#print axioms jet3z3
def q3z4 : Terms := [(8,0,2,4),(2,1,1,6),(6,1,3,4),(6,2,2,6),(2,2,3,5),(-10,3,1,4),(-10,3,2,5),(4,3,3,6),(3,5,1,3),(-3,6,2,3)]
theorem jet3z4 : qok 3 (1, 5) q3z4 = true := by decide +kernel
#print axioms jet3z4
def q3z5 : Terms := [(2,0,3,4),(-2,1,1,5),(-4,1,2,4),(2,2,1,4),(-4,2,2,5),(-8,3,2,6),(-2,3,3,5),(3,4,1,3),(-3,6,3,3)]
theorem jet3z5 : qok 3 (1, 6) q3z5 = true := by decide +kernel
#print axioms jet3z5
def q3z6 : Terms := [(6,0,1,1),(6,0,2,2),(-6,0,3,3),(12,1,2,3),(-12,2,1,3),(12,3,1,2)]
theorem jet3z6 : qok 3 (2, 2) q3z6 = true := by decide +kernel
#print axioms jet3z6
def q3z7 : Terms := [(6,0,2,3),(3,1,1,1),(-3,1,2,2),(3,1,3,3),(6,2,1,2),(6,3,1,3)]
theorem jet3z7 : qok 3 (2, 3) q3z7 = true := by decide +kernel
#print axioms jet3z7
def q3z8 : Terms := [(8,0,2,4),(2,1,1,6),(6,1,3,4),(6,2,2,6),(2,2,3,5),(2,3,1,4),(2,3,2,5),(4,3,3,6),(3,5,1,3),(-3,6,2,3)]
theorem jet3z8 : qok 3 (2, 4) q3z8 = true := by decide +kernel
#print axioms jet3z8
def q3z9 : Terms := [(8,0,2,5),(4,0,3,6),(-6,1,2,6),(6,1,3,5),(2,2,1,6),(-2,2,3,4),(2,3,1,5),(-2,3,2,4),(6,5,2,3)]
theorem jet3z9 : qok 3 (2, 5) q3z9 = true := by decide +kernel
#print axioms jet3z9
def q3z10 : Terms := [(2,0,3,5),(4,1,1,4),(-2,1,2,5),(4,2,1,5),(2,2,2,4),(8,3,1,6),(2,3,3,4),(3,4,2,3),(3,5,3,3)]
theorem jet3z10 : qok 3 (2, 6) q3z10 = true := by decide +kernel
#print axioms jet3z10
def q3z11 : Terms := []
theorem jet3z11 : qok 3 (3, 3) q3z11 = true := by decide +kernel
#print axioms jet3z11
def q3z12 : Terms := [(2,0,3,4),(2,1,1,5),(2,2,2,5),(2,2,3,6),(6,3,3,5),(-3,4,1,3),(-3,6,3,3)]
theorem jet3z12 : qok 3 (3, 4) q3z12 = true := by decide +kernel
#print axioms jet3z12
def q3z13 : Terms := [(2,0,3,5),(-2,1,1,4),(-2,1,3,6),(-2,2,2,4),(-6,3,3,4),(-3,4,2,3),(3,5,3,3)]
theorem jet3z13 : qok 3 (3, 5) q3z13 = true := by decide +kernel
#print axioms jet3z13
def q3z14 : Terms := []
theorem jet3z14 : qok 3 (3, 6) q3z14 = true := by decide +kernel
#print axioms jet3z14
def q3z15 : Terms := [(6,0,4,4),(6,0,5,5),(-6,0,6,6),(-12,1,5,6),(12,2,4,6),(12,3,4,5)]
theorem jet3z15 : qok 3 (4, 4) q3z15 = true := by decide +kernel
#print axioms jet3z15
def q3z16 : Terms := [(-6,3,4,4),(6,3,5,5)]
theorem jet3z16 : qok 3 (4, 5) q3z16 = true := by decide +kernel
#print axioms jet3z16
def q3z17 : Terms := [(6,0,4,6),(6,1,4,5),(-3,2,4,4),(3,2,5,5),(3,2,6,6),(6,3,5,6)]
theorem jet3z17 : qok 3 (4, 6) q3z17 = true := by decide +kernel
#print axioms jet3z17
def q3z18 : Terms := [(6,0,4,4),(6,0,5,5),(-6,0,6,6),(-12,1,5,6),(12,2,4,6),(-12,3,4,5)]
theorem jet3z18 : qok 3 (5, 5) q3z18 = true := by decide +kernel
#print axioms jet3z18
def q3z19 : Terms := [(6,0,5,6),(-3,1,4,4),(3,1,5,5),(-3,1,6,6),(-6,2,4,5),(-6,3,4,6)]
theorem jet3z19 : qok 3 (5, 6) q3z19 = true := by decide +kernel
#print axioms jet3z19
def q3z20 : Terms := []
theorem jet3z20 : qok 3 (6, 6) q3z20 = true := by decide +kernel
#print axioms jet3z20

end R2456.WardJets
