/-!
Check 2517. Independent kernel reconstruction of the finite computations used by
row 2516 (text R of the row 2514 plan).

Own statements and own data path. Linear statements are proved for all integers
by `omega`. Polynomial identities are evaluated by the kernel on a full integer
grid that determines the polynomial (the degree bound per variable is stated at
each theorem; a polynomial of degree at most k in each variable that vanishes on
a product grid with k+1 values per variable is zero). Finite enumerations are
done by `decide +kernel`. Lean 4.36.0 core only. No sorry, no native_decide.
-/
set_option maxRecDepth 1000000

namespace Check2517

/-- The integers lo, lo+1, ..., hi. -/
def rng (lo hi : Int) : List Int :=
  (List.range (hi - lo + 1).toNat).map fun (i : Nat) => lo + Int.ofNat i

def sumI (l : List Int) : Int := l.foldl (· + ·) 0

def signs : List Int := [1, -1]
def bits : List Int := [0, 1]

/-! ## A. Rest algebra: INPUT section 1, target (1), (23), (24) -/

/-- 18 times the rest form on two diagonal spatial test matrices p, q:
`tr p tr q (d/9) + (tr(pq) - tr p tr q/3) (x/2)`, with d = Z_DD, x = Z_XX. -/
def Z18 (d x p1 p2 p3 q1 q2 q3 : Int) : Int :=
  2 * ((p1+p2+p3) * (q1+q2+q3)) * d
    + (9 * (p1*q1 + p2*q2 + p3*q3) - 3 * ((p1+p2+p3) * (q1+q2+q3))) * x

/-- Y_i Y_i = d/9 + x/3, Y_1 Y_2 = d/9 - x/6, DD = d, XX = x, DX = 0. -/
theorem rest_entries (d x : Int) :
    Z18 d x 1 0 0 1 0 0 = 2*d + 6*x ∧
    Z18 d x 1 0 0 0 1 0 = 2*d - 3*x ∧
    Z18 d x 1 1 1 1 1 1 = 18*d ∧
    Z18 d x 1 (-1) 0 1 (-1) 0 = 18*x ∧
    Z18 d x 1 1 1 1 (-1) 0 = 0 := by
  unfold Z18; omega
#print axioms rest_entries

/-- All-ones form = d, first-difference form = x, diagonal sum = x + d/3 (times 18). -/
theorem rest_sums (d x : Int) :
    3 * (2*d + 6*x) + 6 * (2*d - 3*x) = 18*d ∧
    2 * (2*d + 6*x) - 2 * (2*d - 3*x) = 18*x ∧
    3 * (2*d + 6*x) = 18*x + 6*d := by omega
#print axioms rest_sums

/-- Sign of the cheap falsifiers: pure shear gives K < 0, pure scalar gives K > 0. -/
theorem falsifier_signs :
    Z18 0 1 1 0 0 0 1 0 = -3 ∧ Z18 1 0 1 0 0 0 1 0 = 2 := by decide +kernel
#print axioms falsifier_signs

/-- Target (1): with c = p/q, 18 q (K + c d) = 3 q (A d - x), A = 2/3 + 6c.
Multilinear in (d, x, p, q); grid has 7,7,7,4 values. -/
theorem allowance_grid :
    ((rng (-3) 3).all fun d => (rng (-3) 3).all fun x => (rng (-3) 3).all fun p =>
      (rng 1 4).all fun q =>
        q*(2*d - 3*x) + 18*p*d == (2*q + 18*p)*d - 3*q*x) = true := by decide +kernel
#print axioms allowance_grid

/-- Score identity of (24): with d = 3g, s = x + g, c = p/q:
18 q (K + c d) = 3 ((3q + 18p) g - q s). Multilinear; same grid. -/
theorem score_grid :
    ((rng (-3) 3).all fun g => (rng (-3) 3).all fun x => (rng (-3) 3).all fun p =>
      (rng 1 4).all fun q =>
        q*(2*(3*g) - 3*x) + 18*p*(3*g) == 3*((3*q + 18*p)*g - q*(x + g))) = true := by
  decide +kernel
#print axioms score_grid

/-- The cut score is at most one: 3 sum a^2 - (sum a)^2 is a sum of squares.
Degree 2 per variable; 5 values each. -/
theorem cut_score_range_grid :
    ((rng (-2) 2).all fun a => (rng (-2) 2).all fun b => (rng (-2) 2).all fun c =>
      (3*(a*a + b*b + c*c) - (a+b+c)*(a+b+c) == (a-b)*(a-b) + (a-c)*(a-c) + (b-c)*(b-c)) &&
      decide ((a+b+c)*(a+b+c) ≤ 3*(a*a + b*b + c*c))) = true := by decide +kernel
#print axioms cut_score_range_grid

/-- R gives (24): G = g/kappa. If 2G >= 2s - e and s >= e then 2G >= s (ratio >= kappa/2).
Then mean >= 2k and mean <= k + P give P >= k (k = kappa/4). -/
theorem late_ratio (G s e m k P : Int) (h1 : 2*G ≥ 2*s - e) (h2 : s ≥ e)
    (h3 : m ≥ 2*k) (h4 : m ≤ k + P) : 2*G ≥ s ∧ P ≥ k := by omega
