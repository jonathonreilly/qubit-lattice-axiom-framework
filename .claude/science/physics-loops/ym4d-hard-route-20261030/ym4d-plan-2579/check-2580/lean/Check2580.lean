import Std

/- Row 2580, checker's own finite checks. Everything here is exact finite algebra.
   No integral, limit, operator estimate, spectral measure or statement about the
   Wilson law is formalized. The data are explicit vectors and matrices, not the
   exponents used in the author's two files, wherever that was possible. -/
namespace Check2580
open Std Lean.Grind

/-! ### A. Kinematics of (D) at an explicit boost.
p = (5,3,0,0), s = 16, sqrt s = 4, L_p = [[5/4,3/4],[3/4,5/4]] + 1 + 1. The unit
direction n and the number lam are arbitrary. V = 2v and Q = 2k clear denominators:
V = 4 L_p (0,n) = (3 n1, 5 n1, 4 n2, 4 n3). -/
section Kinematics
variable {R : Type} [CommRing R]

theorem half_difference_square (n1 n2 n3 : R) (hn : n1*n1 + n2*n2 + n3*n3 = 1) :
    (3*n1)*(3*n1) - (5*n1)*(5*n1) - (4*n2)*(4*n2) - (4*n3)*(4*n3) = -16 ∧
    5*(3*n1) - 3*(5*n1) = 0 := by grind
#print axioms half_difference_square

/-- (2k)^2 = (2(p-k))^2 = 16 (1 - lam^2), that is k^2 = (p-k)^2 = (1-lam^2) s/4. -/
theorem both_virtualities (n1 n2 n3 lam : R) (hn : n1*n1 + n2*n2 + n3*n3 = 1) :
    (5+lam*(3*n1))*(5+lam*(3*n1)) - (3+lam*(5*n1))*(3+lam*(5*n1))
      - (lam*(4*n2))*(lam*(4*n2)) - (lam*(4*n3))*(lam*(4*n3)) = 16*(1-lam*lam) ∧
    (5-lam*(3*n1))*(5-lam*(3*n1)) - (3-lam*(5*n1))*(3-lam*(5*n1))
      - (lam*(4*n2))*(lam*(4*n2)) - (lam*(4*n3))*(lam*(4*n3)) = 16*(1-lam*lam) := by grind
#print axioms both_virtualities

/-- T(v,v) = J(a,a) with a = (v0, i v), all three spatial components, symmetric J,
T00 = J00, T0i = i J0i, Tij = -Jij, and a.a = v^2 (Minkowski). -/
theorem wick_tensor (u v0 v1 v2 v3 a b1 b2 b3 c11 c12 c13 c22 c23 c33 : R) (hu : u*u = -1) :
    v0*v0*a + 2*v0*(v1*(u*b1) + v2*(u*b2) + v3*(u*b3))
      + (v1*v1*(-c11) + v2*v2*(-c22) + v3*v3*(-c33)
         + 2*(v1*v2*(-c12) + v1*v3*(-c13) + v2*v3*(-c23)))
    = v0*v0*a + 2*(v0*(u*v1)*b1 + v0*(u*v2)*b2 + v0*(u*v3)*b3)
      + ((u*v1)*(u*v1)*c11 + (u*v2)*(u*v2)*c22 + (u*v3)*(u*v3)*c33
         + 2*((u*v1)*(u*v2)*c12 + (u*v1)*(u*v3)*c13 + (u*v2)*(u*v3)*c23)) ∧
    v0*v0 + (u*v1)*(u*v1) + (u*v2)*(u*v2) + (u*v3)*(u*v3)
      = v0*v0 - v1*v1 - v2*v2 - v3*v3 := by grind
#print axioms wick_tensor

/-- Sign of (5.12) on the invariant example dM = p_a p_b dmu with lower indices,
M00 = p0^2, M01 = -p0 p1, M11 = p1^2. A first-order boost p -> p + e B p (e^2 = 0)
changes M by -e (B M + M B), B the exchange of the axes 0 and 1. Integrating the
derivative by parts against the invariant measure gives +(B M + M B), as in (5.12). -/
theorem lower_index_generator (p0 p1 e : R) (he : e*e = 0) :
    (p0+e*p1)*(p0+e*p1) = p0*p0 - e*(2*(-(p0*p1))) ∧
    -((p0+e*p1)*(p1+e*p0)) = -(p0*p1) - e*(p1*p1 + p0*p0) ∧
    (p1+e*p0)*(p1+e*p0) = p1*p1 - e*(2*(-(p0*p1))) := by grind
