/- Check2527.lean : kernel checks made for check 2527 (the one check of FINISH row 2526,
   text I of plan 2524).  Written by the checker, not by the author of the checked text.

   Scope: finite algebra only (coefficients, exponents, margins, signed permutations).
   Nothing here formalizes the Wightman, Wilson or asymptotic arguments.

   Method: plain `decide` on Nat, Int, Bool and List data, and explicit proof terms from
   core lemmas.  No Mathlib, no Std, no `omega`, no `decide +kernel`, no `native_decide`,
   no `sorry`, no `Rat`.  The formalization differs from the author's Soft.lean: exponents
   are produced by running the interpolation recursions, the boost is an explicit matrix of
   Laurent coefficients, and the component orderings are explicit signed permutation
   matrices. -/
namespace Check2527

/-! ## A. Null expansion, by coefficient vectors
For a symmetric form T on span(e0, ei), the coefficient triple of (T00, T0i, Tii) in
T(x e0 + y ei, x e0 + y ei) is (x^2, 2xy, y^2). -/
def quad (x y : Int) : List Int := [x*x, 2*x*y, y*y]
def vsub (u v : List Int) : List Int := List.zipWith (fun a b => a - b) u v

/-- T(n+,n+) - T(n-,n-) = 4 T0i for n± = e0 ± ei. -/
theorem nullCoeff : vsub (quad 1 1) (quad 1 (-1)) = [0, 4, 0] := by decide
#print axioms nullCoeff

/-! ## B. The boost, as Laurent coefficients in b
A Laurent polynomial c₋₁ b⁻¹ + c₀ + c₁ b is the triple (c₋₁, c₀, c₁).  A product is the
list of coefficients of b⁻², b⁻¹, b⁰, b¹, b².  Twice the boost is [[C, S], [S, C]] with
C = b + b⁻¹ and S = b - b⁻¹. -/
def lmul (p q : Int × Int × Int) : List Int :=
  [p.1*q.1, p.1*q.2.1 + p.2.1*q.1, p.1*q.2.2 + p.2.1*q.2.1 + p.2.2*q.1,
   p.2.1*q.2.2 + p.2.2*q.2.1, p.2.2*q.2.2]
def ladd (p q : Int × Int × Int) : Int × Int × Int := (p.1+q.1, p.2.1+q.2.1, p.2.2+q.2.2)
def lsub (p q : Int × Int × Int) : Int × Int × Int := (p.1-q.1, p.2.1-q.2.1, p.2.2-q.2.2)
def C : Int × Int × Int := (1, 0, 1)
def S : Int × Int × Int := (-1, 0, 1)
def absSum (l : List Int) : Nat := l.foldl (fun acc c => acc + c.natAbs) 0

/-- (2Λ) n₊ = 2b n₊ and (2Λ) n₋ = 2b⁻¹ n₋ : the null vectors are eigenvectors with
eigenvalues b and b⁻¹.  det(2Λ) = C² - S² = 4, so det Λ = 1 and Λ preserves the form
diag(1,-1); the off-diagonal entry CS - SC of (2Λ)ᵀ η (2Λ) is zero. -/
theorem boostEigen :
    ladd C S = (0, 0, 2) ∧ lsub C S = (2, 0, 0) ∧ lsub S C = (-2, 0, 0) ∧
    vsub (lmul C C) (lmul S S) = [0, 0, 4, 0, 0] ∧
    vsub (lmul C S) (lmul S C) = [0, 0, 0, 0, 0] := by decide
#print axioms boostEigen

/-- A boosted null label gains exactly b²: (2b)(2b) = 4 b².  Every entry of
(2Λ)⊗(2Λ) is one of C², CS, S², with absolute coefficient sum at most 4 and lowest
power b⁻²; so every entry of Λ⊗Λ is at most b⁻² in absolute value for 0 < b ≤ 1. -/
theorem boostLabels :
    lmul (0, 0, 2) (0, 0, 2) = [0, 0, 0, 0, 4] ∧
    lmul C C = [1, 0, 2, 0, 1] ∧ lmul C S = [-1, 0, 0, 0, 1] ∧ lmul S S = [1, 0, -2, 0, 1] ∧
    absSum (lmul C C) ≤ 4 ∧ absSum (lmul C S) ≤ 4 ∧ absSum (lmul S S) ≤ 4 := by decide
#print axioms boostLabels