#print axioms late_ratio

/-- (24) gives R: on active endpoints (s >= e) G >= s; G >= 0 always; e >= 0.
Then G - s >= -e at every endpoint. -/
theorem late_deficit (G s e : Int) (he : 0 ≤ e) (hG : 0 ≤ G) (h : s ≥ e → G ≥ s) :
    G - s ≥ -e := by
  by_cases hc : s ≥ e
  · have := h hc
    omega
  · omega
#print axioms late_deficit

/-! ## B. The two-sided comparison below (8): v = k/8 in [1/2, 2] -/

theorem comparison_grid :
    ((rng 4 16).all fun k => (rng 0 6).all fun B => (rng 0 6).all fun N =>
        (k*(B - N) - 16*(B - N) + 12*B == (k - 4)*B + (16 - k)*N) &&
        decide (0 ≤ (k - 4)*B + (16 - k)*N) &&
        (4*(B - N) - k*(B - N) + 12*B == (16 - k)*B + (k - 4)*N) &&
        decide (0 ≤ (16 - k)*B + (k - 4)*N)) = true := by decide +kernel
#print axioms comparison_grid

/-- Nonnegativity for all integers in range (a proof term, no grid). -/
theorem comparison_all (k B N : Int) (h1 : 4 ≤ k) (h2 : k ≤ 16) (hB : 0 ≤ B) (hN : 0 ≤ N) :
    0 ≤ (k - 4)*B + (16 - k)*N ∧ 0 ≤ (16 - k)*B + (k - 4)*N :=
  ⟨Int.add_nonneg (Int.mul_nonneg (by omega) hB) (Int.mul_nonneg (by omega) hN),
   Int.add_nonneg (Int.mul_nonneg (by omega) hB) (Int.mul_nonneg (by omega) hN)⟩
#print axioms comparison_all

/-! ## C. Exponents and counts: (6), (7), the cancellation step, the window (8), (11), (12) -/

/-- (6),(7): delta = p/q, A = q times a cutoff gain (> 12). The loss is q(4n + 4 l delta)
= 4q + 4p (one pair, one stress) or 8q (two pairs). The net exponent exceeds 3. -/
theorem tree_margins (p q A : Int) (hp : 0 < p) (hq : p < q) (hA : A > 12*q) :
    A - 4*q - 4*p > 3*q ∧ A - 8*q > 3*q := by omega
#print axioms tree_margins

/-- The example delta = 1/64, H = 13, h = 768, alpha = 9/10. -/
theorem tree_example :
    (1 * (768 + 1) > 12 * 64) ∧ ((64 - 1) * (13 + 1) > 12 * 64) ∧
    (10 * (64 - 5) > 9 * 64) ∧ (3 * 10 > 2 * 9) := by decide
#print axioms tree_example

/-- Grades j >= 5 cost at least the grade-five exponent 1 - 5 delta at delta = 1/64,
and so does the part through grade four (exponent 1 - 4 delta). Times 64. -/
theorem grade_margin (j : Int) (h : 5 ≤ j) :
    64*(j - 4) - j ≥ 64 - 5 ∧ (64 - 4 : Int) ≥ 64 - 5 := by omega
#print axioms grade_margin

/-- Window L = t^(5/2), r = t^(-10), alpha = 9/10; exponents of t in quarter units. -/
theorem window_exponents :
    (-(2*10) - 4 : Int) = -24 ∧
    (10*(3*10) - 2*9*40 : Int) = 10 * (-42) ∧
    (10*15 - 9*40 - 10*6 : Int) = 10 * (-27) ∧
    (3*10 - 8*40 - 48 : Int) < -24 ∧
    (16 + (-24) : Int) < -4 ∧
    ¬ ((16 + (-(2*8) - 4) : Int) < -4) := by decide +kernel
#print axioms window_exponents

def inCube (b v : List Int) : Bool :=
  (List.zipWith (fun bi vi => decide (bi ≤ vi) && decide (vi ≤ bi + 1)) b v).all id
def unitVec (n i : Nat) : List Int := (List.range n).map fun k => if k = i then 1 else 0
def addV (u v : List Int) : List Int := List.zipWith (· + ·) u v
def zeroV (n : Nat) : List Int := (List.range n).map fun _ => 0
/-- The four corners of the plaquette based at s in directions i, j. -/
def plaq (n : Nat) (s : List Int) (i j : Nat) : List (List Int) :=
  [s, addV s (unitVec n i), addV s (unitVec n j), addV (addV s (unitVec n i)) (unitVec n j)]
/-- All points of {lo..hi}^n. -/
def boxPts : Nat → Int → Int → List (List Int)
  | 0, _, _ => [[]]
  | n+1, lo, hi => (rng lo hi).flatMap fun a => (boxPts n lo hi).map fun v => a :: v
