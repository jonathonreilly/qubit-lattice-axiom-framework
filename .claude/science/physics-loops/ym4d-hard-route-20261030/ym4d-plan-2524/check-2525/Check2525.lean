import Std

/- Check 2525: the checker's own kernel computations for the finite facts its verdicts use.
   Author of this file: Claude Opus 5.5 (the checker). No QFT content is checked here:
   only the exact arithmetic, the signed-permutation algebra and linear bookkeeping.
   Every theorem is followed by #print axioms. -/
namespace Check2525

/-! ## 1. Proper signed permutations and their action on curl components

A 3x3 integer matrix in row-major order. A curl component W_ab is the 2-form e_a ∧ e_b,
represented by the antisymmetric matrix E_ab - E_ba; a linear map R acts by A ↦ R A Rᵀ.
This is a different data path from the author's blade-digit encoding in Window.lean. -/

structure M3 where
  a11 : Int
  a12 : Int
  a13 : Int
  a21 : Int
  a22 : Int
  a23 : Int
  a31 : Int
  a32 : Int
  a33 : Int
deriving DecidableEq, Repr

def M3.mul (A B : M3) : M3 :=
  ⟨A.a11*B.a11 + A.a12*B.a21 + A.a13*B.a31,
   A.a11*B.a12 + A.a12*B.a22 + A.a13*B.a32,
   A.a11*B.a13 + A.a12*B.a23 + A.a13*B.a33,
   A.a21*B.a11 + A.a22*B.a21 + A.a23*B.a31,
   A.a21*B.a12 + A.a22*B.a22 + A.a23*B.a32,
   A.a21*B.a13 + A.a22*B.a23 + A.a23*B.a33,
   A.a31*B.a11 + A.a32*B.a21 + A.a33*B.a31,
   A.a31*B.a12 + A.a32*B.a22 + A.a33*B.a32,
   A.a31*B.a13 + A.a32*B.a23 + A.a33*B.a33⟩

def M3.tr (A : M3) : M3 := ⟨A.a11, A.a21, A.a31, A.a12, A.a22, A.a32, A.a13, A.a23, A.a33⟩

def M3.neg (A : M3) : M3 :=
  ⟨-A.a11, -A.a12, -A.a13, -A.a21, -A.a22, -A.a23, -A.a31, -A.a32, -A.a33⟩

def M3.det (A : M3) : Int :=
  A.a11*(A.a22*A.a33 - A.a23*A.a32) - A.a12*(A.a21*A.a33 - A.a23*A.a31)
    + A.a13*(A.a21*A.a32 - A.a22*A.a31)

def one : M3 := ⟨1,0,0, 0,1,0, 0,0,1⟩

/-- act R A = R A Rᵀ -/
def act (R A : M3) : M3 := (R.mul A).mul R.tr

/-- Curl components as 2-forms. -/
def B12 : M3 := ⟨0,1,0, -1,0,0, 0,0,0⟩
def B13 : M3 := ⟨0,0,1, 0,0,0, -1,0,0⟩
def B23 : M3 := ⟨0,0,0, 0,0,1, 0,-1,0⟩

/-- e1 ↦ e2, e2 ↦ e1, e3 ↦ -e3 (columns are images). PLAN §5.10 "interchanging 1 and 2
while reversing 3". -/
def s12 : M3 := ⟨0,1,0, 1,0,0, 0,0,-1⟩
/-- e1 ↦ -e1, e2 ↦ e3, e3 ↦ e2. PLAN §5.10 "interchanging 2 and 3 while reversing 1". -/
def s23 : M3 := ⟨-1,0,0, 0,0,1, 0,1,0⟩

theorem signedPermsProper :
    s12.det = 1 ∧ s23.det = 1 ∧ s12.mul s12.tr = one ∧ s23.mul s23.tr = one := by
  decide +kernel
#print axioms signedPermsProper

/-- (23,12,13) ↦ (-13,-12,-23) under s12, and (23,12,13) ↦ (-23,-13,-12) under s23. -/
theorem curlImages :
    act s12 B23 = B13.neg ∧ act s12 B12 = B12.neg ∧ act s12 B13 = B23.neg ∧
    act s23 B23 = B23.neg ∧ act s23 B12 = B13.neg ∧ act s23 B13 = B12.neg := by
  decide +kernel
#print axioms curlImages