/-! ## C. Interpolation exponents, by running the recursions
`halve m0 k top` is 2^k times the exponent reached after k uses of m_j² ≤ m_0 m_{2j},
starting from the exponent `top` of the top moment, when m_0 carries exponent `m0`.
`m0pow l` is the power of m_0 in m_1^(2^l) ≤ m_0^(m0pow l) m_(2^l), built upward. -/
def halve (m0 : Int) : Nat → Int → Int
  | 0, top => top
  | k+1, top => halve m0 k top + 2^k * m0
def m0pow : Nat → Nat
  | 0 => 0
  | l+1 => 2 * m0pow l + 1

/-- The two recursions agree: after l halvings the m_0 share is 2^l - 1. -/
theorem recursionsAgree :
    (List.range 11).all (fun l =>
      m0pow l + 1 == 2^l && halve 1 l 0 == ((m0pow l : Nat) : Int)) = true := by decide
#print axioms recursionsAgree

/-- Bound (1) of the checked text.  N = 2^l, l = 2..10.  Top moment squared: 2N middle
letters at b³ and two end letters at b⁻¹, so m_N carries b^(3N-1).  With m_0 = w, the bra
w, w = b⁵ v and division by b¹⁵, N times the exponents are -(2N+6) for b and 2N-1 for v:
that is b^(-2-6θ) v^(2-θ), θ = 1/N. -/
theorem boundOneExponents :
    (List.range 11).all (fun l =>
      let N : Int := 2^l
      (2*N*3 + 2*(-1) == 2*(3*N - 1)) &&
      (halve 0 l (3*N - 1) + 5 * halve 1 l 0 + 5*N - 15*N == -(2*N + 6)) &&
      (halve 1 l 0 + N == 2*N - 1)) = true := by decide
#print axioms boundOneExponents

/-- The plan's bound (5.3), by the same recursion: m_N carries b^(N+1); N times the b
exponent is -(4N+4), that is b^(-4-4θ).  The gain of (1) over it is b^(2-2θ). -/
theorem gainOverPlan :
    (List.range 11).all (fun l =>
      let N : Int := 2^l
      (halve 0 l (N + 1) + 5 * halve 1 l 0 + 5*N - 15*N == -(4*N + 4)) &&
      (-(2*N + 6) - (-(4*N + 4)) == 2*N - 2)) = true := by decide
#print axioms gainOverPlan

/-- Bound (10): letters divided by b⁵.  The normalized top moment carries
b^(3N-1-5N-5) = b^(-(2N+6)) and v⁰; m_0 carries v.  N times the exponents of
the result are -(2N+6) for b and N-1 for v: b^(-2-6θ) v^(1-θ).  Bound (18): dividing
v² by that gives N times the exponents 2N+6 for b and N+1 for v. -/
theorem boundTenExponents :
    (List.range 11).all (fun l =>
      let N : Int := 2^l
      (3*N - 1 - 5*N - 5 == -(2*N + 6)) &&
      (halve 0 l (-(2*N + 6)) == -(2*N + 6)) && (halve 1 l 0 == N - 1) &&
      (2*N - (N - 1) == N + 1)) = true := by decide
#print axioms boundTenExponents

/-- The l = 2 case written out: m_1⁴ ≤ m_0³ m_4, m_4 ~ b¹¹; four times the exponents of
m_1 are 26 for b and 3 for v (b^(13/2) v^(3/4)); of the final bound, -14 and 7
(b^(-7/2) v^(7/4)). -/
theorem levelTwo :
    m0pow 2 = 3 ∧ (8*3 + 2*(-1) : Int) = 2*11 ∧
    (3*5 + 11 : Int) = 26 ∧ (26 + 4*5 - 4*15 : Int) = -14 ∧ (3 + 4 : Int) = 7 ∧
    halve 0 2 11 + 5 * halve 1 2 0 + 5*4 - 15*4 = -14 := by decide
#print axioms levelTwo

/-! ## D. Summation thresholds -/

/-- Cauchy–Schwarz over Z⁴ after Hölder needs 6(1-θ) > 4, that is 6(N-1) > 4N.
For N = 2^l this holds exactly when l ≥ 2 (checked for l = 0..10). -/
theorem holderThreshold :
    (List.range 11).all (fun l => decide (4 * 2^l < 6 * (2^l - 1)) == decide (2 ≤ l)) = true := by
  decide
#print axioms holderThreshold

