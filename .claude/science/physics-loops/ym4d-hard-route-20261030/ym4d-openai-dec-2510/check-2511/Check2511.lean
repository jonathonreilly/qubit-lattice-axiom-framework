/-
Check 2511 (the one check of FINISH row 2510): exact constants that INPUT
(library/prior/openai-dec-methods-astra63.md) uses, derived by the checker.
Written before reading ym4d-openai-dec-2510/check.py; different encodings.
Lean 4.36.0, core only. No native_decide, no sorry.
-/

namespace Check2511

/-! ## (9): three periods on one mesh -/

-- e_b = E + K, e_{2b} = E + K/16, e_{4b} = E + K/256 (a bulk plus a pure m^{-4} term), scaled by 256.
theorem dilation_cancels (E K : Int) :
    17 * (256 * E + 16 * K) - (256 * E + 256 * K) - 16 * (256 * E + K) = 0 := by
  omega
#print axioms dilation_cancels

-- 17/16 - 1 - 16/256 = 0 over the common denominator 256.
theorem dilation_literal : (17 * 16 : Int) - 256 - 16 = 0 := by decide
#print axioms dilation_literal

-- With u_m = b^4 * (integral of e_m): x_j = 2(u_{2b} - u_b), x_{j+1} = 32(u_{4b} - u_{2b}).
theorem x_difference (u1 u2 u4 : Int) :
    2 * (u2 - u1) - 32 * (u4 - u2) = 2 * (17 * u2 - u1 - 16 * u4) := by
  omega
#print axioms x_difference

-- x_{j+1} = (2b/n)^3 * D_{2b}, D_{2b} = 2 n^3 (2b) * (...): factor 8 * 2 * 2 = 32 times b^4.
theorem x_next_factor : (8 * 2 * 2 : Nat) = 32 := by decide
#print axioms x_next_factor