/-- The adjoint reverses (23,12,13) to (13,12,23). The s12 image is (-13,-12,-23):
the reversed list with three sign flips, product of signs -1. This is the sign in
conj⟨F,φ⟩ = -⟨F,φ^op⟩ for real tests invariant under proper rotations. -/
theorem adjointSign : ((-1 : Int) * (-1) * (-1)) = -1 := by
  decide +kernel
#print axioms adjointSign

/-- All six orderings of the three distinct components are reached, up to signs, by proper
signed permutations: one, s12, s23, s12·s23, s23·s12, s12·s23·s12, each of determinant 1. -/
theorem allOrderings :
    (s12.mul s23).det = 1 ∧ (s23.mul s12).det = 1 ∧ ((s12.mul s23).mul s12).det = 1 ∧
    act (s12.mul s23) B23 = B13 ∧ act (s12.mul s23) B12 = B23 ∧ act (s12.mul s23) B13 = B12 ∧
    act (s23.mul s12) B23 = B12 ∧ act (s23.mul s12) B12 = B13 ∧ act (s23.mul s12) B13 = B23 ∧
    act ((s12.mul s23).mul s12) B23 = B12.neg ∧ act ((s12.mul s23).mul s12) B12 = B23.neg ∧
    act ((s12.mul s23).mul s12) B13 = B13.neg := by
  decide +kernel
#print axioms allOrderings

/-- Control (the determinant test discriminates): the bare swap of axes 1 and 2 is improper,
det = -1, and sends W_23 to +W_13 with no sign flip, so it would reverse the sign in the adjoint
relation. N's covariance is for proper transformations only, which is why PLAN uses the
proper maps s12, s23. -/
theorem improperControl :
    (⟨0,1,0, 1,0,0, 0,0,1⟩ : M3).det = -1 ∧ act ⟨0,1,0, 1,0,0, 0,0,1⟩ B23 = B13 := by
  decide +kernel
#print axioms improperControl

/-! ## 2. The support fact of PLAN §5.7 (units: lower energy 8, band (0,1]) -/

/-- Smoothing radius ξ < 1/8 moves the lower branch ω ≤ 2 - |k| by at most √2 ξ ≤ 2ξ and the
upper branch ω ≥ 8 by at most ξ; zero region 9/4 - |k| < ω < 31/4 survives. -/
theorem smoothingMargins :
    (2 : Rat) + 2 * (1/8) = 9/4 ∧ (8 : Rat) - 1/8 = 63/8 ∧ (31 : Rat)/4 < 63/8 ∧
    ((1 : Rat) + 1)  ≤ 2 * 2 := by
  decide +kernel
#print axioms smoothingMargins

/-- Tips: upper (15/2, k, 0); lower (5/2 - 20, k + 20n, 0) with |k + 20n| = |k| + 20.
At |k| = 0 the lower tip satisfies 9/4 - 20 < 5/2 - 20 < 31/4; a larger |k| only lowers the
left side. Upper: 9/4 < 15/2 < 31/4. -/
theorem tipsInZeroRegion :
    (9 : Rat)/4 - 20 < 5/2 - 20 ∧ (5 : Rat)/2 - 20 < 31/4 ∧
    (9 : Rat)/4 < 15/2 ∧ (15 : Rat)/2 < 31/4 := by
  decide +kernel
#print axioms tipsInZeroRegion

/-- Segment from the lower to the upper tip: Δω = 25, |Δk| = 20 (timelike). Along it
|k(ω)| = |k| + (4/5)(15/2 - ω), so the lower-boundary condition is ω > -75/4 - 5|k|, which
holds at the lowest point ω = -35/2 for |k| = 0, hence for all |k| ≥ 0. -/
theorem segmentInside :
    (15 : Rat)/2 - (5/2 - 20) = 25 ∧ (20 : Rat) < 25 ∧
    (5 : Rat) * (9/4 - (4/5) * (15/2)) = -75/4 ∧ (-75 : Rat)/4 < 5/2 - 20 := by
  decide +kernel
#print axioms segmentInside

/-- Observation points (3, k, y), |y| ≤ 4, lie strictly inside the double cone of the two
tips; for |ω| < 1/2 the backward ball from (ω,k,0) at time 3 has radius 3 - ω < 4. -/
theorem observationStrip :
    (4 : Rat) < 15/2 - 3 ∧ (20 : Rat)^2 + 4^2 < (3 - (5/2 - 20))^2 ∧
    (3 : Rat) + 1/2 < 4 ∧ (0 : Rat) < 3 - 1/2 ∧ (8 : Rat) * (1/16) = 1/2 := by
  decide +kernel