def pairs (n : Nat) : List (Nat × Nat) :=
  (List.range n).flatMap fun i => ((List.range n).filter fun j => decide (i < j)).map fun j => (i, j)

/-- In four dimensions every plaquette lies in exactly 4 unit 4-cubes. -/
theorem plaquette_in_cubes_4d :
    ((pairs 4).all fun ij =>
      ((boxPts 4 (-1) 1).filter fun b =>
        (plaq 4 (zeroV 4) ij.1 ij.2).all (inCube b)).length == 4) = true := by decide +kernel
#print axioms plaquette_in_cubes_4d

/-- In five dimensions every plaquette lies in exactly 8 unit 5-cubes. -/
theorem plaquette_in_cubes_5d :
    ((pairs 5).all fun ij =>
      ((boxPts 5 (-1) 1).filter fun b =>
        (plaq 5 (zeroV 5) ij.1 ij.2).all (inCube b)).length == 8) = true := by decide +kernel
#print axioms plaquette_in_cubes_5d

/-- A unit 4-cube has 24 plaquettes; there are 6 plaquette orientations; 24 = 6 * 4. -/
theorem plaquettes_per_cube_4d :
    ((((boxPts 4 0 1).flatMap fun s => (pairs 4).map fun ij => (s, ij)).filter fun sp =>
        (plaq 4 sp.1 sp.2.1 sp.2.2).all (inCube (zeroV 4))).length == 24) = true ∧
    (pairs 4).length = 6 ∧ 24 = 6 * 4 := by decide +kernel
#print axioms plaquettes_per_cube_4d

/-- Free links after fixing a spanning tree: 4V - (V-1) = 3V + 1. -/
theorem free_links (V : Nat) (h : 1 ≤ V) : 4*V - (V - 1) = 3*V + 1 := by omega
#print axioms free_links

/-- Open temporal chains: 3 q (L-1) = 3V - 3q with V = qL; and the log-ratio algebra
(3V+1) a - (3V - 3q)(a - b) = (1 + 3q) a + (3V - 3q) b. Multilinear. -/
theorem pressure_algebra_grid :
    ((rng 1 5).all fun q => (rng 1 5).all fun L => (rng (-2) 2).all fun a => (rng (-2) 2).all fun b =>
      (3*q*(L - 1) == 3*(q*L) - 3*q) &&
      ((3*(q*L) + 1)*a - (3*(q*L) - 3*q)*(a - b) == (1 + 3*q)*a + (3*(q*L) - 3*q)*b)) = true := by
  decide +kernel
#print axioms pressure_algebra_grid

/-- Constants of (11), (12), (18): 6 plaquettes per site, each with H <= 8 rho^2 in the ball;
Markov exponents (1/8)(1/4) = 1/32 and (1/8)(1/2) = 1/16. -/
theorem tail_constants : 6 * (4*4/2) = 48 ∧ 8 * 4 = 32 ∧ 8 * 2 = 16 := by decide
#print axioms tail_constants

/-- (12): if the two copies together exceed 2T, one of them exceeds T. -/
theorem good_step (S1 S2 T : Int) (h : S1 + S2 > 2*T) : S1 > T ∨ S2 > T := by omega
#print axioms good_step

/-- Swap cost: (a+b)^2 <= 2a^2 + 2b^2, so H_new <= 2 H_old + (discrepancy)^2.
Degree 2 per variable; 9 values each. -/
theorem swap_square_grid :
    ((rng (-4) 4).all fun a => (rng (-4) 4).all fun b =>
      (2*a*a + 2*b*b - (a + b)*(a + b) == (a - b)*(a - b)) &&
      decide ((a+b)*(a+b) ≤ 2*a*a + 2*b*b)) = true := by decide +kernel
#print axioms swap_square_grid

/-! ## D. Sign chains: (14), the two-arc identities, (20) -/

/-- Summing one internal sign: sum_s (1 + a sL s)(1 + b s sR) = 2 (1 + a b sL sR). -/
theorem ising_eliminate_grid :
    ((rng (-3) 3).all fun a => (rng (-3) 3).all fun b =>
      signs.all fun sL => signs.all fun sR =>
        sumI (signs.map fun s => (1 + a*sL*s) * (1 + b*s*sR)) == 2 * (1 + a*b*sL*sR)) = true := by
  decide +kernel
#print axioms ising_eliminate_grid

/-- Weight of a step: e if the two signs agree, o if not. -/
def stepW (e o s t : Int) : Int := if s = t then e else o

/-- Three steps: twice the summed weight is prod (e+o) + s0 s3 prod (e-o).
So an arc gives 1 + p sL sR with p = prod (e-o)/(e+o) = prod tanh J. Multilinear. -/
theorem ising_chain3_grid :
    ((rng 0 2).all fun e1 => (rng 0 2).all fun o1 => (rng 0 2).all fun e2 => (rng 0 2).all fun o2 =>
      (rng 0 2).all fun e3 => (rng 0 2).all fun o3 =>
      signs.all fun s0 => signs.all fun s3 =>
        2 * sumI (signs.flatMap fun s1 => signs.map fun s2 =>
            stepW e1 o1 s0 s1 * stepW e2 o2 s1 s2 * stepW e3 o3 s2 s3)
          == (e1+o1)*(e2+o2)*(e3+o3) + s0*s3*((e1-o1)*(e2-o2)*(e3-o3))) = true := by decide +kernel
