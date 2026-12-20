/-
Check 2513 (FINISH row 2513). Independent kernel checks written by the checker
(Claude Opus 5.5) from its own derivation. Core Lean only, no imports.
No native_decide, no sorry. Every theorem is followed by #print axioms.

Encodings are the checker's own; nothing is copied from the author's files.
-/
namespace Check2513

/-! ## 1. The Hoelder step in the proof of (4) (INPUT I:107)

Displayed claim (I:107): for h >= 0 on a product of two probability spaces,
  int h <= (int sqrt h)^(2/3) * (int_z ||h(.,z)||_2 dnu)^(2/3).
Two-point test: mu = one point, nu = {z1 with mass 1/m, z2 with mass (m-1)/m},
h(z1) = 1, h(z2) = 0. Then int h = int sqrt h = int ||h(.,z)||_2 dnu = 1/m.
Cubing both (positive) sides, the claim reads (1/m)^3 <= (1/m)^4, i.e. m^4 <= m^3.
The corrected step uses (int_z ||h(.,z)||_2^2 dnu)^(1/3) = (1/m)^(1/3); cubed it reads
(1/m)^3 <= (1/m)^2 * (1/m), i.e. m^3 <= m^3 (equality). -/

theorem holderStepFails (m : Nat) (hm : 2 ≤ m) : ¬ (m ^ 4 ≤ m ^ 3) := by
  intro h
  have h1 : m ^ 4 = m ^ 3 * m := Nat.pow_succ m 3
  have h8 : 2 ^ 3 ≤ m ^ 3 := Nat.pow_le_pow_left hm 3
  have h3 : 0 < m ^ 3 := by
    have : (0:Nat) < 2 ^ 3 := by decide
    omega
  rw [h1] at h
  have h4 : m ^ 3 * m ≤ m ^ 3 * 1 := by simpa using h
  have h5 : m ≤ 1 := Nat.le_of_mul_le_mul_left h4 h3
  omega
#print axioms holderStepFails

theorem holderCorrected (m : Nat) : m ^ 3 = m ^ 2 * m := Nat.pow_succ m 2
#print axioms holderCorrected

/-- Exponent bookkeeping of the corrected step, all scaled by 6:
 Hoelder p = 3/2, q = 3 with theta = 1/3: 1/p + 1/q = 1, theta*p = 1/2, (1-theta)*q = 2;
 int sqrt h >= (int h)^(3/2) r^(-1/2); fourth power gives (1-e)^6 r^(-2), i.e. 2 log r - 6 log(1-e). -/
theorem affinityExponents :
    (4 + 2 = 6) ∧ (2 * 3 = 6) ∧ (6 * 2 = 2 * 6) ∧
    (4 * 3 = 2 * 6) ∧ (4 * 1 = 2 * 2) := by decide
#print axioms affinityExponents

/-! ## 2. The SU(2) Haar pairing rule (7), against Dirichlet moments of the 3-sphere

g = (z, w; -conj w, conj z) with (z,w) uniform on S^3. Phase invariance kills every monomial
z^a conj(z)^b w^c conj(w)^d with a != b or c != d; otherwise (|z|^2,|w|^2) is uniform on the
simplex, so E = a! c! / (a+c+1)!. With 2m entries and a = b, c = d one has a + c = m.
Claim (7): E prod g_{i_k j_k} = (1/(m+1)!) sum over perfect matchings of prod eps eps.
Multiplying by (m+1)! the identity to check is
  pairSum m entries = (if a = b and c = d then (-1)^d a! c! else 0). -/

def eps : Bool → Bool → Int
  | false, true => 1
  | true, false => -1
  | _, _ => 0

def picks {α : Type} : List α → List (α × List α)
  | [] => []
  | x :: xs => (x, xs) :: (picks xs).map (fun p => (p.1, x :: p.2))

def sumList : List Int → Int
  | [] => 0
  | x :: xs => x + sumList xs