#print axioms observationStrip

/-- Smoothing family of §5.7/§5.8: widths c j^(-ζ) with 1 < ζ < 2 give decay exponent
α = 1/ζ in (1/2, 1); sample ζ = 3/2. -/
theorem gevreyExponent : (1 : Rat)/2 < 1/(3/2) ∧ 1/(3/2 : Rat) < 1 := by
  decide +kernel
#print axioms gevreyExponent

/-! ## 3. The iterations of §§5.6 and 5.8 -/

/-- s_0 bound: v(b) = b^-5 w(b) ≤ (a/2)^-5 w(a) = 2^5 v(a) on [a/2, a]. -/
theorem halfIntervalFactor : (2 : Nat)^5 = 32 := by decide +kernel
#print axioms halfIntervalFactor

/-- Nested intervals a_n = a(1 + 2^-n)/2, δ_n = 2^-(n+3): with u = 2^n,
(1 + δ_n) a_{n+1} ≤ a_n ⟺ (8u+1)(2u+1) ≤ 16u(u+1). Both sides of the identity
(8u+1)(2u+1) + (6u-1) = 16u(u+1) are polynomials of degree at most 2 in u, so equality at the
three points u = 0, 1, 2 gives it for every u (written step: Lagrange interpolation). The kernel
checks the three evaluations; the sign 6u - 1 ≥ 0 for u ≥ 1 is linear. -/
theorem nestedStepPoints :
    (8*(0:Int) + 1)*(2*0 + 1) + (6*0 - 1) = 16*0*(0 + 1) ∧
    (8*(1:Int) + 1)*(2*1 + 1) + (6*1 - 1) = 16*1*(1 + 1) ∧
    (8*(2:Int) + 1)*(2*2 + 1) + (6*2 - 1) = 16*2*(2 + 1) := by
  decide +kernel
#print axioms nestedStepPoints

theorem nestedStepSign (u : Int) (hu : 1 ≤ u) : 0 ≤ 6*u - 1 := by
  omega
#print axioms nestedStepSign

/-- (5.9) exponent bookkeeping with ε = εn/εd: if h εn ≥ 2 m εd then
2m εd - h(2εd + εn) ≤ -2h εd (products written as atoms P = h εn, Q = h εd, R = m εd);
and N ≥ m + 2h gives m - N ≤ -2h. -/
theorem powerIteration (P Q R m N h : Int) (hP : P ≥ 2*R) (hN : N ≥ m + 2*h) :
    2*R - (2*Q + P) ≤ -2*Q ∧ m - N ≤ -2*h := by
  omega
#print axioms powerIteration

/-- §5.8: Σ δ_n < 1/4 gives Π(1+δ_n) ≤ exp(Σδ_n) ≤ 1/(1 - 1/4) = 4/3 < 2, so the limiting
radius stays above a/2. -/
theorem logRadiusBound : (1 : Rat)/(1 - 1/4) = 4/3 ∧ (4 : Rat)/3 < 2 := by
  decide +kernel
#print axioms logRadiusBound