#print axioms ising_chain3_grid

/-- Two arcs between two single signs: odd numerator 4(p1+p2), denominator 4(1+p1 p2). -/
theorem ising_two_arcs_grid :
    ((rng (-3) 3).all fun p1 => (rng (-3) 3).all fun p2 =>
      (sumI (signs.flatMap fun s => signs.map fun t => s*t*((1 + p1*s*t)*(1 + p2*s*t)))
          == 4*(p1 + p2)) &&
      (sumI (signs.flatMap fun s => signs.map fun t => (1 + p1*s*t)*(1 + p2*s*t))
          == 4*(1 + p1*p2))) = true := by decide +kernel
#print axioms ising_two_arcs_grid

/-- A flip-even weight and a flip-odd difference on a two-sign window. -/
def wEven (u1 u2 s1 s2 : Int) : Int := if s1 = s2 then u1 else u2
def dOdd (f1 f2 s1 s2 : Int) : Int := if s1 = s2 then s1 * f1 else s1 * f2

/-- Two windows (signs a1 a2 and b1 b2) with arbitrary flip-even weights and flip-odd
differences, joined by two arcs p1 (a2 to b1) and p2 (b2 to a1). Only the terms linear in
one p survive in the numerator; the denominator is W_A W_B + p1 p2 C_A C_B.
Multilinear in the ten symbols; grid {0,1}^10. -/
theorem ising_windows_parity_grid :
    (bits.all fun u1 => bits.all fun u2 => bits.all fun f1 => bits.all fun f2 =>
     bits.all fun v1 => bits.all fun v2 => bits.all fun g1 => bits.all fun g2 =>
     bits.all fun p1 => bits.all fun p2 =>
      (sumI (signs.flatMap fun a1 => signs.flatMap fun a2 => signs.flatMap fun b1 =>
          signs.map fun b2 =>
            wEven u1 u2 a1 a2 * wEven v1 v2 b1 b2 * dOdd f1 f2 a1 a2 * dOdd g1 g2 b1 b2
              * ((1 + p1*a2*b1) * (1 + p2*b2*a1)))
        == p1*((2*u1*f1 - 2*u2*f2)*(2*v1*g1 + 2*v2*g2))
            + p2*((2*u1*f1 + 2*u2*f2)*(2*v1*g1 - 2*v2*g2))) &&
      (sumI (signs.flatMap fun a1 => signs.flatMap fun a2 => signs.flatMap fun b1 =>
          signs.map fun b2 =>
            wEven u1 u2 a1 a2 * wEven v1 v2 b1 b2 * ((1 + p1*a2*b1) * (1 + p2*b2*a1)))
        == (2*u1 + 2*u2)*(2*v1 + 2*v2) + p1*p2*((2*u1 - 2*u2)*(2*v1 - 2*v2)))) = true := by
  decide +kernel
#print axioms ising_windows_parity_grid

/-- (20): for three chains with p_j = k_j/10, |tanh(sum artanh p_j)| <= sum |p_j|,
i.e. 10 |P - M| <= (sum |k_j|)(P + M) with P = prod (10+k_j), M = prod (10-k_j). -/
theorem two_sign_bound_grid :
    ((rng (-9) 9).all fun k1 => (rng (-9) 9).all fun k2 => (rng (-9) 9).all fun k3 =>
      decide (10 * (((10 + k1)*(10 + k2)*(10 + k3)) - ((10 - k1)*(10 - k2)*(10 - k3))).natAbs
        ≤ (k1.natAbs + k2.natAbs + k3.natAbs)
            * (((10 + k1)*(10 + k2)*(10 + k3)) + ((10 - k1)*(10 - k2)*(10 - k3))).natAbs)) = true := by
  decide +kernel
#print axioms two_sign_bound_grid

/-! ## E. SU(2): (18)-(19) loop reading and (22) -/

abbrev Quat := Int × Int × Int × Int
def qmul (p q : Quat) : Quat :=
  (p.1*q.1 - p.2.1*q.2.1 - p.2.2.1*q.2.2.1 - p.2.2.2*q.2.2.2,
   p.1*q.2.1 + p.2.1*q.1 + p.2.2.1*q.2.2.2 - p.2.2.2*q.2.2.1,
   p.1*q.2.2.1 - p.2.1*q.2.2.2 + p.2.2.1*q.1 + p.2.2.2*q.2.1,
   p.1*q.2.2.2 + p.2.1*q.2.2.1 - p.2.2.1*q.2.1 + p.2.2.2*q.1)