/-- Orders: (1+|x|²)⁻³ is integrable in dimension 4 (6 > 4) and order 2 is not enough
(4 > 4 fails); the Z⁸ coefficient sum needs order 5 (10 > 8) and order 4 fails. -/
theorem sobolevOrders :
    4 < 2*3 ∧ ¬ (4 < 2*2) ∧ 8 < 2*5 ∧ ¬ (8 < 2*4) := by decide
#print axioms sobolevOrders

/-- Collar pieces at order M = 3.  A derivative of total order a ≤ 3 with r of the
derivatives on the cutoff costs 2^(j r); Taylor at the face pays 2^(-j (3 - (a - r))).
The net power of 2^j is r - (3 - (a - r)) = a - 3 ≤ 0.  With one more Taylor order it is
at most -1. -/
theorem collarTaylor :
    (List.range 4).all (fun a => (List.range (a+1)).all (fun r =>
      decide ((r : Int) - (3 - ((a : Int) - r)) ≤ 0) &&
      decide ((r : Int) - (4 - ((a : Int) - r)) ≤ -1))) = true := by decide
#print axioms collarTaylor

/-! ## E. Windows and margins of the charge estimate (4) and of the products (25) -/

/-- Bra edge 1 + 1/s plus transfer (n+2)/s is 1 + (n+3)/s, in units of 1/s. -/
theorem windowEq (s n : Nat) : s + 1 + (n + 2) = s + (n + 3) :=
  (Nat.add_assoc s 1 (n + 2)).trans (congrArg (fun k => s + k) (Nat.add_comm 1 (n + 2)))
#print axioms windowEq

/-- The ket edge 1 + (n+3)/s is strictly inside the box 1 + (n+4)/s. -/
theorem windowLt (s n : Nat) : s + (n + 3) < s + (n + 4) :=
  Nat.add_lt_add_left (Nat.lt_succ_self (n + 3)) s
#print axioms windowLt

/-- The rescaling factor t_n = 1 + (n+4)/s is at most n + 5 for s ≥ 1. -/
theorem rescaleBound (s n : Nat) (hs : 1 ≤ s) : s + (n + 4) ≤ s * (n + 5) :=
  calc s + (n + 4) ≤ s + s * (n + 4) := Nat.add_le_add_left (Nat.le_mul_of_pos_left (n + 4) hs) s
    _ = s * (n + 4) + s := Nat.add_comm _ _
    _ = s * (n + 5) := (Nat.mul_succ s (n + 4)).symm
#print axioms rescaleBound

/-- Quarter reserve, in units of 1/(4s): the ket edge 1 + (n+3+3/4)/s is one unit inside
the box edge 1 + (n+4)/s. -/
theorem quarterReserve (s n : Nat) : 4 * (s + (n + 4)) = 4 * (s + (n + 3)) + 3 + 1 :=
  Nat.mul_succ 4 (s + (n + 3))
#print axioms quarterReserve

/-- If u_n = b(1 + (n+4)/s) exceeds a and b ≤ 3a/4, then 3(n+4) > s.
Here k stands for n + 4 and the hypothesis is 4 s < 3 (s + k). -/
theorem singleReadingIndex (s k : Nat) (h : 4 * s < 3 * (s + k)) : s < 3 * k := by
  rw [Nat.mul_add, show 4 * s = 3 * s + s from Nat.succ_mul 3 s] at h
  exact Nat.lt_of_add_lt_add_left h
#print axioms singleReadingIndex

/-- Middle plateau: exterior energies x, y in [0, t - 2d] have |x - y| < t - d. -/
theorem plateauMargin (x y t d : Int) (hd : 0 < d) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (hxt : x ≤ t - 2*d) (hyt : y ≤ t - 2*d) :
    x - y < t - d ∧ y - x < t - d := by
  have h2 : t - 2*d < t - d := by
    apply Int.sub_lt_sub_left
    rw [Int.two_mul]
    exact Int.lt_add_of_pos_right d hd
  exact ⟨Int.lt_of_le_of_lt (Int.le_trans (Int.sub_le_self x hy) hxt) h2,
         Int.lt_of_le_of_lt (Int.le_trans (Int.sub_le_self y hx) hyt) h2⟩
#print axioms plateauMargin

/-- Euclidean time bookkeeping of the realization, in units of 1/(2b): B times lie in
(2,4), X and Y times in (6,8), the weight is 5.  The growth 4 is below the weight 5, the
shifted exponents (6-5, 8-5) are positive, and B is earlier than Y. -/
theorem timeBookkeeping :
    (4 : Nat) < 5 ∧ 5 < 6 ∧ 6 - 5 = 1 ∧ 8 - 5 = 3 ∧ (4 : Nat) < 6 := by decide