/-- §5.8 exponent: given λ > 2m > 0, σ = ζ = (1 + λ/(2m))/2 exceed 1 and (σ+ζ)m < λ.
Scaled by 2m: write L = λ and use 4m < 2m + L ⟺ 2m < L, and (2m + L)/2 < L ⟺ 2m < L.
Sample: M = 5, m = 5 + M = 10, threshold 2(5+M) = 20 (PLAN §5.10's "exponent 20"). -/
theorem logExponent (m L : Int) (_hm : 0 < m) (hL : 2*m < L) :
    4*m < 2*m + L ∧ 2*m + L < 2*L ∧ 2*(5 + 5) = (20 : Int) := by
  omega
#print axioms logExponent

/-- Derivative budget: first term m = 5 + M (two of the five are the quadratic weight, three the
spatial volume); tail δ^(-5-M') from Ĝ_L and δ^(-M') from the bra cutoff fit m' = 5 + 3M';
the annulus sum converges when J > N + M' + 15. -/
theorem derivativeCounts (M M' J N : Nat) (hJ : J > N + M' + 15) :
    2 + 3 + M = 5 + M ∧ (5 + M') + M' ≤ 5 + 3*M' ∧ M' + 15 + N < J := by
  omega
#print axioms derivativeCounts

/-! ## 4. Scales and exponents of §§5.1-5.3 -/

/-- (5.3): b^-15 · w^(2-θ) · b^(1+θ) with w = b^5 v gives b^(-4-4θ) v^(2-θ). With θ = 1/n
(n = 2^l), multiply exponents by n: -15n + 5(2n - 1) + (n + 1) = -4n - 4. Also the Cauchy-
Schwarz step: exponents 1 - 2^-k + 2^-(k+1) = 1 - 2^-(k+1) (scaled by 2^(k+1) = t), and the
middle cost (1 + n)θ = θ + 1 (θ n = 1). -/
theorem finiteWordExponents (n t : Int) :
    -15*n + 5*(2*n - 1) + (n + 1) = -4*n - 4 ∧ t - 2 + 1 = t - 1 := by
  omega
#print axioms finiteWordExponents

/-- Sample instances of the (5.3) exponent at θ = 1, 1/2, 1/4, 1/8 (l = 0..3). -/
theorem finiteWordSamples :
    (-15 : Rat) + 5*(2 - 1) + (1 + 1) = -4 - 4*1 ∧
    (-15 : Rat) + 5*(2 - 1/2) + (1 + 1/2) = -4 - 4*(1/2) ∧
    (-15 : Rat) + 5*(2 - 1/4) + (1 + 1/4) = -4 - 4*(1/4) ∧
    (-15 : Rat) + 5*(2 - 1/8) + (1 + 1/8) = -4 - 4*(1/8) := by
  decide +kernel
#print axioms finiteWordSamples

/-- Normalizations: v = b^-5 w gives v^2 = b^-10 w^2; the spatial moment P = -|x|^2/2 costs
2 + 3 = 5 inverse energies; -10 = -15 + 5. (5.1): two transverse legs (|k|/√s)^2 = k^2/s,
two curl derivatives k^2, rest weight s^2 and test norms 1/2 + 1/2 = 1 give k^4 s. -/
theorem normalizations :
    (-10 : Int) = -15 + (2 + 3) ∧ (2 : Int) + 2 = 4 ∧ (-1 : Int) + 2 = 1 ∧
    (1 : Rat)/2 + 1/2 = 1 := by
  decide +kernel
#print axioms normalizations

/-- (5.2) constants: for s ≤ b^2/4 and b/4 ≤ |k| ≤ b/2 (b = 1): s + |k|^2 ≤ 1/2 < 1;
|k|^4/(2E) ≥ (1/4)^4/2 = 1/512 with E ≤ 1; shell volume factor (1/2)^3 - (1/4)^3 = 7/64 > 0;
the upper bound 4π∫_0^1 κ^5/2 dκ = (4/12)π = π/3. -/
theorem shellConstants :
    (1 : Rat)/4 + (1/2)^2 = 1/2 ∧ (1 : Rat)/2 < 1 ∧ ((1 : Rat)/4)^4/2 = 1/512 ∧
    ((1 : Rat)/2)^3 - (1/4)^3 = 7/64 ∧ (4 : Rat)/12 = 1/3 := by
  decide +kernel
#print axioms shellConstants

/-- Step 3 of §5.3: Σ_{n ∈ Z^8} (1+|n|^2)^-5 converges since dyadic shells carry at most
C 2^(8j) points at weight at most 2^(-10j); 10 > 8. -/
theorem fourierWeight : 2*5 > (8 : Nat) := by decide +kernel
#print axioms fourierWeight

/-! ## 5. X0 versus D (§5.9) -/

/-- For √T ≤ u (that is T ≤ u^2): T^2 ≤ u^4, the step that moves (T^2/4)∫_{√T}^T Z under
(1/4)∫ u^4 Z. -/
theorem squareStep (T u : Nat) (h : T ≤ u*u) : T*T ≤ (u*u)*(u*u) := Nat.mul_le_mul h h
#print axioms squareStep

/-- Countertest bookkeeping: with -log a = 2^(j^2) + j/2 and b ≤ a e^(j/4), every mass with
a e^(-j/2) < √s ≤ b has -log √s in [2^(j^2) + j/4, 2^(j^2) + j), inside the omitted interval
[2^(j^2), 2^(j^2) + j]; scaled by 4 with X = 4·2^(j^2). -/
theorem omittedWindow (X j : Int) (hj : 1 ≤ j) :
    X ≤ (X + 2*j) - j ∧ (X + 2*j) + 2*j = X + 4*j := by
  omega
#print axioms omittedWindow

end Check2525