def qconj (p : Quat) : Quat := (p.1, -p.2.1, -p.2.2.1, -p.2.2.2)
def qnorm2 (p : Quat) : Int := p.1*p.1 + p.2.1*p.2.1 + p.2.2.1*p.2.2.1 + p.2.2.2*p.2.2.2
def quats (k : Int) : List Quat :=
  (rng (-k) k).flatMap fun a => (rng (-k) k).flatMap fun b => (rng (-k) k).flatMap fun c =>
    (rng (-k) k).map fun d => (a, b, c, d)
/-- Coordinate i = 1, 2, 3 of the imaginary part. -/
def im (p : Quat) (i : Nat) : Int :=
  match i with
  | 1 => p.2.1
  | 2 => p.2.2.1
  | _ => p.2.2.2
def eI (i : Nat) : Quat :=
  match i with
  | 1 => (0, 1, 0, 0)
  | 2 => (0, 0, 1, 0)
  | _ => (0, 0, 0, 1)
/-- Adjoint action q v q* (for a unit quaternion this is the rotation). -/
def ad (q v : Quat) : Quat := qmul (qmul q v) (qconj q)

/-- Double traversal: Tr_2(U^2) = (Tr_2 U)^2 - 2 |U|^2 (Tr_2 = twice the real part).
Degree 2 per variable; 5 values each. -/
theorem double_traversal_grid :
    ((quats 2).all fun q => 2 * (qmul q q).1 == (2*q.1)*(2*q.1) - 2 * qnorm2 q) = true := by
  decide +kernel
#print axioms double_traversal_grid

/-- Adjoint character: trace of v -> q v q* is (Tr_2 q)^2 - |q|^2; real parts vanish.
Degree 2 per variable. -/
theorem adjoint_trace_grid :
    ((quats 2).all fun q =>
      (im (ad q (eI 1)) 1 + im (ad q (eI 2)) 2 + im (ad q (eI 3)) 3
          == (2*q.1)*(2*q.1) - qnorm2 q) &&
      ([1,2,3].all fun i => (ad q (eI i)).1 == 0)) = true := by decide +kernel
#print axioms adjoint_trace_grid

/-- The adjoint images are orthogonal with squared length |q|^4 (so a rotation for |q| = 1).
Degree 4 per variable; 5 values each. -/
theorem adjoint_orthogonal_grid :
    ((quats 2).all fun q => [1,2,3].all fun i => [1,2,3].all fun j =>
      sumI ([1,2,3].map fun k => im (ad q (eI i)) k * im (ad q (eI j)) k)
        == (if i = j then qnorm2 q * qnorm2 q else 0)) = true := by decide +kernel
#print axioms adjoint_orthogonal_grid

/-- Skew part of the rotation R_ij = (q e_j q*)_i : R - R^t = 4 a [v]_x with q = a + v. -/
theorem adjoint_skew_grid :
    ((quats 2).all fun q =>
      (im (ad q (eI 2)) 3 - im (ad q (eI 3)) 2 == 4*q.1*q.2.1) &&
      (im (ad q (eI 3)) 1 - im (ad q (eI 1)) 3 == 4*q.1*q.2.2.1) &&
      (im (ad q (eI 1)) 2 - im (ad q (eI 2)) 1 == 4*q.1*q.2.2.2)) = true := by decide +kernel
#print axioms adjoint_skew_grid

/-- Thresholds of (22) on the grid z = i/20 in [0,4], eps = k/20 in (0,2):
(z-2)^2 >= (2-eps)^2 iff z <= eps or z >= 4 - eps. -/
theorem threshold_grid :
    ((rng 0 80).all fun i => (rng 1 39).all fun k =>
      (decide ((i - 40)*(i - 40) ≥ (40 - k)*(40 - k))) == (decide (i ≤ k) || decide (i ≥ 80 - k)))
      = true := by decide +kernel
#print axioms threshold_grid

abbrev Mat := Nat → Nat → Int
def mmul (n : Nat) (A B : Mat) : Mat := fun i j => sumI ((List.range n).map fun k => A i k * B k j)
def meq (n : Nat) (A B : Mat) : Bool :=
  (List.range n).all fun i => (List.range n).all fun j => A i j == B i j
def trM (n : Nat) (A : Mat) : Int := sumI ((List.range n).map fun i => A i i)
/-- The matrix of v -> u x v. -/
def skewM (u1 u2 u3 : Int) : Mat := fun i j =>
  match i, j with
  | 0, 1 => -u3
  | 0, 2 => u2
  | 1, 0 => u3
  | 1, 2 => -u1
  | 2, 0 => -u2
  | 2, 1 => u1
  | _, _ => 0
def vecs3 : List (Int × Int × Int) :=
  (rng (-1) 1).flatMap fun a => (rng (-1) 1).flatMap fun b => (rng (-1) 1).map fun c => (a, b, c)

