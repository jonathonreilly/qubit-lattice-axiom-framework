import Std

/-!
Check 2519: independent kernel reconstruction of the finite computations that the
row 2518 return (plan-2514-T-astra63.md) uses.  Encoding is my own: integer 4x4
matrices on faces, scaled reflections S' = |x|^2 I - 2 x x^T, the double curl
read off from N/FreeFields.lean:58-75 (curvatureKernel), and the stress reading
from N/FreeFields.lean:90-95 (stressValue).  Only exact finite arithmetic is
checked here; every analytic step is a written argument in check.md.
-/

namespace Check2519

abbrev V4 := Fin 4 → Int
abbrev M4 := Fin 4 → Fin 4 → Int

def idx : List (Fin 4) := [0, 1, 2, 3]
/-- Increasingly ordered faces. -/
def faces : List (Fin 4 × Fin 4) := [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]

def kd (i j : Fin 4) : Int := if i = j then 1 else 0
def dot (x y : V4) : Int := x 0 * y 0 + x 1 * y 1 + x 2 * y 2 + x 3 * y 3
def vec (a b c d : Int) : V4 := fun i => [a, b, c, d].getD i.val 0
def sub (x y : V4) : V4 := fun i => x i - y i

/-- Scaled reflection |x|^2 (I - 2 n n^T), n = x/|x|. -/
def refl (x : V4) : M4 := fun i j => dot x x * kd i j - 2 * x i * x j
/-- 4 pi^2 |x|^6 times the Hessian of the Green function 1/(4 pi^2 |x|^2). -/
def hess (x : V4) : M4 := fun i j => -2 * dot x x * kd i j + 8 * x i * x j

/-- Second exterior power on faces. -/
def wedge2 (M : M4) (p q : Fin 4 × Fin 4) : Int :=
  M p.1 q.1 * M p.2 q.2 - M p.1 q.2 * M p.2 q.1

/-- N/FreeFields.lean curvatureKernel a b k l, with Hessian entries H:
delta_kb H_al - delta_lb H_ak - delta_ka H_bl + delta_la H_bk. -/
def dcurl (H : M4) (p q : Fin 4 × Fin 4) : Int :=
  kd q.1 p.2 * H p.1 q.2 - kd q.2 p.2 * H p.1 q.1 - kd q.1 p.1 * H p.2 q.2 + kd q.2 p.1 * H p.2 q.1

/-- 6x6 face matrices as functions, product and trace. -/
abbrev F6 := (Fin 4 × Fin 4) → (Fin 4 × Fin 4) → Int
def fmul (A B : F6) : F6 := fun p q => (faces.map fun r => A p r * B r q).sum
def ftr (A : F6) : Int := (faces.map fun p => A p p).sum
def feq (A B : F6) : Bool := faces.all fun p => faces.all fun q => A p q == B p q

/-- Hodge star on increasingly ordered faces: *(01)=(23), *(02)=-(13), *(03)=(12),
*(12)=(03), *(13)=-(02), *(23)=(01). -/
def hodgeTable : List ((Fin 4 × Fin 4) × (Fin 4 × Fin 4) × Int) :=
  [((0,1),(2,3),1), ((0,2),(1,3),-1), ((0,3),(1,2),1),
   ((1,2),(0,3),1), ((1,3),(0,2),-1), ((2,3),(0,1),1)]
def hodge : F6 := fun p q =>
  (hodgeTable.filter fun e => e.1 == p && e.2.1 == q).foldl (fun acc e => acc + e.2.2) 0

def samples : List V4 :=
  [vec 1 0 0 0, vec 0 0 0 1, vec 1 2 2 4, vec 3 (-1) 2 5, vec 2 7 (-3) 1, vec 0 1 1 1, vec 5 (-4) 0 2]

def triangles : List (V4 × V4 × V4) :=
  [(vec 0 0 0 0, vec 1 0 0 0, vec 0 0 0 1),
   (vec 0 0 0 0, vec 1 0 0 0, vec 2 0 0 0),        -- collinear
   (vec 0 0 0 0, vec 1 2 0 0, vec (-3) 1 4 2),
   (vec 1 1 1 1, vec 2 (-1) 3 0, vec (-2) 5 1 7),
   (vec 0 0 0 0, vec 0 0 0 1, vec 0 0 0 (-5))]    -- collinear through the spectator axis