#print axioms lower_index_generator
end Kinematics

/-! ### B. Explicit transport matrices -/
abbrev Vec := Fin 4 → Rat
def low (x : Vec) : Vec := fun i => if i = 0 then x 0 else - x i
def boost (sgn : Rat) : Fin 4 → Fin 4 → Rat := fun i j =>
  if i.val < 2 ∧ j.val < 2 then (if i = j then 5/4 else sgn * (3/4))
  else if i = j then 1 else 0
def sum4 (f : Fin 4 → Rat) : Rat := f 0 + f 1 + f 2 + f 3
def act (A : Fin 4 → Fin 4 → Rat) (x : Vec) : Vec := fun i => sum4 fun j => A i j * x j
def mul (A B : Fin 4 → Fin 4 → Rat) : Fin 4 → Fin 4 → Rat := fun i k => sum4 fun j => A i j * B j k
def basis (k : Fin 4) : Vec := fun i => if i = k then 1 else 0

/-- Lower-index momentum transforms with the inverse boost. Checked on a basis. -/
theorem lower_transport : ∀ k i : Fin 4,
    low (act (boost 1) (basis k)) i = act (boost (-1)) (low (basis k)) i := by decide +kernel
#print axioms lower_transport

/-- The 00 test at p = (5,3,0,0) pulled back to rest is w w^t, w = L_p^{-1} e_0 =
(5,-3,0,0)/4. Its spatial part is p p^t/s and the squared traceless norm is
(2/3)|p|^4/s^2 = 27/128, not zero. -/
theorem time_component_pullback :
    let w := act (boost (-1)) (basis 0)
    w 0 = 5/4 ∧ w 1 = -3/4 ∧ w 2 = 0 ∧ w 3 = 0 ∧ w 1 * w 1 = 9/16 ∧
    (w 1 * w 1 - (9/16)/3)^2 + ((9/16:Rat)/3)^2 + ((9/16:Rat)/3)^2 = (2/3) * (81/256) := by
  decide +kernel
#print axioms time_component_pullback

/-- Average of the squares of opposite boosts: 17/8 on the boosted plane, 1 on the rest. -/
theorem opposite_boosts : ∀ i j : Fin 4,
    (mul (boost 1) (boost 1) i j + mul (boost (-1)) (boost (-1)) i j) / 2
      = (if i = j then (if i.val < 2 then 17/8 else 1) else 0) := by decide +kernel
#print axioms opposite_boosts

/-- The general inequality behind it: x y = 1 gives x^2 + y^2 - 2 = (x-y)^2. -/
theorem inverse_pair {R : Type} [CommRing R] (x y : R) (h : x*y = 1) :
    x*x + y*y - 2 = (x-y)*(x-y) := by grind
#print axioms inverse_pair

/-! ### C. Fourth moments through the 24 vertices of the 24-cell (times 2) -/
def signs : List Int := [1,-1]
def cell : List (Fin 4 → Int) :=
  ((List.finRange 4).flatMap fun k => signs.map fun e => fun i => if i = k then 2*e else 0) ++
  (signs.flatMap fun a => signs.flatMap fun b => signs.flatMap fun c => signs.map fun d =>
    fun i => if i = 0 then a else if i = 1 then b else if i = 2 then c else d)
def del (a b : Fin 4) : Int := if a = b then 1 else 0

theorem cell_count : cell.length = 24 ∧ cell.all (fun u =>
    u 0 * u 0 + u 1 * u 1 + u 2 * u 2 + u 3 * u 3 = 4) := by decide +kernel
#print axioms cell_count

/-- Sum over the vertices of u_a u_b u_c u_d = 16 (three pairings). After division by
24 * 16 this is the average (1/24)(three pairings), so b_4 = 1/24. -/
theorem cell_moment : ∀ a b c d : Fin 4,
    (cell.map fun u => u a * u b * u c * u d).sum
      = 16 * (del a b * del c d + del a c * del b d + del a d * del b c) := by decide +kernel
#print axioms cell_moment

/-- The same number from the trace alone: diagonal 3b, 4 diagonal and 12 mixed terms. -/
theorem sphere_three (b : Rat) (h : 4*(3*b) + 12*b = 1) : b = 1/24 := by grind
#print axioms sphere_three
theorem sphere_two (b : Rat) (h : 3*(3*b) + 6*b = 1) : b = 1/15 := by grind
#print axioms sphere_two