/-- Commutator of skew matrices is the skew matrix of the cross product, and the Frobenius
pairing is twice the dot product. Bilinear; grid {-1,0,1}^3 x {-1,0,1}^3. -/
theorem skew_algebra_grid :
    (vecs3.all fun u => vecs3.all fun v =>
      let A := skewM u.1 u.2.1 u.2.2
      let B := skewM v.1 v.2.1 v.2.2
      (meq 3 (fun i j => mmul 3 A B i j - mmul 3 B A i j)
        (skewM (u.2.1*v.2.2 - u.2.2*v.2.1) (u.2.2*v.1 - u.1*v.2.2) (u.1*v.2.1 - u.2.1*v.1))) &&
      (sumI ((List.range 3).flatMap fun i => (List.range 3).map fun j => A i j * B i j)
        == 2 * (u.1*v.1 + u.2.1*v.2.1 + u.2.2*v.2.2))) = true := by decide +kernel
#print axioms skew_algebra_grid

/-- Longest loop: two plaquettes, an edge, two plaquettes, the edge back. -/
theorem loop_lengths : 2*4 + 1 + 2*4 + 1 = 18 ∧ 4*4 ≤ 18 ∧ 2*4 = 8 := by decide
#print axioms loop_lengths

/-! ## F. Free Maxwell control: INPUT lines 98 and 469-474 -/

def del (i j : Nat) : Int := if i = j then 1 else 0
def vec4 (v : Quat) : Nat → Int := fun i =>
  match i with
  | 0 => v.1
  | 1 => v.2.1
  | 2 => v.2.2.1
  | _ => v.2.2.2
