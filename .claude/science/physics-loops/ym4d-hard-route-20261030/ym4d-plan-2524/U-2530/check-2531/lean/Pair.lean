/-
Check 2531, file 1 of 2.  The finite algebra behind eq. (2) of
LANE/library/plan-2524-U-astra63.md (row 2530), in dimension four.

WHAT THE KERNEL CHECKS HERE.  Exact integer equalities at fixed integer
momenta ("points").  Each theorem says: at the listed points, the 10 x 10
matrix identity named in its comment holds entry by entry.  The step from
"holds at the Kronecker points" to "holds as a polynomial identity" is a
written lemma in check.md (section 10); it is not in this file.

ENCODING (not the author's: Ward.lean and Contract.lean of row 2530 add
coefficient tables that were reduced by hand).  The ten field components at
one momentum are indexed 0..9.  The matrices are the ones written in the
November release:
  Q      from YM/MS/Landau.lean, `bare`      (QA = i q c, QK = -M A, Qc* = -i q.K, Qc = 0)
  J / b  from YM/MS/City/Lines.lean, `L0`    (AA: M;  cK and Kc: i P q;  first momentum q)
  Δ / l  from YM/MS/Landau.lean, `laplace`   (AK, KA: +δ;  cc*, c*c: -1)
with b = 2 r^4 exp(-r^2 P) > 0, l = (1 + r^2 P) exp(-r^2 P), dl/ds = -b P^2
(`low`, `dotLow`).  The scalars b and l are divided out by hand.

Index: 0..3 = A_0..A_3, 4 = c, 5..8 = K_0..K_3, 9 = c*.

ARITHMETIC.  Only natural numbers are used, so that plain `decide` can
evaluate.  A signed integer is a pair (p, n) with value p - n.  A Gaussian
integer is a pair (real part, imaginary part) of signed integers.
-/
set_option maxRecDepth 100000
set_option maxHeartbeats 0
-- The second point uses the exponent 7^3 = 343; the elaborator folds powers only up to this bound.
set_option exponentiation.threshold 512

namespace C2531

/-- A signed integer (p, n), value p - n.  Kept normal: one side is zero. -/
abbrev S := Nat × Nat
def snorm (a : S) : S := (a.1 - a.2, a.2 - a.1)
def sadd (a b : S) : S := snorm (a.1 + b.1, a.2 + b.2)
def sneg (a : S) : S := (a.2, a.1)
def smul (a b : S) : S := snorm (a.1 * b.1 + a.2 * b.2, a.1 * b.2 + a.2 * b.1)
def seq (a b : S) : Bool := Nat.beq (a.1 + b.2) (b.1 + a.2)
def s0 : S := (0, 0)
def s1 : S := (1, 0)

/-- A Gaussian integer (re, im). -/
abbrev Z2 := S × S
def z0 : Z2 := (s0, s0)
def zre (x : S) : Z2 := (x, s0)
def zim (x : S) : Z2 := (s0, x)
def zadd (x y : Z2) : Z2 := (sadd x.1 y.1, sadd x.2 y.2)
def zmul (x y : Z2) : Z2 :=
  (sadd (smul x.1 y.1) (sneg (smul x.2 y.2)), sadd (smul x.1 y.2) (smul x.2 y.1))
def zeq (x y : Z2) : Bool := seq x.1 y.1 && seq x.2 y.2

/-- A momentum in dimension four, with signed integer components. -/
abbrev Mom := S × S × S × S
def comp (q : Mom) : Nat → S
  | 0 => q.1
  | 1 => q.2.1
  | 2 => q.2.2.1
  | 3 => q.2.2.2
  | _ => s0
def neg (q : Mom) : Mom := (sneg q.1, sneg q.2.1, sneg q.2.2.1, sneg q.2.2.2)
/-- P = q^2. -/
def sq (q : Mom) : S :=
  sadd (sadd (smul q.1 q.1) (smul q.2.1 q.2.1)) (sadd (smul q.2.2.1 q.2.2.1) (smul q.2.2.2 q.2.2.2))
/-- M_ij(q) = P δ_ij - q_i q_j  (release: `precision`). -/
def M (q : Mom) (i j : Nat) : S :=
  sadd (if Nat.beq i j then sq q else s0) (sneg (smul (comp q i) (comp q j)))

def isA (a : Nat) : Bool := Nat.blt a 4
def isK (a : Nat) : Bool := Nat.ble 5 a && Nat.blt a 9
/-- Odd fields: c and K. -/
def odd (a : Nat) : Bool := Nat.beq a 4 || isK a

/-- `T q a k`: the coefficient of field k in Q(field a), at momentum q. -/
def T (q : Mom) (a k : Nat) : Z2 :=
  if isA a then (if Nat.beq k 4 then zim (comp q a) else z0)
  else if Nat.beq a 4 then z0
  else if isK a then (if isA k then zre (sneg (M q (a - 5) k)) else z0)
  else (if isK k then zim (sneg (comp q (k - 5))) else z0)

/-- J^{ab}(q) / b, first endpoint momentum q. -/
def Jh (q : Mom) (a b : Nat) : Z2 :=
  if isA a && isA b then zre (M q a b)
  else if Nat.beq a 4 && isK b then zim (smul (sq q) (comp q (b - 5)))
  else if isK a && Nat.beq b 4 then zim (smul (sq q) (comp q (a - 5)))
  else z0