/-- G = diag(2/15,-2/15,0); its trace; its pairing with diag(1,-1,0) = int g^2 = 4/15;
a = |G|^2/16 = 1/450. -/
theorem angular_matrix :
    (3/15 - 1/15 : Rat) = 2/15 ∧ (2/15 + (-2/15) + (1/15-1/15) : Rat) = 0 ∧
    (2/15 - (-2/15) : Rat) = 4/15 ∧ (3/15 + 3/15 - 2*(1/15) : Rat) = 4/15 ∧
    ((2/15)^2 + (2/15)^2 : Rat)/16 = 1/450 := by decide +kernel
#print axioms angular_matrix

/-! ### D. Wick contraction of the trace pair at explicit unit directions.
F is antisymmetric, I = 1 - 2 n n^t. With n = m/q the identity
  sum F_ab F_cd I_ac I_bd = F^2 - 4 |F n|^2
is multiplied by q^4. It is quadratic in F, so the 21 matrices e_i, e_i + e_j suffice. -/
def anti (c : Fin 6 → Int) : Fin 4 → Fin 4 → Int := fun i j =>
  match i.val, j.val with
  | 0,1 => c 0 | 0,2 => c 1 | 0,3 => c 2 | 1,2 => c 3 | 1,3 => c 4 | 2,3 => c 5
  | 1,0 => -c 0 | 2,0 => -c 1 | 3,0 => -c 2 | 2,1 => -c 3 | 3,1 => -c 4 | 3,2 => -c 5
  | _,_ => 0
def isum (f : Fin 4 → Int) : Int := f 0 + f 1 + f 2 + f 3
def oneContraction (q2 : Int) (m : Fin 4 → Int) (F : Fin 4 → Fin 4 → Int) : Bool :=
  let I : Fin 4 → Fin 4 → Int := fun a c => q2 * del a c - 2 * m a * m c
  isum (fun a => isum fun b => isum fun c => isum fun d => F a b * F c d * I a c * I b d)
    = q2*q2 * isum (fun a => isum fun b => F a b * F a b)
      - 4 * q2 * isum (fun a => isum (fun b => F a b * m b) * isum (fun b => F a b * m b))
def polar (i j : Fin 6) : Fin 6 → Int := fun k => (if k = i then 1 else 0) + (if k = j ∧ i ≠ j then 1 else 0)

theorem one_contraction : ∀ i j : Fin 6,
    oneContraction 4 (fun _ => 1) (anti (polar i j)) = true ∧
    oneContraction 9 (fun k => if k = 0 then 1 else if k = 3 then 0 else 2) (anti (polar i j)) = true ∧
    oneContraction 1 (fun k => if k = 0 then 1 else 0) (anti (polar i j)) = true := by decide +kernel
#print axioms one_contraction

/-- Normalizations. Theta = -F^2/(4 l). Double contraction 2 * (2*16 - 2*4) = 48 per
colour: 48/16 = 3, the release value 3 dim(g)/pi^4. Single contraction 4*2*(-4) with
J = -(F F - F^2/4): 32/16 = 2, so a_0 = 2/pi^2. Then c_0 = a_0 * 2 pi^2 * b_4 / 4 = 1/24. -/
theorem normalizations :
    (2 * (2*16 - 2*4) : Rat)/16 = 3 ∧ (4*2*4 : Rat)/16 = 2 ∧
    (2 * 2 * (1/24) / 4 : Rat) = 1/24 := by decide +kernel
#print axioms normalizations

/-! ### E. Exponents, each side computed from its own integral (base 2 logarithms;
j = log t, i = log R, squared norms written out before taking the root) -/

/-- (5.1): t^12 s^4 d^3p/2p0 on the shell. (5.2): the same power for the lower bin. -/
theorem shear_shell (j : Int) : 12*j + 4*(-2*j) + (-2*j) = 2*j := by omega
#print axioms shear_shell

/-- Rank two. Left squared: (s/4)^2 = t^-4, shell t^-2. Right squared: shell R^-2 and
(|p|^2/s)^2 = (t/R)^4. Twice the claimed exponent -2j + 3(i-j) is the difference. -/
theorem rank_two_gain (i j : Int) :
    (-4*j - 2*j) - (-2*i + 4*(j-i)) = 2*(-2*j + 3*(i-j)) := by omega
