namespace R2456.CurrentJets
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
theorem qtest1 : qok (1, 2) q1 = true := by decide +kernel
#print axioms qtest1
theorem qtest11 : qok (3, 3) q11 = true := by decide +kernel
#print axioms qtest11
theorem qtest20 : qok (6, 6) q20 = true := by decide +kernel
#print axioms qtest20
theorem qtest0 : qok (1, 1) q0 = true := by decide +kernel
#print axioms qtest0
theorem qtest15 : qok (4, 4) q15 = true := by decide +kernel
#print axioms qtest15
theorem qtest2 : qok (1, 3) q2 = true := by decide +kernel
#print axioms qtest2
theorem qtest3 : qok (1, 4) q3 = true := by decide +kernel
#print axioms qtest3
theorem qtest14 : qok (3, 6) q14 = true := by decide +kernel
#print axioms qtest14
theorem qtest7 : qok (2, 3) q7 = true := by decide +kernel
#print axioms qtest7
theorem qtest8 : qok (2, 4) q8 = true := by decide +kernel
#print axioms qtest8
theorem qtest9 : qok (2, 5) q9 = true := by decide +kernel
#print axioms qtest9
theorem qtest4 : qok (1, 5) q4 = true := by decide +kernel
#print axioms qtest4
theorem qtest13 : qok (3, 5) q13 = true := by decide +kernel
#print axioms qtest13
theorem qtest5 : qok (1, 6) q5 = true := by decide +kernel
#print axioms qtest5
theorem qtest6 : qok (2, 2) q6 = true := by decide +kernel
#print axioms qtest6
theorem qtest12 : qok (3, 4) q12 = true := by decide +kernel
#print axioms qtest12
theorem atest1x11 : aok (1, 2) (3, 3) a1x11 = true := by decide +kernel
#print axioms atest1x11
theorem atest1x20 : aok (1, 2) (6, 6) a1x20 = true := by decide +kernel
#print axioms atest1x20
theorem atest0x1 : aok (1, 1) (1, 2) a0x1 = true := by decide +kernel
#print axioms atest0x1
theorem atest1x15 : aok (1, 2) (4, 4) a1x15 = true := by decide +kernel
#print axioms atest1x15
theorem atest1x2 : aok (1, 2) (1, 3) a1x2 = true := by decide +kernel
#print axioms atest1x2
theorem atest3x14 : aok (1, 4) (3, 6) a3x14 = true := by decide +kernel
#print axioms atest3x14
theorem atest11x20 : aok (3, 3) (6, 6) a11x20 = true := by decide +kernel
#print axioms atest11x20
theorem atest0x7 : aok (1, 1) (2, 3) a0x7 = true := by decide +kernel
#print axioms atest0x7
theorem atest3x8 : aok (1, 4) (2, 4) a3x8 = true := by decide +kernel
#print axioms atest3x8
theorem atest3x9 : aok (1, 4) (2, 5) a3x9 = true := by decide +kernel
#print axioms atest3x9
theorem atest4x13 : aok (1, 5) (3, 5) a4x13 = true := by decide +kernel
#print axioms atest4x13
theorem atest4x5 : aok (1, 5) (1, 6) a4x5 = true := by decide +kernel
#print axioms atest4x5
theorem atest14x1 : aok (3, 6) (1, 2) a14x1 = true := by decide +kernel
#print axioms atest14x1
theorem atest3x1 : aok (1, 4) (1, 2) a3x1 = true := by decide +kernel
#print axioms atest3x1
theorem atest14x0 : aok (3, 6) (1, 1) a14x0 = true := by decide +kernel
#print axioms atest14x0
theorem atest3x11 : aok (1, 4) (3, 3) a3x11 = true := by decide +kernel
#print axioms atest3x11
theorem atest4x11 : aok (1, 5) (3, 3) a4x11 = true := by decide +kernel
#print axioms atest4x11
theorem atest3x6 : aok (1, 4) (2, 2) a3x6 = true := by decide +kernel
#print axioms atest3x6
theorem atest5x1 : aok (1, 6) (1, 2) a5x1 = true := by decide +kernel
#print axioms atest5x1
theorem atest4x2 : aok (1, 5) (1, 3) a4x2 = true := by decide +kernel
#print axioms atest4x2
theorem atest4x1 : aok (1, 5) (1, 2) a4x1 = true := by decide +kernel
#print axioms atest4x1
theorem atest4x0 : aok (1, 5) (1, 1) a4x0 = true := by decide +kernel
#print axioms atest4x0
theorem atest3x0 : aok (1, 4) (1, 1) a3x0 = true := by decide +kernel
#print axioms atest3x0
theorem atest12x1 : aok (3, 4) (1, 2) a12x1 = true := by decide +kernel
#print axioms atest12x1

end R2456.CurrentJets
