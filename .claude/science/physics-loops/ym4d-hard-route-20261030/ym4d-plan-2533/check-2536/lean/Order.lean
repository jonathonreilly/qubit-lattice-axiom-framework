import Std

/- Check 2536. Order bookkeeping for PLAN §5.3-5.4. Algebra and arithmetic only; no graph is evaluated here. -/
namespace Order2536

def total : List Nat → Nat
  | [] => 0
  | a :: l => a + total l
def ranks : List Nat → Nat
  | [] => 0
  | a :: l => (2 + a) + ranks l
/-- Quadratic marks of interaction orders a_i have 2+a_i slots. -/
theorem ranks_eq (l : List Nat) : ranks l = 2*l.length + total l := by
  induction l with
  | nil => rfl
  | cons a l ih => simp only [ranks, total, List.length_cons, ih]; omega
#print axioms ranks_eq
/-- Any number of quadratic marks, b cubic (order 1) and c quartic (order 2) vertices, all slots paired: even order. -/
theorem parity (l : List Nat) (b c E : Nat) (closed : ranks l + 3*b + 4*c = 2*E) :
    (total l + b + 2*c) % 2 = 0 := by
  have := ranks_eq l; omega
#print axioms parity

variable {R : Type} [Lean.Grind.CommRing R]

/-- Field conversions (z_S^2, z_P^2, z_S z_P^2) leave U (V/F)^2 unchanged, cross-multiplied. -/
theorem conversionCancels (U V F zS zP : R) :
    (zS^2*U)*(zP^2*V)^2*F^2 = U*V^2*(zS*zP^2*F)^2 := by grind
#print axioms conversionCancels

/-- Second coefficient of Y = U (V/F)^2, with unit constant terms and no odd raw terms: Y F^2 = U V^2 at order two. -/
theorem second (u2 v2 f2 y2 : R) (h : y2 + 2*f2 = u2 + 2*v2) : y2 = u2 + 2*(v2 - f2) := by grind
#print axioms second

/-- Fourth order at two shapes with equal second coefficients: the difference is the raw difference of U. -/
theorem fourth (u2 uc u1 v2 v4 f2 f4 y2 yc y1 : R)
    (hc : yc + 2*f2*y2 + (f2^2 + 2*f4) = uc + 2*v2*u2 + (v2^2 + 2*v4))
    (h1 : y1 + 2*f2*y2 + (f2^2 + 2*f4) = u1 + 2*v2*u2 + (v2^2 + 2*v4)) : yc - y1 = uc - u1 := by grind
#print axioms fourth

/-- (12) by running the coupling instead: G' = G + beta G^2 + ..., beta = 2 b0 log c, G = g_r^2.
    The G-coefficient does not depend on c, the G^2-coefficient changes by eta*beta. -/
theorem running (G eta eta2 beta : R) :
    1 + eta*(G + beta*G^2) + eta2*(G + beta*G^2)^2
      = 1 + eta*G + (eta2 + eta*beta)*G^2 + G^3*(2*beta*eta2 + beta^2*eta2*G) := by grind
#print axioms running

/-- (10): second difference 2 a h^2 over (a h)^{3/2}, squared, is 4 h/a. -/
theorem growth (a h : R) : (2*a*h^2)^2*a = 4*h*(a*h)^3 := by grind
#print axioms growth

/-- (9): 1/(72)=2/144, 2/96=3/144, 1/(2 b0) = 48 pi^2/(22 C_A); so the prefactor is 48/(22*144) = 1/66. -/
theorem prefactor : (1:Rat)/72 = 2/144 ∧ (2:Rat)/96 = 3/144 ∧ (48:Rat)/(2*11)/144 = 1/66 := by decide +kernel
#print axioms prefactor

/-- If (and only if this number is right) the published relative correction -(20/9) g^2 C_A/(16 pi^2) is the Ward-normalized one:
    2U_2+3(V_2-F_2) = -20 D C_A/pi^6 and a = 10/33. Conversion arithmetic only. -/
theorem prediction : (20:Rat)/9/16*144 = 20 ∧ (20:Rat)/9/16*(48/22) = 10/33 ∧ (20:Rat)/66 = 10/33 := by decide +kernel
#print axioms prediction

/- Defining SU(2) in N's normalization: E = i sigma, metric -Re tr(XY)/2. Gaussian integers. -/
abbrev G := Int × Int
def ga (x y : G) : G := (x.1+y.1, x.2+y.2)
def gm (x y : G) : G := (x.1*y.1-x.2*y.2, x.1*y.2+x.2*y.1)
def gn (x : G) : G := (-x.1, -x.2)
abbrev M := G × G × G × G
def mm (A B : M) : M :=
  (ga (gm A.1 B.1) (gm A.2.1 B.2.2.1), ga (gm A.1 B.2.1) (gm A.2.1 B.2.2.2),
   ga (gm A.2.2.1 B.1) (gm A.2.2.2 B.2.2.1), ga (gm A.2.2.1 B.2.1) (gm A.2.2.2 B.2.2.2))
def sub (A B : M) : M := (ga A.1 (gn B.1), ga A.2.1 (gn B.2.1), ga A.2.2.1 (gn B.2.2.1), ga A.2.2.2 (gn B.2.2.2))
def negTr (A B : M) : Int := let C := mm A B; -(C.1.1 + C.2.2.2.1)
def E : Nat → M
  | 0 => ((0,0),(0,1),(0,1),(0,0))      -- i sigma_1
  | 1 => ((0,0),(1,0),(-1,0),(0,0))     -- i sigma_2
  | _ => ((0,1),(0,0),(0,0),(0,-1))     -- i sigma_3
def br (i j : Nat) : M := sub (mm (E i) (E j)) (mm (E j) (E i))
/-- orthonormal; sum of squared brackets = 24 = D C_A with D = 3, C_A = 8; b0 = 11*8/48 /pi^2 = 11/6 /pi^2; no f_aab. -/
theorem su2 :
    ((List.range 3).all fun i => (List.range 3).all fun j => negTr (E i) (E j) == if i = j then 2 else 0) = true ∧
    ((List.range 3).foldl (fun s i => (List.range 3).foldl (fun t j => t + negTr (br i j) (br i j)) s) 0) = 2*24 ∧
    (24:Int) = 3*8 ∧ (11:Rat)*8/48 = 11/6 := by
  decide +kernel
#print axioms su2

end Order2536