#print axioms rank_two_gain
theorem rank_four_gain (i j : Int) : (-2*j) - (-2*i) = 2*(i-j) := by omega
#print axioms rank_four_gain

/-- Each row of the table in 5.6 C against R^3/t, and the sum over j >= 3i. -/
theorem annulus_costs (i j : Int) (h : i ≤ j) :
    4*j + (-2*j + 3*(i-j)) + 0 = 3*i - j ∧
    4*j - 4*j + (i-j) + 2*i = 3*i - j ∧
    4*j - 6*j + 6*i + 4*i - 6*i ≤ 3*i - j := by omega
#print axioms annulus_costs

/-- (5.14): the three domains after the weight t^-2. -/
theorem regulated_costs (i j : Int) :
    (3*i - j) - 2*j = -3*(j-i) ∧ (4*j + j + 3*j - 6*j) - 2*j = 0 ∧
    (4*j + 3*j + j + 2*(-3*j)) - 2*j = 0 := by omega
#print axioms regulated_costs

/-- (5.6): the two errors after division by h^2/(t^2 l^2). In units with t = 2^j, h = 2^-k. -/
theorem calibration_errors (j k al : Int) :
    (4*j - 2*j - 4*0 + (-(2*k) - al)) - (-(2*k) - 2*j) = 4*j - al ∧
    (4*j - 4*j - 4*k) - (-(2*k) - 2*j) = 2*j - 2*k := by omega
#print axioms calibration_errors

/-- An explicit admissible choice in the two-arm estimate: gamma = 1/50, H_c = 25,
H_o = 1200, alpha = 4/5, eta = 17/100. -/
theorem two_arm_parameters :
    ((1 - 1/50) * (25+1) : Rat) > 24 ∧ ((1/50) * (1200+1) : Rat) > 24 ∧
    (1 - 5*(1/50) : Rat) > 4/5 ∧ (4*(1/50) : Rat) < (17/100)/2 := by decide +kernel
#print axioms two_arm_parameters

/-! ### F. Counting -/
def V (w : Nat → Rat) : Nat → Rat
  | 0 => w 0
  | n+1 => V w n + w (n+1)
def lhs (w : Nat → Rat) : Nat → Rat
  | 0 => w 0 / 1
  | n+1 => lhs w n + w (n+1) / ((n:Rat)+2)
def corr (w : Nat → Rat) : Nat → Rat
  | 0 => 0
  | n+1 => corr w n + V w n / (((n:Rat)+1)*((n:Rat)+2))

/-- Abel summation of PLAN 240-245 for every sequence and every N. -/
theorem abel (w : Nat → Rat) (N : Nat) :
    lhs w N = V w N / ((N:Rat)+1) + corr w N := by
  induction N with
  | zero =>
    simp [lhs, V, corr]
    grind
  | succ n ih =>
    have h1 : ((n:Rat)+1) ≠ 0 := by
      have : (0:Rat) ≤ (n:Rat) := by exact_mod_cast Nat.zero_le n
      grind
    have h2 : ((n:Rat)+2) ≠ 0 := by
      have : (0:Rat) ≤ (n:Rat) := by exact_mod_cast Nat.zero_le n
      grind
    have hc : (((n+1 : Nat)):Rat) = (n:Rat)+1 := by push_cast; rfl
    simp only [lhs, V, corr, ih, hc]
    grind
#print axioms abel

/-- Sparse peaks S_i = 4^i at i = 3^k only: every j from 1 to 1093 lies within i/2 of a
peak, so 2^(-4|i-j|) S_i >= 1. The peaks alone satisfy (5.3) up to constants. -/
theorem sparse_cover : ∀ j : Fin 1093, ∃ k : Fin 7,
    4 * (3^k.val - (j.val+1)) + 4 * ((j.val+1) - 3^k.val) ≤ 2 * 3^k.val := by decide +kernel
#print axioms sparse_cover

/-- Clipping at the same level is 1-Lipschitz (used for (5.13)). -/
theorem clip (c x y e : Int) (h1 : x - y ≤ e) (h2 : y - x ≤ e) :
    min c x - min c y ≤ e ∧ min c y - min c x ≤ e := by omega
#print axioms clip

/-- Exceptional indices after (5.13): y meets a bound b, x is below b/2, |x-y| <= e. -/
theorem exception_cost (b x y e : Rat) (hb : 0 ≤ b) (hy : b ≤ y) (hx : 2*x < b)
    (he : y - x ≤ e) : b < 2*e := by grind
#print axioms exception_cost
end Check2580