#print axioms timeBookkeeping

/-! ## F. Thresholds of the consumers -/

/-- 5 + M < 2 (5 + M): the consumer needs a smaller exponent than text I asks. -/
theorem consumerWeaker (M : Nat) : 5 + M < 2 * (5 + M) := by
  rw [Nat.two_mul]
  exact Nat.lt_add_of_pos_right (Nat.add_pos_left (by decide) M)
#print axioms consumerWeaker

/-- The stated numbers: m = 5 + M is 8 at M = 3 and 10 at M = 5; text I at M = 5 needs
λ > 20.  The charge costs s⁵ from two spatial powers and the three-volume.  On [a/2, a]
the reading is at most 2⁵ v(a); (3/4)·2 = 3/2 as 3·2·2 = 3·4; a hole at a/2
gives the gap a/16 as 2·8 = 16.  Good-set costs in halves of a power of v:
4 - 2·1 = 2 (v) and 1 + 2 + 2 = 5 (v^(5/2)). -/
theorem statedNumbers :
    5 + 3 = 8 ∧ 5 + 5 = 10 ∧ 2 * (5 + 5) = 20 ∧ 2 + 3 = 5 ∧ 2^5 = 32 ∧
    3 * 2 * 2 = 3 * 4 ∧ 2 * 8 = 16 ∧ 4 - 2*1 = 2 ∧ 1 + 2 + 2 = 5 := by decide
#print axioms statedNumbers

/-! ## G. The two-copy identity
(tp - qr - rq + pt) is bilinear in (p,q) and (r,t).  Two bilinear forms are equal when
they agree on the four basis pairs; the general identity is also proved as a term. -/
def twoCopy (p q r t : Int) : Int := t*p - q*r - r*q + p*t
def twiceDet (p q r t : Int) : Int := 2*(p*t - q*r)

theorem replicaBasis :
    twoCopy 1 0 1 0 = twiceDet 1 0 1 0 ∧ twoCopy 1 0 0 1 = twiceDet 1 0 0 1 ∧
    twoCopy 0 1 1 0 = twiceDet 0 1 1 0 ∧ twoCopy 0 1 0 1 = twiceDet 0 1 0 1 := by decide
#print axioms replicaBasis

theorem replicaGeneral (p q r t : Int) : t*p - q*r - r*q + p*t = 2*(p*t - q*r) := by
  rw [Int.mul_comm t p, Int.mul_comm r q, Int.two_mul]
  simp only [Int.sub_eq_add_neg, Int.add_assoc, Int.add_comm, Int.add_left_comm]
#print axioms replicaGeneral

/-- The exact expansion (19): (G - B g) - (g z₁ - B g) = G - z₁ g after clearing D,
checked on the monomials: with x = E(B) g the two x terms cancel. -/
theorem covarianceExpansion (G x y : Int) : (G - x) - (y - x) = G - y := by
  have h : G - x = (G - y) + (y - x) := (Int.sub_add_sub_cancel G y x).symm
  rw [h, Int.add_sub_cancel]
#print axioms covarianceExpansion

/-! ## H. The staple change on the defining SU(2) law
Unit quaternions (a0,a1,a2,a3); identity (1,0,0,0); diag(i,-i) is (0,0,0,1).
Complex multiplication on pairs checks |5 + i|² = 26. -/
def gmul (z w : Int × Int) : Int × Int := (z.1*w.1 - z.2*w.2, z.1*w.2 + z.2*w.1)
def qsum (n : Int) (u v : List Int) : List Int := List.zipWith (fun a b => n*a + b) u v

/-- Six plaquettes on a link in dimension 4.  Staple sums 6·1 and 5·1 + diag(i,-i) are
(6,0,0,0) and (5,0,0,1); they are not parallel (the minor 6·1 - 0·5 is not zero);
(5+i)(5-i) = 26 and 5² < 26, so the second maximizer has normalized trace 5/√26 < 1. -/
theorem stapleChange :
    2 * (4 - 1) = 6 ∧
    qsum 6 [1,0,0,0] [0,0,0,0] = [6,0,0,0] ∧ qsum 5 [1,0,0,0] [0,0,0,1] = [5,0,0,1] ∧
    (6*1 - 0*5 : Int) ≠ 0 ∧ gmul (5, 1) (5, -1) = (26, 0) ∧ (5*5 : Int) < 26 := by decide
