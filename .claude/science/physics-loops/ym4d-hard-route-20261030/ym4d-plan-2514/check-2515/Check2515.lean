/-
Check 2515 (FINISH row 2515). The checker's own exact finite facts.
Core Lean 4.36.0 only. Proofs by plain `decide` or `omega`; no native_decide, no sorry.
Rationals are pairs (numerator : Int, denominator : Nat) compared by cross-multiplication.
Nothing analytic is checked here: integrations, limits and operator statements are by hand.
-/
namespace Check2515

/-! ## A. Rest projection under hypothesis V (denominators cleared) -/

/-- Three times the rest form s^-2 * {|tr Q|^2 rho0 + [tr(Q Q') - tr Q tr Q'/3] rho2},
evaluated for Q = I3, Q = diag(1,-1,0), and the polarizations (E11,E11), (E11,E22). -/
theorem rest_forms (r0 r2 : Int) :
    3*(3*3)*r0 + (3*3 - 3*3)*r2 = 27*r0 ∧
    3*(0*0)*r0 + (3*2 - 0*0)*r2 = 6*r2 ∧
    3*(1*1)*r0 + (3*1 - 1*1)*r2 = 3*r0 + 2*r2 ∧
    3*(1*1)*r0 + (3*0 - 1*1)*r2 = 3*r0 - r2 := by omega
#print axioms rest_forms

/-- With six times the rest covariances a = 3 r0 + 2 r2 (diagonal) and b = 3 r0 - r2
(off-diagonal) of the spatial diagonal stresses: 6 Z_D = 3a + 6b = 27 r0, 6 Z_X = 2(a - b)
= 6 r2, 6 K = b, and 18 K = 2 Z_D - 3 Z_X, i.e. K = Z_D/9 - Z_X/6. -/
theorem rest_projection (r0 r2 : Int) :
    3*(3*r0 + 2*r2) + 6*(3*r0 - r2) = 27*r0 ∧
    (3*r0 + 2*r2) + (3*r0 + 2*r2) - 2*(3*r0 - r2) = 6*r2 ∧
    18*(3*r0 - r2) = 2*(3*(3*r0 + 2*r2) + 6*(3*r0 - r2))
      - 3*((3*r0 + 2*r2) + (3*r0 + 2*r2) - 2*(3*r0 - r2)) := by omega
#print axioms rest_projection

/-- Z_X = (2/3 + 6c) Z_D - 6 (K + c Z_D), times 3, with w = c Z_D. -/
theorem shear_from_pair (zd zx k w : Int) (h : 18*k = 2*zd - 3*zx) :
    3*zx = 2*zd + 18*w - 18*(k + w) := by omega
#print axioms shear_from_pair

/-- Positivity of Z_X gives only the upper bound K <= Z_D/9. -/
theorem rest_upper_only (zd zx k : Int) (h : 18*k = 2*zd - 3*zx) (hx : 0 ≤ zx) :
    18*k ≤ 2*zd := by omega
#print axioms rest_upper_only

/-- PLAN 5.1 control matrix, entries times 18: diagonal 2d + 6x, off-diagonal 2d - 3x.
All-ones form = 18 d, first-difference form = 18 x. -/
theorem control_matrix (d x : Int) :
    3*(2*d + 6*x) + 6*(2*d - 3*x) = 18*d ∧
    (2*d + 6*x) + (2*d + 6*x) - 2*(2*d - 3*x) = 18*x := by omega
#print axioms control_matrix

/-! ## B. Free Maxwell face covariances at axis points -/

def faces : List (Nat × Nat) := [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]

/-- 4 pi^2 d_i d_j G at the unit point on axis mu, G(x) = 1/(4 pi^2 |x|^2). -/
def hess (mu i j : Nat) : Int :=
  (if i = j then -2 else 0) + (if i = mu ∧ j = mu then 8 else 0)

/-- 4 pi^2 <F_ab(e_mu) F_cd(0)> for F = dA, <A_i(x) A_j(y)> = delta_ij G(x-y), one color:
-delta_bd H_ac + delta_bc H_ad + delta_ad H_bc - delta_ac H_bd (derivatives at y carry a sign). -/
def faceCov (mu : Nat) (B C : Nat × Nat) : Int :=
  (if B.2 = C.2 then -(hess mu B.1 C.1) else 0) + (if B.2 = C.1 then hess mu B.1 C.2 else 0)
  + (if B.1 = C.2 then hess mu B.2 C.1 else 0) + (if B.1 = C.1 then -(hess mu B.2 C.2) else 0)

def inFace (mu : Nat) (B : Nat × Nat) : Bool := B.1 == mu || B.2 == mu

def sigma (mu : Nat) (B : Nat × Nat) : Int := if inFace mu B then -1 else 1

/-- The covariance is diagonal on increasingly ordered faces with entries sigma/pi^2. -/
theorem face_table : ∀ mu, mu < 4 → ∀ B, B ∈ faces → ∀ C, C ∈ faces →
    faceCov mu B C = (if B = C then 4 * sigma mu B else 0) := by decide
#print axioms face_table

/-- Two Wick pairings: <P(e_mu) P(0)> = 2 * d * sum_B sigma^2 / pi^4 = 12 d / pi^4. -/
theorem pp_two_contractions : ∀ mu, mu < 4 →
    2 * (faces.foldl (fun s B => s + sigma mu B * sigma mu B) 0) = 12 := by decide
#print axioms pp_two_contractions

def endpoints (B : Nat × Nat) : Int :=
  (List.range 4).foldl (fun s a => s + (if inFace a B then 1 else 0)) 0

/-- Four times the coefficient of f_B in N's stressValue mu mu = -(energy mu mu - trace/4),
energy mu mu = sum_l |F_mu l|^2 (coefficient [mu in B]), trace = sum_a energy a a. -/
def stress4 (mu : Nat) (B : Nat × Nat) : Int :=
  -(4 * (if inFace mu B then 1 else 0) - endpoints B)

/-- One contraction: (4/pi^2) sum_B sigma f_B = (8/pi^2) tau_mu with tau_mu = N's diagonal stress. -/
theorem one_contraction_is_stress : ∀ mu, mu < 4 → ∀ B, B ∈ faces →
    4 * sigma mu B = 8 * stress4 mu B / 4 ∧ 2 * stress4 mu B = 4 * sigma mu B := by decide
#print axioms one_contraction_is_stress

/-- Products of two different faces are odd under some axis flip. -/
theorem distinct_faces_flip_odd : ∀ B, B ∈ faces → ∀ C, C ∈ faces → B ≠ C →
    (List.range 4).any (fun a => inFace a B != inFace a C) = true := by decide
#print axioms distinct_faces_flip_odd

/-- On the time axis (index 3) electric faces are negative, magnetic faces positive. -/
theorem time_axis_signs : ∀ B, B ∈ faces → (sigma 3 B = -1 ↔ inFace 3 B = true) := by decide
#print axioms time_axis_signs

/-! ## C. Induced trace on two-forms: tr(L_A L_B) = 2 tr(AB) + tr A tr B in four dimensions -/

/-- <e_c ^ e_d, L_A (e_a ^ e_b)> for L_A(v ^ w) = Av ^ w + v ^ Aw, faces a<b, c<d. -/
def Lw (A : Nat → Nat → Int) (C B : Nat × Nat) : Int :=
  (if B.2 = C.2 then A C.1 B.1 else 0) - (if B.2 = C.1 then A C.2 B.1 else 0)
  + (if B.1 = C.1 then A C.2 B.2 else 0) - (if B.1 = C.2 then A C.1 B.2 else 0)

def unitM (i j : Nat) : Nat → Nat → Int := fun r s => if r = i ∧ s = j then 1 else 0

def trWedge (A B : Nat → Nat → Int) : Int :=
  faces.foldl (fun s F => faces.foldl (fun s' G => s' + Lw A G F * Lw B F G) s) 0

/-- On all pairs of matrix units, hence for all 4x4 matrices by bilinearity. -/
theorem induced_trace : ∀ i, i < 4 → ∀ j, j < 4 → ∀ k, k < 4 → ∀ l, l < 4 →
    trWedge (unitM i j) (unitM k l) =
      2 * (if j = k ∧ l = i then 1 else 0) + (if i = j then 1 else 0) * (if k = l then 1 else 0) := by
  decide
#print axioms induced_trace

/-- Axis normalization of C_T: X = sum_B c_B f_B, c_B = A_aa + A_bb, A = diag(-1,1,0,0);
2 sum_B c_B^2 sigma_mu B^2 = 8 = C_T-units times tr(A S A S) = 4 * 2 at every axis point. -/
def cA (B : Nat × Nat) : Int :=
  (if B.1 = 0 then -1 else if B.1 = 1 then 1 else 0) + (if B.2 = 0 then -1 else if B.2 = 1 then 1 else 0)
theorem shear_axis_normalization : ∀ mu, mu < 4 →
    2 * (faces.foldl (fun s B => s + cA B * cA B * (sigma mu B * sigma mu B)) 0) = 4 * 2 := by decide
#print axioms shear_axis_normalization

/-! ## D. Moments against R_y^-8 d^3y = n4^4 d(omega) on S^3, and the angular brackets -/

/-- (2a-1)!! -/
def oddFact : Nat → Nat
  | 0 => 1
  | a+1 => (2*a+1) * oddFact a

/-- prod_{k<m} (4 + 2k) -/
def risingEven : Nat → Nat
  | 0 => 1
  | m+1 => (4 + 2*m) * risingEven m

/-- Uniform S^3 moment E[n1^(2a1) n2^(2a2) n3^(2a3) n4^(2a4)] as (num, den). -/
def unif (a1 a2 a3 a4 : Nat) : Nat × Nat :=
  (oddFact a1 * oddFact a2 * oddFact a3 * oddFact a4, risingEven (a1+a2+a3+a4))

/-- Normalized moment for the weight n4^4 on S^3. -/
def wmom (a1 a2 a3 a4 : Nat) : Int × Nat :=
  let u := unif a1 a2 a3 (a4+2)
  let v := unif 0 0 0 2
  (((u.1 * v.2 : Nat) : Int), u.2 * v.1)

def qeq (p q : Int × Nat) : Bool := p.1 * (q.2 : Int) == q.1 * (p.2 : Int)
def qadd (p q : Int × Nat) : Int × Nat := (p.1 * (q.2 : Int) + q.1 * (p.2 : Int), p.2 * q.2)
def qsmul (c : Int) (p : Int × Nat) : Int × Nat := (c * p.1, p.2)

def wavg (terms : List (Int × Nat × Nat × Nat × Nat)) : Int × Nat :=
  terms.foldl (fun acc t => qadd acc (qsmul t.1 (wmom t.2.1 t.2.2.1 t.2.2.2.1 t.2.2.2.2))) (0, 1)

theorem weighted_moments :
    qeq (wmom 0 0 0 0) (1, 1) = true ∧ qeq (wmom 1 0 0 0) (1, 8) = true ∧
    qeq (wmom 2 0 0 0) (3, 80) = true ∧ qeq (wmom 1 1 0 0) (1, 80) = true ∧
    qeq (wmom 0 0 0 1) (5, 8) = true ∧ qeq (wmom 0 0 0 2) (7, 16) = true ∧
    qeq (wmom 1 0 0 1) (1, 16) = true := by decide
#print axioms weighted_moments

/-- Consistency with |n| = 1: second moments sum to 1, and E n1^2 = sum_j E n1^2 nj^2. -/
theorem sphere_consistency :
    qeq (wavg [(1,1,0,0,0), (1,0,1,0,0), (1,0,0,1,0), (1,0,0,0,1)]) (1, 1) = true ∧
    qeq (wavg [(1,2,0,0,0), (1,1,1,0,0), (1,1,0,1,0), (1,1,0,0,1)]) (wmom 1 0 0 0) = true := by decide
#print axioms sphere_consistency

/-- tr(A S A S) with A = diag(-1,1,0,0), S = 1 - 2 n n^T:
2 - 4(n1^2 + n2^2) + 4(n1^2 - n2^2)^2 averages to 6/5. -/
theorem shear_bracket :
    qeq (wavg [(2,0,0,0,0), (-4,1,0,0,0), (-4,0,1,0,0), (4,2,0,0,0), (-8,1,1,0,0), (4,0,2,0,0)])
      (6, 5) = true := by decide
#print axioms shear_bracket

/-- tr(A1 S A2 S) with A1 = diag(1,0,0,-1), A2 = diag(0,1,0,-1):
1 - 4 n4^2 + 4(n1^2 - n4^2)(n2^2 - n4^2) averages to -1/5 (direct, without the rest projection). -/
theorem crossed_bracket :
    qeq (wavg [(1,0,0,0,0), (-4,0,0,0,1), (4,1,1,0,0), (-4,1,0,0,1), (-4,0,1,0,1), (4,0,0,0,2)])
      (-1, 5) = true := by decide
#print axioms crossed_bracket

/-- Ratios in (13): (4 * 6/5)/3 = 8/5 for Z_X over l^2 Z_D; (4 * (-1/5))/3 = -4/15 for K over l^2 Z_D;
the rest projection gives the same: -(1/6)(8/5) = -4/15; and -1/5 = -(1/6)(6/5) at zero trace. -/
theorem short_distance_ratios :
    qeq (qsmul 4 (6, 5)) (qsmul 3 (8, 5)) = true ∧
    qeq (qsmul 4 (-1, 5)) (qsmul 3 (-4, 15)) = true ∧
    qeq (-8, 30) (-4, 15) = true ∧
    qeq (-6, 30) (-1, 5) = true := by decide
#print axioms short_distance_ratios

/-- Scope of the sign failure: K + c Z_D < 0 at leading order iff -4/5 + 3c/l^2 < 0 iff l^2 > 15c/4
(multiply by 5 l^2 > 0). -/
theorem sign_failure_threshold (c l2 : Int) (hl : 0 < l2) :
    (-4*l2 + 15*c < 0) ↔ (15*c < 4*l2) := by omega
#print axioms sign_failure_threshold

/-! ## E. Normalization constants (the transcendental factors cancel by hand) -/

/-- q(r) -> (pi^2/2)(8/pi^2)(1/4) = 1. -/
theorem q_normalization : (1 : Int) * 8 * 1 = 2 * 1 * 4 := by decide
#print axioms q_normalization

/-- D ~ -P/(2 l): (1/2)^2 * 12 = 3, and a(r)^2/(r^8 l^2) -> 12/3 = 4. -/
theorem anomaly_constants : (12 : Int) = 4 * 3 := by decide
#print axioms anomaly_constants

/-- int_0^inf rho^2 (1+rho^2)^-4 = (1/2) Gamma(3/2) Gamma(5/2)/Gamma(4) = pi/32: (1/2)(1/2)(3/4)/6 = 1/32;
I = (2 pi)^-3 * 4 pi * pi/32 = 1/(64 pi): 4/(8*32) = 1/64; and 4 pi * (pi/32) = pi^2/8 = |S^3| E[n4^4]/2. -/
theorem radial_constants :
    (1 : Int) * 1 * 3 * 32 = 2 * 2 * 4 * 6 ∧ (4 : Int) * 64 = 8 * 32 ∧ (4 : Int) * 8 = 32 * 1 := by decide
#print axioms radial_constants

end Check2515