def nrm2 (x : Nat → Int) : Int := x 0 * x 0 + x 1 * x 1 + x 2 * x 2 + x 3 * x 3
/-- 4 pi^2 |x|^6 times the Hessian of the Green function 1/(4 pi^2 |x|^2). Axes 0..3. -/
def hess (x : Nat → Int) (i j : Nat) : Int := -2 * del i j * nrm2 x + 8 * x i * x j
def faces : List (Nat × Nat) := [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
/-- Double curl of N/FreeFields.lean:59-62, for faces p = (a,b), q = (k,l):
delta_kb h_al - delta_lb h_ak - delta_ka h_bl + delta_la h_bk. -/
def curl (x : Nat → Int) (p q : Nat × Nat) : Int :=
  del q.1 p.2 * hess x p.1 q.2 - del q.2 p.2 * hess x p.1 q.1
    - del q.1 p.1 * hess x p.2 q.2 + del q.2 p.1 * hess x p.2 q.1
def inc (a : Nat) (p : Nat × Nat) : Int := del a p.1 + del a p.2
/-- Coefficient of |F_p|^2 in J_ii - J_jj (N/FreeFields.lean:91-95). -/
def coef (i j : Nat) (p : Nat × Nat) : Int := inc j p - inc i p
/-- Sum over face pairs of c_p c_q (curl)^2 for S_ij. The Wick value per colour is
2 * wick / (16 pi^4 |x|^12). -/
def wick (i j : Nat) (x : Nat → Int) : Int :=
  sumI (faces.flatMap fun p => faces.map fun q => coef i j p * coef i j q * (curl x p q * curl x p q))

/-- On the time axis (axis 3) the face covariance is diagonal, -4 on faces containing time
and +4 on the others (so +-1/pi^2 after dividing by 4 pi^2). -/
theorem maxwell_time_axis :
    (faces.all fun p => faces.all fun q =>
      curl (vec4 (0,0,0,1)) p q
        == (if p.1 = q.1 ∧ p.2 = q.2 then (if p.2 = 3 then -4 else 4) else 0)) = true := by
  decide +kernel
#print axioms maxwell_time_axis

/-- Each S_ij has four face coefficients of modulus one, and at unit time separation
2 * wick = 128, i.e. 8/pi^4 per colour. -/
theorem maxwell_unit_time :
    ((List.range 4).all fun i => (List.range 4).all fun j =>
      (sumI (faces.map fun p => coef i j p * coef i j p) == (if i = j then 0 else 4)) &&
      (2 * wick i j (vec4 (0,0,0,1)) == (if i = j then 0 else 128))) = true := by decide +kernel
#print axioms maxwell_unit_time

/-- General point: the shear X = J_11 - J_22 (axes 0, 1) has
wick = 32 (2|x|^4 - 4 (x1^2 + x2^2)|x|^2 + 4 (x1^2 - x2^2)^2).
Degree 4 per variable; 5 values each. -/
theorem maxwell_shear_general_point :
    ((quats 2).all fun v =>
      wick 0 1 (vec4 v)
        == 32 * (2 * nrm2 (vec4 v) * nrm2 (vec4 v)
                 - 4 * (v.1*v.1 + v.2.1*v.2.1) * nrm2 (vec4 v)
                 + 4 * ((v.1*v.1 - v.2.1*v.2.1) * (v.1*v.1 - v.2.1*v.2.1)))) = true := by
  decide +kernel
#print axioms maxwell_shear_general_point

def Smat (x : Nat → Int) : Mat := fun i j => del i j * nrm2 x - 2 * x i * x j
def Amat : Mat := fun i j =>
  if i = j then (match i with
    | 0 => -1
    | 1 => 1
    | _ => 0) else 0

/-- The same polynomial is tr(A S A S) with S = |x|^2 - 2 x x^t, A = diag(-1,1,0,0). -/
theorem maxwell_trace_form :
    ((quats 2).all fun v =>
      trM 4 (mmul 4 (mmul 4 Amat (Smat (vec4 v))) (mmul 4 Amat (Smat (vec4 v))))
        == 2 * nrm2 (vec4 v) * nrm2 (vec4 v)
            - 4 * (v.1*v.1 + v.2.1*v.2.1) * nrm2 (vec4 v)
            + 4 * ((v.1*v.1 - v.2.1*v.2.1) * (v.1*v.1 - v.2.1*v.2.1))) = true := by
  decide +kernel
#print axioms maxwell_trace_form

/-- Angular moments for the weight R^-8 d^3y, n = (y,1)/R.
Radial ratios from I(2,4) = pi/32, I(4,5) = 3pi/256, I(6,6) = 3pi/512: 3/8 and 3/16.
E n_i^2 = (1/3)(3/8) = 1/8, E n_i^4 = (1/5)(3/16) = 3/80, E n_i^2 n_j^2 = (1/15)(3/16) = 1/80.
Sum rule 3(3/80) + 6(1/80) = 3/16. Bracket 2 - 4(2/8) + 4(3/80 + 3/80 - 2/80) = 6/5. -/
theorem maxwell_moments :
    (3 * 32 * 8 = 3 * 256) ∧ (3 * 32 * 16 = 3 * 512) ∧
    (3 * 8 = 1 * 3 * 8) ∧ (3 * 80 = 3 * 5 * 16) ∧ (3 * 80 = 1 * 15 * 16) ∧
    ((3*3 + 6*1) * 16 = 3 * 80) ∧
    ((2*80 - 4*(10 + 10) + 4*(3 + 3 - 2*1)) * 5 = 6 * 80) := by decide
#print axioms maxwell_moments

/-- Twice the coefficient of |F_p|^2 in J_ii is 1 - 2 [i in p]; the four diagonal entries
sum to zero on every face (the free stress is traceless), and the difference of two of them
is `coef`. -/
theorem maxwell_traceless :
    (faces.all fun p =>
      (sumI ((List.range 4).map fun i => 1 - 2 * inc i p) == 0) &&
      ((List.range 4).all fun i => (List.range 4).all fun j =>
        (1 - 2 * inc i p) - (1 - 2 * inc j p) == 2 * coef i j p)) = true := by decide +kernel
#print axioms maxwell_traceless

/-- Bilinear Wick sum for two quadratic fields with face coefficients cA, cB. -/
def wickAB (cA cB : Nat × Nat → Int) (x : Nat → Int) : Int :=
  sumI (faces.flatMap fun p => faces.map fun q => cA p * cB q * (curl x p q * curl x p q))

def eAx (i : Nat) : Nat → Int := fun k => if k = i then 1 else 0
def ePlus (i j : Nat) : Nat → Int := fun k => eAx i k + eAx j k
def eMinus (i j : Nat) : Nat → Int := fun k => eAx i k - eAx j k
/-- Twice the coefficient of x_i^2 x_j^2 in a quartic form P. -/
def c2 (P : (Nat → Int) → Int) (i j : Nat) : Int :=
  P (ePlus i j) + P (eMinus i j) - 2 * P (eAx i) - 2 * P (eAx j)
/-- 160 times the mean of a quartic form P(n) over the weight R^-8 d^3y, n = (y,1)/R
(axes 0,1,2 spatial, axis 3 time), from the moments
E n_i^4 = 3/80, E n_i^2 n_j^2 = 1/80, E n_4^4 = 35/80, E n_i^2 n_4^2 = 5/80. -/
def mean160 (P : (Nat → Int) → Int) : Int :=
  6 * (P (eAx 0) + P (eAx 1) + P (eAx 2)) + 70 * P (eAx 3)
    + (c2 P 0 1 + c2 P 0 2 + c2 P 1 2) + 5 * (c2 P 0 3 + c2 P 1 3 + c2 P 2 3)

/-- The moments are consistent: E (sum n^2)^2 = 1, i.e. 3*3 + 6*1 + 35 + 6*5 = 80;
and E n_4^4 = 7/16, E n_i^2 n_4^2 = 1/16 from I(2,6) = 7pi/512, I(4,6) = 3pi/512, I(2,4) = 16pi/512. -/
theorem maxwell_moment_sum_rule :
    (3*3 + 6*1 + 35 + 6*5 = 80) ∧ (7 * 80 = 35 * 16) ∧ (3 * 80 = 3 * 5 * 16) ∧ (16 * 32 = 512) := by
  decide
#print axioms maxwell_moment_sum_rule

/-- Exact angular means of the free Wick sums (in units 32 R^4, times 160):
shear XX = 6/5, crossed Y1 Y2 = -1/5, diagonal Y1 Y1 = 2/5, and the all-ones combination
(Y1+Y2+Y3)(Y1+Y2+Y3) = 0. So on free Maxwell K = -x/6 < 0 and the trace channel is empty. -/
theorem maxwell_angular_means :
    mean160 (wickAB (coef 0 1) (coef 0 1)) = 160 * 32 * 6 / 5 ∧
    mean160 (wickAB (coef 0 3) (coef 1 3)) = -(160 * 32 * 1 / 5) ∧
    mean160 (wickAB (coef 0 3) (coef 0 3)) = 160 * 32 * 2 / 5 ∧
    mean160 (wickAB (fun p => coef 0 3 p + coef 1 3 p + coef 2 3 p)
                    (fun p => coef 0 3 p + coef 1 3 p + coef 2 3 p)) = 0 ∧
    6 * mean160 (wickAB (coef 0 3) (coef 1 3)) = - mean160 (wickAB (coef 0 1) (coef 0 1)) := by
  decide +kernel
#print axioms maxwell_angular_means

/-! ## G. Controls: dimension counts, the coexistence slopes -/

/-- 4D and 5D: cubes per plaquette, box cost exponents w^2 w^3 and w^2 w^4,
decay after spatial integration, and the weight t^4 against t^-5 and t^-6. -/
theorem control_exponents :
    (2^(4-2) = 4) ∧ (2^(5-2) = 8) ∧ (2 + 3 = 5) ∧ (2 + 4 = 6) ∧ (8 - 3 = 5) ∧ (10 - 4 = 6) ∧
    ((4:Int) - 5 = -1) ∧ ((4:Int) - 6 < -1) := by decide +kernel
#print axioms control_exponents

/-- Two-stiffness weight: b = y (1+E)/(1+kE) lies in [y/k, y] for k > 1, E > 0. -/
theorem twin_slopes_grid :
    ((rng 2 8).all fun k => (rng 1 12).all fun E =>
      decide (1 + E ≤ 1 + k*E) && decide (1 + k*E ≤ k*(1 + E))) = true := by decide +kernel
#print axioms twin_slopes_grid

/-! ## U. The same polynomial identities for all integers (ring normalisation by `grind`) -/

theorem allowance_all (d x p q : Int) :
    q*(2*d - 3*x) + 18*p*d = (2*q + 18*p)*d - 3*q*x := by grind
#print axioms allowance_all

theorem score_all (g x p q : Int) :
    q*(2*(3*g) - 3*x) + 18*p*(3*g) = 3*((3*q + 18*p)*g - q*(x + g)) := by grind
#print axioms score_all

theorem cut_score_all (a b c : Int) :
    3*(a*a + b*b + c*c) - (a+b+c)*(a+b+c) = (a-b)*(a-b) + (a-c)*(a-c) + (b-c)*(b-c) := by grind
#print axioms cut_score_all

theorem comparison_identity_all (k B N : Int) :
    k*(B - N) - 16*(B - N) + 12*B = (k - 4)*B + (16 - k)*N ∧
    4*(B - N) - k*(B - N) + 12*B = (16 - k)*B + (k - 4)*N := by
  constructor <;> grind
#print axioms comparison_identity_all

theorem pressure_algebra_all (q L a b : Int) :
    3*q*(L - 1) = 3*(q*L) - 3*q ∧
    (3*(q*L) + 1)*a - (3*(q*L) - 3*q)*(a - b) = (1 + 3*q)*a + (3*(q*L) - 3*q)*b := by
  constructor <;> grind
#print axioms pressure_algebra_all

theorem swap_square_all (a b : Int) : 2*a*a + 2*b*b - (a + b)*(a + b) = (a - b)*(a - b) := by grind
#print axioms swap_square_all

/-- One internal sign, written out: s = +1 and s = -1. -/
theorem ising_eliminate_all (a b sL sR : Int) :
    (1 + a*sL*1) * (1 + b*1*sR) + (1 + a*sL*(-1)) * (1 + b*(-1)*sR) = 2 * (1 + a*b*sL*sR) := by
  grind
#print axioms ising_eliminate_all

/-- Two arcs, written out over the four sign pairs. -/
theorem ising_two_arcs_all (p1 p2 : Int) :
    2*((1 + p1)*(1 + p2)) - 2*((1 - p1)*(1 - p2)) = 4*(p1 + p2) ∧
    2*((1 + p1)*(1 + p2)) + 2*((1 - p1)*(1 - p2)) = 4*(1 + p1*p2) := by
  constructor <;> grind
#print axioms ising_two_arcs_all

theorem double_traversal_all (a b c d : Int) :
    2 * (qmul (a,b,c,d) (a,b,c,d)).1 = (2*a)*(2*a) - 2 * qnorm2 (a,b,c,d) := by
  simp only [qmul, qnorm2]
  grind
#print axioms double_traversal_all

theorem threshold_all (z e : Int) :
    (z - 2)*(z - 2) - (2 - e)*(2 - e) = (z - e)*(z - (4 - e)) := by grind
#print axioms threshold_all

end Check2517