#print axioms stapleChange

/-! ## I. Dimensions
In dimension D a radiative curl has dimension D + 1.  With the four-dimensional
normalization, v ~ b^(D+1-5) and B ~ b^(3(D+1)-15). -/
def vPow (D : Int) : Int := (D + 1) - 5
def bPow (D : Int) : Int := 3*(D + 1) - 15

/-- D = 4: v and B are constant and the charge ∫ d³X P₀ W is dimensionless (5-3-2 = 0).
D = 5 in the wrong units: v ~ b, B ~ b³, B/v² ~ b. -/
theorem dimensions :
    vPow 4 = 0 ∧ bPow 4 = 0 ∧ (5 - 3 - 2 : Int) = 0 ∧
    vPow 5 = 1 ∧ bPow 5 = 3 ∧ bPow 5 - 2 * vPow 5 = 1 := by decide
#print axioms dimensions

/-! ## J. Orderings of the three curl components, by signed permutation matrices
W_ij = ε_ijk ω_k: 23 ↦ ω₁, 12 ↦ ω₃, 13 ↦ -ω₂.  An ordered triple is the 3×3 matrix whose
rows are its three linear forms in (ω₁, ω₂, ω₃).  For the base triple T0 = (23,12,13) and
another ordering T, the matrix R = ε T0ᵀ T with ε = det T0 · det T is a proper rotation
(a signed permutation of determinant 1) and T0 R = ε T. -/
abbrev Mat := List (List Int)
def f23 : List Int := [1, 0, 0]
def f12 : List Int := [0, 0, 1]
def f13 : List Int := [0, -1, 0]
def nth : List Int → Nat → Int
  | [], _ => 0
  | a :: _, 0 => a
  | _ :: as, k+1 => nth as k
def row : Mat → Nat → List Int
  | [], _ => []
  | r :: _, 0 => r
  | _ :: rs, k+1 => row rs k
def entry (m : Mat) (i j : Nat) : Int := nth (row m i) j
def mmul (a b : Mat) : Mat :=
  (List.range 3).map (fun i => (List.range 3).map (fun j =>
    entry a i 0 * entry b 0 j + entry a i 1 * entry b 1 j + entry a i 2 * entry b 2 j))
def transp (a : Mat) : Mat :=
  (List.range 3).map (fun i => (List.range 3).map (fun j => entry a j i))
def smul (e : Int) (a : Mat) : Mat := a.map (fun row => row.map (fun x => e * x))
def det3 (a : Mat) : Int :=
  entry a 0 0 * (entry a 1 1 * entry a 2 2 - entry a 1 2 * entry a 2 1)
  - entry a 0 1 * (entry a 1 0 * entry a 2 2 - entry a 1 2 * entry a 2 0)
  + entry a 0 2 * (entry a 1 0 * entry a 2 1 - entry a 1 1 * entry a 2 0)
def ident : Mat := [[1,0,0],[0,1,0],[0,0,1]]
def T0 : Mat := [f23, f12, f13]
def rot (t : Mat) : Mat := smul (det3 T0 * det3 t) (mmul (transp T0) t)
/-- For the ordering t: R is orthogonal with determinant 1, and T0 R = ε t with
ε = det T0 · det t equal to the expected sign `e`. -/
def reaches (t : Mat) (e : Int) : Bool :=
  det3 T0 * det3 t == e && det3 (rot t) == 1 &&
  mmul (rot t) (transp (rot t)) == ident && mmul T0 (rot t) == smul e t

/-- All six orderings reach ± the base triple by a proper rotation.  The sign is +1 for
the cyclic orderings and -1 for the transpositions.  In particular the reversed triple
(13,12,23) is -1 times the base triple, which gives conj⟨dF,φ⟩ = -⟨dF,φ^op⟩ for real
rotation-invariant φ, and the second charge ordering (23,13,12) is -1 times it. -/
theorem orderings :
    det3 T0 = 1 ∧
    reaches [f23, f12, f13] 1 = true ∧ reaches [f12, f13, f23] 1 = true ∧
    reaches [f13, f23, f12] 1 = true ∧ reaches [f23, f13, f12] (-1) = true ∧
    reaches [f13, f12, f23] (-1) = true ∧ reaches [f12, f23, f13] (-1) = true := by decide
#print axioms orderings

end Check2527