-- Numerator of y_j - y_{j+1}: x(1+x') - x'(1+x) = x - x'.
theorem y_cross (x x' : Int) : x * (1 + x') - x' * (1 + x) = x - x' := by
  simp only [Int.mul_add, Int.mul_one]
  rw [Int.mul_comm x x']
  omega
#print axioms y_cross

-- Local identity: 4 links per plaquette, degree-1 eigenvalue l(l+2) = 3 on the unit 3-sphere,
-- 6 = 4*3/2 plaquette orientations per site.
theorem local_constants : (4 * 3 : Nat) = 12 ∧ (4 * 3 / 2 : Nat) = 6 ∧ (1 * (1 + 2) : Nat) = 3 := by
  decide
#print axioms local_constants

-- From 12 e_m = 72 - G_m (G_m = lambda g_m): the three-period combination.
theorem three_period_local (e1 e2 e4 G1 G2 G4 : Int)
    (h1 : 12 * e1 = 72 - G1) (h2 : 12 * e2 = 72 - G2) (h4 : 12 * e4 = 72 - G4) :
    12 * (17 * e2 - e1 - 16 * e4) = G1 - 17 * G2 + 16 * G4 := by
  omega
#print axioms three_period_local

/-! ## Definitions: P_j <= C_j <= 2 P_j, constant profile -/

-- Scaled by 8: 8 C = 16 P - Q with Q = P_{j+1} and 0 <= Q <= 8 P.
theorem pc_sandwich (P Q : Int) (h0 : 0 ≤ Q) (h1 : Q ≤ 8 * P) :
    8 * P ≤ 16 * P - Q ∧ 16 * P - Q ≤ 16 * P := by
  omega
#print axioms pc_sandwich

-- Constant P = p: 8 C = 8 (2p) - p = 15 p.
theorem constant_profile (p : Int) : 8 * (2 * p) - p = 15 * p := by
  omega
#print axioms constant_profile

/-! ## The sign example of INPUT:546, own integer encoding
pi = (1,1,18)/20, w = (36,54,-5)/18, P_ij = pi_i pi_j (1 + w_i w_j) = Pe i j / (400 * 324). -/

def pw (i : Nat) : Int := if i = 0 then 1 else if i = 1 then 1 else 18
def ww (i : Nat) : Int := if i = 0 then 36 else if i = 1 then 54 else -5
def Pe (i j : Nat) : Int := pw i * pw j * (324 + ww i * ww j)

theorem ex_mean_zero : pw 0 * ww 0 + pw 1 * ww 1 + pw 2 * ww 2 = 0 := by decide
#print axioms ex_mean_zero

theorem ex_positive :
    (List.range 3).all (fun i => (List.range 3).all (fun j => decide (0 < Pe i j))) = true := by
  decide
#print axioms ex_positive

-- marginals: sum_j P_ij = pi_i
theorem ex_marginal :
    (List.range 3).all (fun i => decide (Pe i 0 + Pe i 1 + Pe i 2 = pw i * 324 * 20)) = true := by
  decide
#print axioms ex_marginal

-- returns P_ii / pi_i^2 = Pe i i / (324 pw_i^2): 5 and 10 for the two split cells
theorem ex_return1 : Pe 0 0 = 5 * (324 * (pw 0 * pw 0)) := by decide
#print axioms ex_return1
theorem ex_return2 : Pe 1 1 = 10 * (324 * (pw 1 * pw 1)) := by decide
#print axioms ex_return2

-- merged cell {first, second}: P_AA / pi_A^2 = 29/4 = 1 + (5/2)^2
theorem ex_returnA :
    4 * (Pe 0 0 + Pe 0 1 + Pe 1 0 + Pe 1 1) = 29 * (324 * ((pw 0 + pw 1) * (pw 0 + pw 1))) := by
  decide
#print axioms ex_returnA

-- exp(20 x change of (1)) = 5 * 10 / (29/4)^2 = 800/841 < 1
theorem ex_value : 5 * 10 * (4 * 4) = (800 : Int) ∧ 29 * 29 = (841 : Int) ∧ (800 : Int) < 841 := by
  decide
#print axioms ex_value

-- K^2 <= K on this law: E_pi w^2 = 4662/6480 <= 1
theorem ex_contraction :
    pw 0 * ww 0 * ww 0 + pw 1 * ww 1 * ww 1 + pw 2 * ww 2 * ww 2 ≤ 20 * 324 := by
  decide
#print axioms ex_contraction

/-! ## Masks of two disjoint squares: the 8 flags are a pair (a, b) of 4-bit patterns in [0,16);
a square is intact iff its pattern is 15 (all four edges kept). Run 1 used one list of 256 codes
and hit the default recursion depth of plain decide; this nested form has the same 256 cases. -/

def intactCount (a b : Nat) : Nat := (if a = 15 then 1 else 0) + (if b = 15 then 1 else 0)
def countMasks (k : Nat) : Nat :=
  (List.range 16).foldl (fun s a => s + ((List.range 16).filter (fun b => intactCount a b = k)).length) 0

theorem masks_enum : countMasks 0 = 225 ∧ countMasks 1 = 30 ∧ countMasks 2 = 1 := by
  decide
#print axioms masks_enum

theorem masks_formula : (2^4 - 1) * (2^4 - 1) = 225 ∧ 2 * (2^4 - 1) = 30 ∧ 225 + 30 + 1 = 2^8 := by
  decide
#print axioms masks_formula

/-! ## Shell orders of the three parallel edges: codes c in [0,27) = (c/9, (c/3)%3, c%3). -/

def isPerm3 (c : Nat) : Bool := c / 9 != (c / 3) % 3 && (c / 3) % 3 != c % 3 && c / 9 != c % 3
def firstTwoAre (c x y : Nat) : Bool :=
  (c / 9 == x && (c / 3) % 3 == y) || (c / 9 == y && (c / 3) % 3 == x)

theorem orders_total : ((List.range 27).filter isPerm3).length = 6 := by decide
#print axioms orders_total

theorem orders_pairs :
    ((List.range 27).filter (fun c => isPerm3 c && firstTwoAre c 0 1)).length = 2 ∧
    ((List.range 27).filter (fun c => isPerm3 c && firstTwoAre c 0 2)).length = 2 ∧
    ((List.range 27).filter (fun c => isPerm3 c && firstTwoAre c 1 2)).length = 2 := by
  decide
#print axioms orders_pairs

-- bubble k is the edge set {0,1,2} minus k; two distinct bubbles share an edge, so none are siblings.
theorem bubbles_intersect :
    (List.range 3).all (fun k => (List.range 3).all (fun k' =>
      k == k' || (List.range 3).any (fun e => e != k && e != k'))) = true := by
  decide
#print axioms bubbles_intersect

/-! ## Quaternion group Q8: element 2u + s, unit u in {0:1, 1:i, 2:j, 3:k}, sign s in {0:+, 1:-}.
The 2-dimensional character chi. Constants behind (8): convolution and root conjugation. -/

def umul (u v : Nat) : Nat × Nat :=
  if u = 0 then (0, v) else if v = 0 then (0, u) else
  if u = v then (1, 0) else
  if u = 1 ∧ v = 2 then (0, 3) else if u = 2 ∧ v = 3 then (0, 1) else
  if u = 3 ∧ v = 1 then (0, 2) else if u = 2 ∧ v = 1 then (1, 3) else
  if u = 3 ∧ v = 2 then (1, 1) else (1, 2)

def qmul (x y : Nat) : Nat :=
  2 * (umul (x / 2) (y / 2)).2 + (x % 2 + y % 2 + (umul (x / 2) (y / 2)).1) % 2
def qinv (x : Nat) : Nat := if x / 2 = 0 then x else 2 * (x / 2) + (1 - x % 2)
def chi (x : Nat) : Int := if x = 0 then 2 else if x = 1 then -2 else 0
def Q8 : List Nat := List.range 8
def sumQ (f : Nat → Int) : Int := Q8.foldl (fun s g => s + f g) 0

theorem q8_identity : Q8.all (fun x => qmul 0 x == x && qmul x 0 == x) = true := by decide
#print axioms q8_identity

theorem q8_inverse : Q8.all (fun x => qmul x (qinv x) == 0 && qmul (qinv x) x == 0) = true := by
  decide
#print axioms q8_inverse

theorem q8_assoc :
    Q8.all (fun x => Q8.all (fun y => Q8.all (fun z =>
      qmul (qmul x y) z == qmul x (qmul y z)))) = true := by
  decide
#print axioms q8_assoc

-- i j = k but j i = -k
theorem q8_noncomm : qmul 2 4 = 6 ∧ qmul 4 2 = 7 := by decide
#print axioms q8_noncomm

theorem chi_orth : sumQ (fun g => chi g * chi g) = 8 ∧ sumQ chi = 0 := by decide
#print axioms chi_orth

-- (1/8) sum_h chi(h) chi(h^{-1} g) = chi(g)/2, the 1/(j+1) of a convolution
theorem chi_conv :
    Q8.all (fun g => sumQ (fun h => chi h * chi (qmul (qinv h) g)) == 4 * chi g) = true := by
  decide
#print axioms chi_conv

-- (1/8) sum_g chi(g A g^{-1} B) = chi(A) chi(B)/2, the root conjugation
theorem chi_root :
    Q8.all (fun A => Q8.all (fun B =>
      sumQ (fun g => chi (qmul (qmul (qmul g A) (qinv g)) B)) == 4 * chi A * chi B)) = true := by
  decide
#print axioms chi_root

-- INPUT:548 variance: (1/3) (1/8)^8 Var(chi), Var(chi) = 1, so 1/(3 * 8^8)
theorem q8_variance : 3 * 8^8 = (50331648 : Nat) := by decide
#print axioms q8_variance

/-! ## Off-edges of a unit square in the cubic lattice Z^3: an edge is (lower endpoint, axis). -/

def sqV : List (Int × Int × Int) := [(0,0,0), (1,0,0), (1,1,0), (0,1,0)]
def shiftP (p : Int × Int × Int) (d : Nat) (s : Int) : Int × Int × Int :=
  if d = 0 then (p.1 + s, p.2.1, p.2.2) else if d = 1 then (p.1, p.2.1 + s, p.2.2)
  else (p.1, p.2.1, p.2.2 + s)
def edgesAt (p : Int × Int × Int) : List ((Int × Int × Int) × Nat) :=
  [(p, 0), (p, 1), (p, 2), (shiftP p 0 (-1), 0), (shiftP p 1 (-1), 1), (shiftP p 2 (-1), 2)]
def allEdges : List ((Int × Int × Int) × Nat) := sqV.foldl (fun acc p => acc ++ edgesAt p) []
def dedupL {α : Type} [BEq α] : List α → List α
  | [] => []
  | x :: xs => if xs.contains x then dedupL xs else x :: dedupL xs
def inSq (p : Int × Int × Int) : Bool := sqV.contains p
def bothIn (e : (Int × Int × Int) × Nat) : Bool := inSq e.1 && inSq (shiftP e.1 e.2 1)

theorem offEdges16 :
    (dedupL allEdges).length = 20 ∧
    ((dedupL allEdges).filter bothIn).length = 4 ∧
    ((dedupL allEdges).filter (fun e => !bothIn e)).length = 16 := by
  decide
#print axioms offEdges16

/-! ## The 2x2 example of INPUT:549: R = [[5,2],[2,4]]/7 -/

theorem R_example :
    (5 + 4 : Int) = 9 ∧ (5*5 + 2*2 + 2*2 + 4*4 : Int) = 49 ∧ (5*4 - 2*2 : Int) = 16 ∧ (7 : Int) < 9 := by
  decide
#print axioms R_example

/-! ## The B split identity: 2 sum Y_{j+1} R_j = Y_0^2 - Y_J^2 - sum R_j^2 with R_j = Y_j - Y_{j+1}. -/

theorem split_step (a b : Int) : 2 * (b * (a - b)) = a * a - b * b - (a - b) * (a - b) := by
  simp only [Int.mul_sub, Int.sub_mul]
  rw [Int.mul_comm b a]
  omega
#print axioms split_step

def Ssum (Y : Nat → Int) : Nat → Int
  | 0 => 0
  | J + 1 => Ssum Y J + 2 * (Y (J + 1) * (Y J - Y (J + 1)))

def Rsq (Y : Nat → Int) : Nat → Int
  | 0 => 0
  | J + 1 => Rsq Y J + (Y J - Y (J + 1)) * (Y J - Y (J + 1))

theorem split_telescope (Y : Nat → Int) (J : Nat) :
    Ssum Y J = Y 0 * Y 0 - Y J * Y J - Rsq Y J := by
  induction J with
  | zero => simp only [Ssum, Rsq]; omega
  | succ J ih =>
    simp only [Ssum, Rsq]
    have h := split_step (Y J) (Y (J + 1))
    omega
#print axioms split_telescope

end Check2511