/-- (1) Face covariance from the double curl is (4/|x|^2) wedge2 of the scaled
reflection, at axis and generic integer directions. -/
theorem doubleCurlIsWedgeReflection :
    (samples.all fun x => faces.all fun p => faces.all fun q =>
      dot x x * dcurl (hess x) p q == 4 * wedge2 (refl x) p q) = true := by decide +kernel
#print axioms doubleCurlIsWedgeReflection

/-- (2) At the axis e_k the face covariance is diagonal with sign 1 - 2[k in B]
(times 1/pi^2 after the 4 pi^2 and |x| factors). -/
theorem axisSigns :
    (idx.all fun k => faces.all fun p => faces.all fun q =>
      wedge2 (refl (fun i => kd i k)) p q ==
        (if p = q then 1 - 2 * (kd p.1 k + kd p.2 k) else 0)) = true := by decide +kernel
#print axioms axisSigns

/-- (3) Two contractions of P with P: tr (wedge2 S')^2 = 6 |x|^8 in every direction,
so <P P> = 2 dim g * 6 /(pi^4 |x|^8) = 12 dim g /(pi^4 |x|^8). -/
theorem twoContractionNorm :
    (samples.all fun x => ftr (fmul (wedge2 (refl x)) (wedge2 (refl x))) == 6 * (dot x x)^4) = true := by
  decide +kernel
#print axioms twoContractionNorm

/-- (4) Reflections reverse orientation: wedge2 of a scaled reflection anticommutes
with the Hodge star, in generic directions. -/
theorem reflectionAnticommutesHodge :
    (samples.all fun x => feq (fmul (wedge2 (refl x)) hodge)
      (fun p q => - fmul hodge (wedge2 (refl x)) p q)) = true := by decide +kernel
#print axioms reflectionAnticommutesHodge

/-- (5) Free three-P function: the cyclic Wick contraction is proportional to the
trace of the product of the three side reflections; it vanishes on generic and
collinear triangles. -/
theorem freeThreePVanishes :
    (triangles.all fun t =>
      let a := wedge2 (refl (sub t.1 t.2.1))
      let b := wedge2 (refl (sub t.2.1 t.2.2))
      let c := wedge2 (refl (sub t.2.2 t.1))
      ftr (fmul (fmul a b) c) == 0 && ftr (fmul (fmul a c) b) == 0) = true := by decide +kernel
#print axioms freeThreePVanishes

/-- Control on the encoding: a product of two reflections (orientation preserving)
generally has nonzero trace, so (5) is not an artefact of wedge2 vanishing. -/
theorem twoReflectionsNonzero :
    ftr (fmul (wedge2 (refl (vec 1 2 2 4))) (wedge2 (refl (vec 3 (-1) 2 5)))) ≠ 0 := by decide +kernel
#print axioms twoReflectionsNonzero

/-- Free stress reading of N/FreeFields.lean:90-95 on diagonal entries, as a linear
form in the six face squares f_B (coefficient vectors over Rat):
J_aa = -(sum_{B∋a} f_B - (1/4) * 2P) = P/2 - sum_{B∋a} f_B = tau_a. -/
def stressDiag (a : Fin 4) (B : Fin 4 × Fin 4) : Rat :=
  -(((kd B.1 a + kd B.2 a : Int) : Rat) - (1/4 : Rat) * 2)
def tau (a : Fin 4) (B : Fin 4 × Fin 4) : Rat :=
  (1/2 : Rat) - ((kd B.1 a + kd B.2 a : Int) : Rat)
/-- single contraction at separation e_k: 4 * sum_B sigma_kB f_B / pi^2, sigma = 1 - 2[k in B] -/
def singleContraction (k : Fin 4) (B : Fin 4 × Fin 4) : Rat :=
  4 * ((1 - 2 * (kd B.1 k + kd B.2 k) : Int) : Rat)

theorem stressIsTauAndSingleEdge :
    (idx.all fun a => faces.all fun B => stressDiag a B == tau a B) = true ∧
    (idx.all fun k => faces.all fun B => singleContraction k B == 8 * tau k B) = true ∧
    (faces.all fun B => (idx.map fun a => tau a B).sum == 0) = true := by decide +kernel
#print axioms stressIsTauAndSingleEdge

/-- Rest-frame contractions (integer-scaled by s): with Q_44 = k k^T / s and the
Minkowski trace test Q_D = -I at rest, the polarized rest form
s^2 { tr(Q1) tr(Q2) rho0 + (<Q1,Q2> - tr Q1 tr Q2 / 3) rho2 } gives
(D,D) = 9 s^2 rho0, (44,44) = |k|^4 (rho0 + 2/3 rho2), (44,D) = -3 s |k|^2 rho0.
Checked as coefficient pairs (rho0, rho2) for several integer k and s. -/
def restForm (trQ1 trQ2 hs s : Rat) : Rat × Rat :=
  (s^2 * trQ1 * trQ2, s^2 * (hs - trQ1 * trQ2 / 3))
def kvals : List (Int × Int × Int) := [(1,0,0), (1,2,2), (3,-4,12), (2,5,-7)]
theorem restContractions :
    (kvals.all fun k => [1, 2, 7, (1:Int)/1].all fun s0 =>
      let s : Rat := (s0 : Rat)
      let k2 : Rat := ((k.1^2 + k.2.1^2 + k.2.2^2 : Int) : Rat)
      -- (D,D): tr(-I) = -3, <-I,-I> = 3
      restForm (-3) (-3) 3 s == (9 * s^2, 0) &&
      -- (44,44): tr = k2/s, <Q,Q> = k2^2/s^2
      restForm (k2 / s) (k2 / s) (k2^2 / s^2) s == (k2^2, (2/3) * k2^2) &&
      -- (44,D): tr Q_D = -3, tr Q_44 = k2/s, <Q_D,Q_44> = -k2/s
      restForm (-3) (k2 / s) (-k2 / s) s == (-3 * s * k2, 0)) = true := by decide +kernel
#print axioms restContractions

/-- Free massless scalar falsifier: 4D radial Laplacian Delta r^p = p(p+2) r^(p-2);
trace -(dphi)^2 = -Box(phi^2)/2 on shell; <phi^2 phi^2> = 2 G^2 = 2 g0^2 r^-4;
C_D = (1/4) * 2 * (p(p+2) at -4) * (p(p+2) at -6) g0^2 r^-8 = 96 g0^2 r^-8.
Also Gamma(5)/2 = 12 (the factor in F(T)) and the unit-density value 24 t^-5. -/
def lap4 (p : Int) : Int := p * (p + 2)
theorem scalarAndGamma :
    lap4 (-4) = 8 ∧ lap4 (-6) = 24 ∧ (2 * lap4 (-4) * lap4 (-6) : Rat) / 4 = 96 ∧
    (4 * 3 * 2 * 1 : Nat) = 24 ∧ (24 : Rat) / 2 = 12 ∧
    -- 5D control: Green exponent p(p+3) = 0 at p = -3; covariance degrees
    (-3 : Int) * (-3 + 3) = 0 ∧ (-3 : Int) - 2 = -5 ∧ 2 * (-5 : Int) = -10 ∧
    (-10 : Int) + 4 = -6 ∧ (4 : Int) + (-6) = -2 ∧ (-10 : Int) + 3 = -7 := by decide +kernel
#print axioms scalarAndGamma

/-- Conservation of <J_ij(x) D(0)> = alpha n_i n_j + beta delta_ij in four dimensions:
div gives n_j (alpha' + 3 alpha / r + beta'); with a = alpha + beta (radial),
d = beta (tangential), a + 3 d = C. Coefficients of (a', d', a/r, d/r, C/r) in
r * [alpha' + 3 alpha/r + beta'] and after eliminating d = (C - a)/3:
r a' + 4 a - C = 0, i.e. (r^4 a)' = r^3 C. -/
theorem conservationCoefficients (ap dp a d c : Int) (htr : a + 3 * d = c) :
    -- r(alpha' + beta') + 3 alpha with alpha = a - d, beta = d, using r*a' := ap etc.
    (ap - dp + dp) + 3 * (a - d) = ap + 3 * (a - d) ∧
    3 * (ap + 3 * (a - d)) = 3 * ap + 12 * a - 3 * c := by omega
#print axioms conservationCoefficients

/-- Exact identities of section 7 with L = f + 2 B0, 9 T_perp = 3 f - 6 B0,
B0' = 4 B0 - f (all scaled to integers): L - 9 T_perp = 2 B0', P_par + 3 P_perp = 2 C,
and the integrand split (u+1) L - 9 u T_perp = u (L - 9 T_perp) + L. -/
theorem distribute (u X Y : Int) : (u + 1) * X - u * Y = u * (X - Y) + X := by
  rw [Int.add_mul, Int.one_mul, Int.mul_sub]; omega
#print axioms distribute

theorem sectionSevenIdentities (f b0 bp u c h : Int) (hb : bp = 4 * b0 - f) :
    (f + 2 * b0) - (3 * f - 6 * b0) = 2 * bp ∧
    (c + 2 * h) + (c - 2 * h) = 2 * c ∧
    (u + 1) * (f + 2 * b0) - u * (3 * f - 6 * b0) = u * ((f + 2 * b0) - (3 * f - 6 * b0)) + (f + 2 * b0) ∧
    -- P_i = C - 2 <J_ii D>: radial <J_44 D> = -h0 gives C + 2 h0; tangential (C + h0)/3 gives (C - 2h0)/3
    c - 2 * (-h) = c + 2 * h ∧ 3 * c - 2 * (c + h) = c - 2 * h := by
  exact ⟨by omega, by omega, distribute u _ _, by omega, by omega⟩
#print axioms sectionSevenIdentities

/-- Coefficients of f/u in (15), (24), (25) and the guide margins:
2/p for p = 20, 40, 8/5, 32. -/
theorem collarCoefficients :
    (2/20 : Rat) - 2/40 = 1/20 ∧ (2/40 : Rat) - 41 * (1/20) = -2 ∧
    (2/(8/5) : Rat) - 2/32 = 19/16 ∧ 2 * (2/32 : Rat) - 2/(8/5) = -9/8 ∧
    -(-9/8 : Rat) - 1 = 1/8 ∧ -(-2 : Rat) - 1 = 1 ∧
    -- on a constant tail f -> f*: B0 -> f*/4, L -> 3f*/2, T_perp -> f*/6
    (1 : Rat) + 2 * (1/4) = 3/2 ∧ ((1 : Rat) - 2 * (1/4)) / 3 = 1/6 ∧ 9 * (1/6 : Rat) = 3/2 := by
  decide +kernel
#print axioms collarCoefficients

/-- OPE power counting with input weight 8 (J and D) and the flux factor b^4:
remainder through cutoff D costs b^(D+1-8) * b^4; grade-j coefficient b^(j-8) * b^4.
Exponent margins with eps = 1/16 for (22)-(24) and (29). -/
theorem powerCounting :
    ((4 : Int) + 1 - 8 + 4 = 1) ∧ ((10 : Int) + 1 - 8 + 4 = 7) ∧ ((6 : Int) - 8 + 4 = 2) ∧
    ((5 : Int) - 8 + 4 = 1) ∧
    (3 - (8/5 : Rat) * (2 - 1/16) = -1/10) ∧ (8 - (8/5 : Rat) * (7 - 1/16) < -1/10) ∧
    (3 - (32 : Rat) * (2 - 1/16) < -1/10) ∧ (8 - (32 : Rat) * (7 - 1/16) < -1/10) ∧
    (3 - (2 : Rat) * (2 - 1/16) = -7/8) ∧ (8 - (2 : Rat) * (7 - 1/16) = -47/8) ∧
    (-(2 : Rat) * (1 - 1/16) = -15/8) ∧ ((5 : Int) % 2 = 1) := by decide +kernel
#print axioms powerCounting

/-- Lagrange weights at zero for three distinct nodes reproduce any quadratic's value at 0:
sum l_j = 1, sum l_j z_j = 0, sum l_j z_j^2 = 0, l_j = prod_{k != j} (-z_k)/(z_j - z_k).
Checked on rational node triples, including ratios near 1 : 1/sqrt 2 : 1/2 (p = 2, 4, 8). -/
def lag (z1 z2 z3 : Rat) : Rat × Rat × Rat :=
  ((z2 * z3) / ((z1 - z2) * (z1 - z3)), (z1 * z3) / ((z2 - z1) * (z2 - z3)),
   (z1 * z2) / ((z3 - z1) * (z3 - z2)))
def lagOK (z1 z2 z3 : Rat) : Bool :=
  let l := lag z1 z2 z3
  (l.1 + l.2.1 + l.2.2 == 1) && (l.1 * z1 + l.2.1 * z2 + l.2.2 * z3 == 0) &&
  (l.1 * z1^2 + l.2.1 * z2^2 + l.2.2 * z3^2 == 0)
theorem lagrangeAtZero :
    lagOK (1/2) (1/3) (1/5) = true ∧ lagOK 1 (707/1000) (1/2) = true ∧
    lagOK (7/10) (1/2) (7/20) = true ∧ lagOK 2 (-3) (11/7) = true := by decide +kernel
#print axioms lagrangeAtZero

/-- Signed permutations g e_a = eps_a e_(sigma a) as integer matrices, their action on
faces, and the dimension of the fixed space on symmetric bilinear forms in the six
face coordinates (one colour square), by the character formula
dim Fix Sym^2 = (1/|G|) sum_g (chi(g)^2 + chi(g^2))/2, chi = trace of wedge2. -/
def permList : List (List (Fin 4)) :=
  [[0,1,2,3],[0,1,3,2],[0,2,1,3],[0,2,3,1],[0,3,1,2],[0,3,2,1],
   [1,0,2,3],[1,0,3,2],[1,2,0,3],[1,2,3,0],[1,3,0,2],[1,3,2,0],
   [2,0,1,3],[2,0,3,1],[2,1,0,3],[2,1,3,0],[2,3,0,1],[2,3,1,0],
   [3,0,1,2],[3,0,2,1],[3,1,0,2],[3,1,2,0],[3,2,0,1],[3,2,1,0]]
def signList : List (List Int) :=
  [1, -1].flatMap fun a => [1, -1].flatMap fun b => [1, -1].flatMap fun c => [1, -1].map fun d => [a,b,c,d]
def gmat (sg : List (Fin 4)) (ep : List Int) : M4 :=
  fun i j => (ep.getD j.val 0) * kd i (sg.getD j.val 0)
def mmul (A B : M4) : M4 := fun i j => (idx.map fun l => A i l * B l j).sum
def mdet3sign (sg : List (Fin 4)) (ep : List Int) : Int :=
  -- sign of the permutation times product of signs, via the trace of wedge4 = det;
  -- computed directly as the determinant by Leibniz over permList
  (permList.map fun t =>
    let par : Int := (((List.range 4).flatMap fun a => (List.range 4).map fun b =>
        if a < b && (t.getD a 0).val > (t.getD b 0).val then (1:Int) else 0).sum)
    let sgn : Int := if par % 2 == 0 then 1 else -1
    sgn * (idx.map fun i => gmat sg ep (t.getD i.val 0) i).foldl (· * ·) 1).sum
def chi (M : M4) : Int := ftr (wedge2 M)
def fixSym2Sum (G : List M4) : Int := (G.map fun M => chi M ^ 2 + chi (mmul M M)).sum
def fullGroup : List M4 := permList.flatMap fun sg => signList.map fun ep => gmat sg ep
def rotGroup : List M4 := permList.flatMap fun sg => (signList.filter fun ep =>
    mdet3sign sg ep == 1).map fun ep => gmat sg ep
def stab (k : Fin 4) (flipK : Bool) : List M4 :=
  (permList.filter fun sg => sg.getD k.val 0 == k).flatMap fun sg =>
    (signList.filter fun ep => flipK || ep.getD k.val 0 == 1).map fun ep => gmat sg ep

/-- Full signed permutations (384 elements, reflections included): the fixed space on
symmetric forms in the face coordinates is one-dimensional (P); there is no fixed linear
form on faces.  Orientation-preserving subgroup (192): two-dimensional (P and the
Hodge pairing F F~), so the reflections are what remove the Pontryagin density.
Stabilizer of an axis k, with or without the flip of k: two-dimensional (P, tau_k). -/
theorem invariantDimensions :
    fullGroup.length = 384 ∧ fixSym2Sum fullGroup = 2 * 384 * 1 ∧
    (fullGroup.map chi).sum = 0 ∧
    rotGroup.length = 192 ∧ fixSym2Sum rotGroup = 2 * 192 * 2 ∧
    (idx.all fun k => (stab k true).length == 96 && fixSym2Sum (stab k true) == 2 * 96 * 2 &&
       (stab k false).length == 48 && fixSym2Sum (stab k false) == 2 * 48 * 2) = true := by
  decide +kernel
#print axioms invariantDimensions

end Check2519