/-- Δ^{ab} / l.  It does not depend on the momentum. -/
def Dh (_q : Mom) (a b : Nat) : Z2 :=
  if isA a && Nat.beq b (a + 5) then zre s1
  else if isA b && Nat.beq a (b + 5) then zre s1
  else if (Nat.beq a 4 && Nat.beq b 9) || (Nat.beq a 9 && Nat.beq b 4) then zre (sneg s1)
  else z0

def idx : List Nat := [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
def zsum (f : Nat → Z2) : Z2 := idx.foldl (fun s k => zadd s (f k)) z0
def sgn (a : Nat) : Z2 := if odd a then zre (sneg s1) else zre s1
def allab (p : Nat → Nat → Bool) : Bool := idx.all fun a => idx.all fun b => p a b

/-- The value of (L ∘ Q) on the ordered pair φ_a(q) φ_b(-q), where L is a pair
operator with full multiplier L^{ab}(q), and
Q(φ_a(q) φ_b(-q)) = (Qφ_a)(q) φ_b(-q) + (-1)^{|a|} φ_a(q) (Qφ_b)(-q).
Both sums run over all ten fields. -/
def LQ (L : Mom → Nat → Nat → Z2) (q : Mom) (a b : Nat) : Z2 :=
  zadd (zsum fun k => zmul (T q a k) (L q k b))
       (zmul (sgn a) (zsum fun k => zmul (T (neg q) b k) (L q a k)))

/-- [J, Q] = dΔ/ds on every ordered pair, after division by b:
(J Q)(φ_a(q) φ_b(-q)) = -P^2 Δ^{ab}/l.  (Q J of a pair is zero.) -/
def idJQ (J : Mom → Nat → Nat → Z2) (D : Mom → Nat → Nat → Z2) (q : Mom) : Bool :=
  allab fun a b => zeq (LQ J q a b) (zmul (zre (sneg (smul (sq q) (sq q)))) (D q a b))
/-- Q Δ + Δ Q = 0 on every ordered pair:  (Δ Q)(φ_a(q) φ_b(-q)) = 0. -/
def idDQ (D : Mom → Nat → Nat → Z2) (q : Mom) : Bool :=
  allab fun a b => zeq (LQ D q a b) z0
/-- Q^2 = 0 on every field. -/
def idQQ (q : Mom) : Bool :=
  allab fun a b => zeq (zsum fun j => zmul (T q a j) (T q j b)) z0
/-- Graded symmetry of the two multipliers: L^{ab}(q) = (-1)^{|a||b|} L^{ba}(-q). -/
def idSym (q : Mom) : Bool :=
  allab fun a b =>
    zeq (Jh q a b) (zmul (if odd a && odd b then zre (sneg s1) else zre s1) (Jh (neg q) b a)) &&
    zeq (Dh q a b) (zmul (if odd a && odd b then zre (sneg s1) else zre s1) (Dh (neg q) b a))

/-- Kronecker point with base B and digit base g: q_k = B^(g^k), k = 0..3. -/
def kron (B g : Nat) : Mom := ((B, 0), (B ^ g, 0), (B ^ (g * g), 0), (B ^ (g * g * g), 0))
/-- First point: B = 1000, g = 6.  Second point: B = 10007, g = 7. -/
def ptA : Mom := kron 1000 6
def ptB : Mom := kron 10007 7
/-- A small point with mixed signs: q = (3, -5, 7, -11). -/
def ptC : Mom := ((3, 0), (0, 5), (7, 0), (0, 11))

theorem pair_JQ : idJQ Jh Dh ptA = true ∧ idJQ Jh Dh ptB = true ∧ idJQ Jh Dh ptC = true := by
  decide
#print axioms pair_JQ

theorem pair_DQ : idDQ Dh ptA = true ∧ idDQ Dh ptB = true ∧ idDQ Dh ptC = true := by
  decide
#print axioms pair_DQ

theorem Q_square : idQQ ptA = true ∧ idQQ ptB = true ∧ idQQ ptC = true := by
  decide
#print axioms Q_square

theorem pair_symmetry : idSym ptA = true ∧ idSym ptB = true ∧ idSym ptC = true := by
  decide
#print axioms pair_symmetry

/-- Control 1.  Reverse the sign of the two ghost lines of J (cK and Kc).
Then [J, Q] = dΔ/ds fails at the three points. -/
def JhBad (q : Mom) (a b : Nat) : Z2 :=
  if isA a && isA b then zre (M q a b)
  else if Nat.beq a 4 && isK b then zim (sneg (smul (sq q) (comp q (b - 5))))
  else if isK a && Nat.beq b 4 then zim (sneg (smul (sq q) (comp q (a - 5))))
  else z0
theorem control_ghost_line :
    idJQ JhBad Dh ptA = false ∧ idJQ JhBad Dh ptB = false ∧ idJQ JhBad Dh ptC = false := by
  decide
#print axioms control_ghost_line

/-- Control 2.  Give the (c, c*) entries of Δ the sign +1.
Then Q Δ + Δ Q = 0 fails at the three points. -/
def DhBad (_q : Mom) (a b : Nat) : Z2 :=
  if isA a && Nat.beq b (a + 5) then zre s1
  else if isA b && Nat.beq a (b + 5) then zre s1
  else if (Nat.beq a 4 && Nat.beq b 9) || (Nat.beq a 9 && Nat.beq b 4) then zre s1
  else z0
theorem control_source_sign :
    idDQ DhBad ptA = false ∧ idDQ DhBad ptB = false ∧ idDQ DhBad ptC = false := by
  decide
#print axioms control_source_sign

end C2531