def pairSum : Nat → List (Bool × Bool) → Int
  | _, [] => 1
  | 0, _ :: _ => 0
  | n + 1, x :: xs =>
      sumList ((picks xs).map (fun p => eps x.1 p.1.1 * eps x.2 p.1.2 * pairSum n p.2))

def fac : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fac n

/-- counts of (z, conj z, w, conj w) among the entries; (row, column) as (Bool, Bool). -/
def counts : List (Bool × Bool) → Nat × Nat × Nat × Nat
  | [] => (0, 0, 0, 0)
  | e :: es =>
    let (a, b, c, d) := counts es
    match e with
    | (false, false) => (a + 1, b, c, d)
    | (true, true) => (a, b + 1, c, d)
    | (false, true) => (a, b, c + 1, d)
    | (true, false) => (a, b, c, d + 1)

def momentScaled (l : List (Bool × Bool)) : Int :=
  let (a, b, c, d) := counts l
  if a = b ∧ c = d then
    (if d % 2 = 0 then (1 : Int) else -1) * (fac a : Int) * (fac c : Int)
  else 0

def allLists : Nat → List (List (Bool × Bool))
  | 0 => [[]]
  | n + 1 =>
    (allLists n).flatMap (fun l =>
      [(false, false) :: l, (false, true) :: l, (true, false) :: l, (true, true) :: l])

def checkPairing (m : Nat) : Bool :=
  (allLists (2 * m)).all (fun l => pairSum m l == momentScaled l)

theorem pairing1 : checkPairing 1 = true := by decide
#print axioms pairing1

set_option maxRecDepth 200000 in
theorem pairing2 : checkPairing 2 = true := by decide
#print axioms pairing2

set_option maxRecDepth 200000 in
theorem pairing3 : checkPairing 3 = true := by decide
#print axioms pairing3

/- Non-vacuity: 4^6 patterns are enumerated; two sample values against the Dirichlet moments
 E[g11 g22 g12 g21] = -E|z|^2|w|^2 = -1/6 = -1/3!  and  E[g11^3 g22^3] = E|z|^6 = 1/4 = 6/4!. -/
set_option maxRecDepth 200000 in
theorem pairingSamples :
    (allLists 6).length = 4096 ∧
    pairSum 2 [(false, false), (true, true), (false, true), (true, false)] = -1 ∧
    pairSum 3 [(false, false), (false, false), (false, false), (true, true), (true, true), (true, true)] = 6 := by
  decide
#print axioms pairingSamples

/-- Bound used after (7) (I:155): (2m-1)!! <= 2^m (m+1)!, for every m. -/
def oddFac : Nat → Nat
  | 0 => 1
  | n + 1 => (2 * n + 1) * oddFac n

theorem oddFacBound (m : Nat) : oddFac m ≤ 2 ^ m * fac (m + 1) := by
  induction m with
  | zero => decide
  | succ n ih =>
    have e1 : oddFac (n + 1) = (2 * n + 1) * oddFac n := rfl
    have e2 : fac (n + 1 + 1) = (n + 2) * fac (n + 1) := rfl
    rw [e1, e2, Nat.pow_succ]
    calc (2 * n + 1) * oddFac n ≤ (2 * n + 1) * (2 ^ n * fac (n + 1)) := Nat.mul_le_mul_left _ ih
      _ ≤ (2 * (n + 2)) * (2 ^ n * fac (n + 1)) := Nat.mul_le_mul_right _ (by omega)
      _ = 2 ^ n * 2 * ((n + 2) * fac (n + 1)) := by
        rw [Nat.mul_assoc 2 (n + 2)]
        ac_rfl
#print axioms oddFacBound

/-! ## 3. Coefficient norm of the Chebyshev polynomials U_l (I:144)

U_0 = 1, U_1 = 2x, U_{l+1} = 2x U_l - U_{l-1}. Coefficient lists, lowest degree first. -/

