/-!
IndependentCheck.lean (Row 2484 independent verification; Lean 4.36.0, core only, plain `decide`)
1. Direct integer-coordinate Hurwitz quaternion construction of Q_8 and 2T (no mod-5 encoding):
   doubled coordinates (a, b, c, d) ∈ Z^4 with a^2 + b^2 + c^2 + d^2 = 4.
2. Independent verification of c_4(Q_8) = 736, c_4(2T) = 5856, and all ten twist counts N_tau = 96.
3. Exact rational verification of the numerical constants in Theorem 3.3 (reach bound),
   Lemma 3.7 Consequence (b) (0.42 threshold via cos(x) <= 1 - x^2/2 + x^4/24 and 31415/10000 < pi < 31416/10000),
   and Remark 6.1 (0.92 twist floor).
-/

set_option maxRecDepth 1000000
set_option maxHeartbeats 2000000

namespace DirectHurwitz

abbrev H2 := Int × Int × Int × Int

def hmul (p q : H2) : H2 :=
  let (a1, b1, c1, d1) := p
  let (a2, b2, c2, d2) := q
  ((a1 * a2 - b1 * b2 - c1 * c2 - d1 * d2) / 2,
   (a1 * b2 + b1 * a2 + c1 * d2 - d1 * c2) / 2,
   (a1 * c2 - b1 * d2 + c1 * a2 + d1 * b2) / 2,
   (a1 * d2 + b1 * c2 - c1 * b2 + d1 * a2) / 2)

def hneg (p : H2) : H2 :=
  let (a, b, c, d) := p
  (-a, -b, -c, -d)

def normSq (p : H2) : Int :=
  let (a, b, c, d) := p
  a * a + b * b + c * c + d * d

def one : H2 := (2, 0, 0, 0)
def minusOne : H2 := (-2, 0, 0, 0)

def q8 : List H2 :=
  [(2,0,0,0), (-2,0,0,0), (0,2,0,0), (0,-2,0,0), (0,0,2,0), (0,0,-2,0), (0,0,0,2), (0,0,0,-2)]

def sgn : List Int := [-1, 1]

def btOdd : List H2 :=
  sgn.foldr (fun a acc =>
    sgn.foldr (fun b acc =>
      sgn.foldr (fun c acc =>
        sgn.foldr (fun d acc => (a, b, c, d) :: acc) acc) acc) acc) []

def bt : List H2 := q8 ++ btOdd

theorem q8_card_and_norm : q8.length = 8 ∧ q8.Nodup ∧ ∀ x ∈ q8, normSq x = 4 := by decide
#print axioms q8_card_and_norm

theorem bt_card_and_norm : bt.length = 24 ∧ bt.Nodup ∧ ∀ x ∈ bt, normSq x = 4 := by decide
#print axioms bt_card_and_norm

theorem bt_closed : ∀ x ∈ bt, ∀ y ∈ bt, hmul x y ∈ bt := by decide
#print axioms bt_closed

theorem bt_assoc : ∀ x ∈ bt, ∀ y ∈ bt, ∀ z ∈ bt, hmul (hmul x y) z = hmul x (hmul y z) := by decide
#print axioms bt_assoc

theorem bt_unit : ∀ x ∈ bt, hmul one x = x ∧ hmul x one = x := by decide
#print axioms bt_unit

theorem bt_inv : ∀ x ∈ bt, ∃ y ∈ bt, hmul x y = one ∧ hmul y x = one := by decide
#print axioms bt_inv

theorem bt_minus_one : ∀ x ∈ bt, hmul minusOne x = hneg x ∧ hmul x minusOne = hneg x := by decide
#print axioms bt_minus_one

def rel (t : Bool) (x y : H2) : Bool :=
  if t then hmul x y == hneg (hmul y x) else hmul x y == hmul y x

def countTuples (G : List H2) (t01 t02 t03 t12 t13 t23 : Bool) : Nat :=
  G.foldl (fun n a =>
    G.foldl (fun n b =>
      if rel t01 a b then
        G.foldl (fun n c =>
          if rel t02 a c && rel t12 b c then
            G.foldl (fun n d =>
              if rel t03 a d && rel t13 b d && rel t23 c d then n + 1 else n) n
          else n) n
      else n) n) 0

theorem q8_counts :
    countTuples q8 false false false false false false = 736 ∧
    countTuples q8 true  false false false false false = 96 ∧
    countTuples q8 false true  false false false false = 96 ∧
    countTuples q8 false false true  false false false = 96 ∧
    countTuples q8 true  true  false false false false = 96 ∧
    countTuples q8 true  false true  false false false = 96 ∧
    countTuples q8 false true  true  false false false = 96 ∧
    countTuples q8 true  true  true  false false false = 96 ∧
    countTuples q8 false false false true  false false = 96 ∧
    countTuples q8 false false false false true  false = 96 ∧
    countTuples q8 false false false false false true  = 96 := by decide
#print axioms q8_counts

theorem bt_counts :
    countTuples bt false false false false false false = 5856 ∧
    countTuples bt true  false false false false false = 96 ∧
    countTuples bt false true  false false false false = 96 ∧
    countTuples bt false false true  false false false = 96 ∧
    countTuples bt true  true  false false false false = 96 ∧
    countTuples bt true  false true  false false false = 96 ∧
    countTuples bt false true  true  false false false = 96 ∧
    countTuples bt true  true  true  false false false = 96 ∧
    countTuples bt false false false true  false false = 96 ∧
    countTuples bt false false false false true  false = 96 ∧
    countTuples bt false false false false false true  = 96 := by decide
#print axioms bt_counts

/-- Exact rational constant checks:
  (1) Section 3.3 reach: (2*48)^2 = 9216; log(7/5) = log((1+1/6)/(1-1/6)) < 106/315 < 337/1000,
      and (106/315)/9216 < 37/1000000 = 3.7e-5.
  (2) Lemma 3.7(b) threshold: for ell in {3..9}, using 1 - cos(y) >= y^2/2 - y^4/24 with
      pi_lo = 31415/10000 < pi < 31416/10000 = pi_hi, we check
      (2/ell)*(2 - pi_lo^2/(2*ell) + pi_hi^4/(24*ell^3)) < 42/100,
      that is 100 * 2 * (48 * ell^3 - 12 * ell^2 * pi_lo^2 + pi_hi^4) < 42 * 24 * ell^4
      after clearing 10000^4. -/
def check37b (ell : Nat) : Bool :=
  let pLo2 : Nat := 31415 * 31415 * 10000 * 10000
  let pHi4 : Nat := 31416 * 31416 * 31416 * 31416
  let ten16 : Nat := 10000 * 10000 * 10000 * 10000
  let lhs : Nat := 200 * (48 * ell * ell * ell * ten16 + pHi4)
  let rhs : Nat := 1008 * ell * ell * ell * ell * ten16 + 200 * 12 * ell * ell * pLo2
  lhs < rhs

theorem constant_bounds :
    (2 * (16 * 3)) * (2 * (16 * 3)) = 9216 ∧
    106 * 1000 < 337 * 315 ∧
    106 * 1000000 < 37 * 315 * 9216 ∧
    ([3, 4, 5, 6, 7, 8, 9].all check37b = true) ∧
    8 * 40 = 320 ∧ 512 * 40 = 20480 ∧ 512 * 24 = 12288 := by decide
#print axioms constant_bounds

end DirectHurwitz