def addL : List Int → List Int → List Int
  | [], ys => ys
  | xs, [] => xs
  | x :: xs, y :: ys => (x + y) :: addL xs ys

def shift2 (p : List Int) : List Int := 0 :: p.map (fun c => 2 * c)

def chebPair : Nat → List Int × List Int
  | 0 => ([1], [0, 2])
  | n + 1 =>
    let (a, b) := chebPair n
    (b, addL (shift2 b) (a.map (fun c => -c)))

def absSum (p : List Int) : Nat := (p.map Int.natAbs).foldl (· + ·) 0

def checkCheb (L : Nat) : Bool :=
  (List.range (L + 1)).all (fun l => decide (absSum (chebPair l).1 ≤ 3 ^ l))

theorem chebNorm : checkCheb 24 = true := by decide
#print axioms chebNorm

/-- sanity: U_3 = 8x^3 - 4x and U_4 = 16x^4 - 12x^2 + 1. -/
theorem chebSample : (chebPair 3).1 = [0, -4, 0, 8] ∧ (chebPair 4).1 = [1, 0, -12, 0, 16] := by decide
#print axioms chebSample

/-! ## 4. Exponent algebra of (18) and (21) (I:319-358)

Variables: x = C_Q V_L >= 0, v = V_L >= 0, u = x + v. Scaled by 2 (for (18)) and 4 (for (21)).
(18) middle term: (3/2) x - 8u = -(13/2) x - 8v.  Last term: -8u <= -(13/2) x - 8v.
(21) relative error: (1/2)(-(13/2) x - 8v) + 2x = -(5/4) x - 4v.  -/
theorem limitsAlgebra (x v : Int) (hx : 0 ≤ x) :
    (3 * x - 16 * (x + v) = -13 * x - 16 * v) ∧
    (-16 * (x + v) ≤ -13 * x - 16 * v) ∧
    (-13 * x - 16 * v + 8 * x = -5 * x - 16 * v) ∧
    (16 * (x + v) * 2 - 48 * (x + v) = -16 * (x + v)) := by
  refine ⟨by omega, by omega, by omega, by omega⟩
#print axioms limitsAlgebra

/-! ## 5. Thermal coefficient of the free transverse field (I:413-423)

Per term m of the log series: 4 pi * 2/(2 pi m)^3 = 1/(pi^2 m^3) (pi powers stripped: 4*2 = 2^3).
Single period, two polarizations: S = 2 zeta(4)/pi^2 = 2/90 pi^2 = pi^2/45 (Stefan-Boltzmann, 2 polarizations).
Doubled-period cost: 2S - S/8 = (15/8) S = (15/4) zeta(4)/pi^2 = pi^2/24.
Rational identities, cross-multiplied. -/
theorem thermalCoefficients :
    (4 * 2 = 2 ^ 3) ∧ (2 * 45 = 90) ∧ (2 * 8 - 1 = 15) ∧
    (15 * 24 = 8 * 45) ∧ (15 * 24 = 4 * 90) := by decide
#print axioms thermalCoefficients

/-! ## 6. Packing bookkeeping of section 8.2 and the variance threshold of 8.3

Cell side s = 1/(2k^3), strip g = 1/(32k^9), dimension k^2.
(i) removal probability 2 g k^2 / s = 1/(8k^4):  2*k^2*(2*k^3)*(8*k^4) = 32*k^9.
(ii) diameter^2 = k^2 s^2 = (1/(2k^2))^2:  (2*k^2)^2 * k^2 = (2*k^3)^2.
(iii) 3/(4k^4) - 1/(8k^4) >= 1/(2k^4):  6 - 1 >= 4.
(iv) r groups use < 2 r kappa = 1/(4k^4) with kappa = 1/(8 r k^4); rest 1/(2k^4)-1/(4k^4) = 1/(4k^4) >= kappa iff 8r >= 4.
(v) kappa >= 1/(8k^6) iff r <= k^2.
(vi) variance threshold (8k^6)^2 (32k^9)^2 = 65536 k^30. -/
theorem packingBookkeeping (k r : Nat) (hr : 1 ≤ r) (hrk : r ≤ k ^ 2) :
    (2 * k ^ 2 * (2 * k ^ 3) * (8 * k ^ 4) = 32 * k ^ 9) ∧
    ((2 * k ^ 2) ^ 2 * k ^ 2 = (2 * k ^ 3) ^ 2) ∧
    (6 - 1 ≥ 4) ∧ (8 * r ≥ 4) ∧
    (8 * r * k ^ 4 ≤ 8 * k ^ 6) ∧
    ((8 * k ^ 6) ^ 2 * (32 * k ^ 9) ^ 2 = 65536 * k ^ 30) := by
  refine ⟨by grind, by grind, by decide, by omega, ?_, by grind⟩
  have : 8 * r * k ^ 4 ≤ 8 * k ^ 2 * k ^ 4 :=
    Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ hrk)
  have e : 8 * k ^ 2 * k ^ 4 = 8 * k ^ 6 := by grind
  omega
#print axioms packingBookkeeping

/-! ## 7. Noncommuting variation (I:425), own quaternion encoding

Quaternion (re, i, j, k). A = c + s j, B = c + s k, X = i.
Scalar part of (X A - A X) B equals -2 s^2 (polynomial identity in c, s). -/
structure Qt where
  r : Int
  i : Int
  j : Int
  k : Int
deriving DecidableEq

def qm (p q : Qt) : Qt :=
  { r := p.r * q.r - p.i * q.i - p.j * q.j - p.k * q.k,
    i := p.r * q.i + p.i * q.r + p.j * q.k - p.k * q.j,
    j := p.r * q.j - p.i * q.k + p.j * q.r + p.k * q.i,
    k := p.r * q.k + p.i * q.j - p.j * q.i + p.k * q.r }

def qsub (p q : Qt) : Qt := { r := p.r - q.r, i := p.i - q.i, j := p.j - q.j, k := p.k - q.k }

theorem quaternionTable :
    qm ⟨0,1,0,0⟩ ⟨0,0,1,0⟩ = ⟨0,0,0,1⟩ ∧ qm ⟨0,0,1,0⟩ ⟨0,1,0,0⟩ = ⟨0,0,0,-1⟩ ∧
    qm ⟨0,0,0,1⟩ ⟨0,0,0,1⟩ = ⟨-1,0,0,0⟩ := by decide
#print axioms quaternionTable

theorem curlVariation (c s : Int) :
    (qm (qsub (qm ⟨0,1,0,0⟩ ⟨c,0,s,0⟩) (qm ⟨c,0,s,0⟩ ⟨0,1,0,0⟩)) ⟨c,0,0,s⟩).r = -2 * s ^ 2 := by
  simp only [qm, qsub]
  grind
#print axioms curlVariation

/-! ## 8. Oscillator ground state (I:392-395)

With E = e^omega: cosh = (E^2+1)/(2E), sinh = (E^2-1)/(2E), cosh + sinh = E.
Completing the square needs cosh - 1/(cosh + sinh) = sinh, i.e. (E^2+1) - 2 = E^2 - 1;
transition mean x/(cosh+sinh) = e^{-omega} x. And 2(cosh - 1) = (E-1)^2/E. -/
theorem oscillatorAlgebra (E : Int) :
    ((E ^ 2 + 1) - 2 = E ^ 2 - 1) ∧ ((E ^ 2 + 1) + (E ^ 2 - 1) = 2 * E ^ 2) ∧
    ((E ^ 2 + 1) - 2 * E = (E - 1) ^ 2) := by
  refine ⟨by omega, by omega, by grind⟩
#print axioms oscillatorAlgebra

end Check2513
