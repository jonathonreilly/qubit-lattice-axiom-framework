import Mathlib.Algebra.Algebra.Defs
import Mathlib.Algebra.Order.Ring.Pow
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-!
# Row 1770. Finite arithmetic for the straight-block coefficient

The scalar and charged quadratures have different node sets. The six signed totals
are integers in units of S⁻². The scalar endpoints are integers in units of U⁻¹.
The theorems about real values state their mesh and error hypotheses explicitly.
-/

namespace FL2b

def S : ℚ := 2 ^ 40
def U : ℚ := 2 ^ 60

structure Totals where
  side : ℕ
  scalarLow : ℕ
  scalarHigh : ℕ
  traces : List ℤ
  pinned : ℕ

def atOne : Totals :=
  ⟨104, 296123190118480948599088041, 296123190118485204000577255,
    [-12426870602100370918532131901131498, 13194202074528416679746777053990892,
     -1495867148628451632158305117041778, 848365578225419631817359318604984,
     3988256375735755094555344413714587, -4273884559523692036839929228863282],
    6070633983988337643778⟩

def atTwo : Totals :=
  ⟨84, 99769104841496796336461203, 99769104841498540827717509,
    [-2784107117259217237880503405331674, 3037617666820496132070075693875318,
     -474238949309847458392796705727958, 229506948996978585975353805627950,
     821499153255928657547031576431267, -895449345357884401764764716134993],
    2558516305413167030484⟩

def chargedCenter (t : Totals) : ℚ := t.traces.sum / (4 * S^2 * t.side^4)
def pinnedCenter (t : Totals) : ℚ := -(t.pinned : ℚ) / (768 * S * t.side^4)
def circleAt (t : Totals) (x : ℕ) : ℚ := -(45 + x / (U * t.side^4)) / 768

/-- Absolute error budget from the dyadic inverse and vertex acceptance bounds. -/
def inverseError : ℚ := 1585 / (S - 1585)
def vertexError : ℚ := 608 / S
def roundError : ℚ := 49 / S

def errOne (a : ℚ) := 7 * (inverseError * a + vertexError)
def errTwo (a b : ℚ) := ((1 + inverseError)^2 - 1) * a*b +
  vertexError*(a+b) + roundError*(130+roundError)
def errThree (a b c : ℚ) := ((1 + inverseError)^3 - 1) * a*b*c +
  vertexError*(a*b+a*c+b*c) + roundError*(65^2+roundError+65*131)
def errFour (a b c d : ℚ) := ((1 + inverseError)^4 - 1) * a*b*c*d +
  vertexError*(a*b*c+a*b*d+a*c*d+b*c*d) + 2*roundError*131*(65^2+roundError)

def slotErrors : List ℚ :=
  [errOne 280, 2*errTwo 280 9, errTwo 11 11, 2*errThree 11 9 8,
   errThree 12 9 9, errFour 8 8 9 9]
def slotCaps : List ℚ := [2830,14863,367,8273,4936,80578]
def finiteChargeError : ℚ := 27963 / 10^9

theorem six_slot_errors :
    List.Forall₂ (fun e b : ℚ => e * 10^9 < b) slotErrors slotCaps := by
  norm_num [slotErrors, slotCaps, errOne, errTwo, errThree, errFour,
    inverseError, vertexError, roundError, S, List.forall₂_cons]

theorem finite_error_budget :
    slotCaps.sum / (4 * 10^9) < finiteChargeError ∧
    4*32*inverseError/768 < 1/2^31 := by
  norm_num [slotCaps, List.sum_cons, finiteChargeError, inverseError, S]

/-- Four one-coordinate strip errors, applied after the analytic strip estimate. -/
def strip (n : ℕ) (tau height : ℚ) := 8 * height / (tau^n - 1)
def chargeHeight (q c v : ℚ) := (49/4) * q^2 * (v*c + 40^2*c^2)
def chargeStripOne : ℚ := 37181 / 10^9
def chargeStripTwo : ℚ := 5778 / 10^6
def circleStripOne : ℚ := 1 / 2^64
def circleStripTwo : ℚ := 1 / 2^54

theorem strip_budgets :
    strip 104 (5/3) (chargeHeight 54 98000 64) < chargeStripOne ∧
    strip 84 (7/4) (chargeHeight 36 86000 80) < chargeStripTwo ∧
    strip 104 (5/3) (2^9) < circleStripOne ∧
    strip 84 (7/4) (2^10) < circleStripTwo := by
  norm_num [strip, chargeHeight, chargeStripOne, chargeStripTwo, circleStripOne, circleStripTwo]

/-- All endpoints use rationals. In circleAt the minus sign reverses L and H. -/
def lower (t : Totals) (sc ch : ℚ) :=
  circleAt t t.scalarHigh - sc + chargedCenter t - (finiteChargeError + ch)
def upper (t : Totals) (sc ch : ℚ) :=
  circleAt t t.scalarLow + sc + chargedCenter t + (finiteChargeError + ch)

theorem scalar_endpoints :
    -0.06145251266930 ≤ circleAt atOne atOne.scalarHigh - circleStripOne ∧
    circleAt atOne atOne.scalarLow + circleStripOne ≤ -0.06145251266929 ∧
    -0.06085692413716 ≤ circleAt atTwo atTwo.scalarHigh - circleStripTwo ∧
    circleAt atTwo atTwo.scalarLow + circleStripTwo ≤ -0.06085692413715 := by
  norm_num [circleAt, atOne, atTwo, circleStripOne, circleStripTwo, U]

theorem combined_endpoints :
    (-3545983 / 10000000) ≤ lower atOne circleStripOne chargeStripOne ∧
    upper atOne circleStripOne chargeStripOne ≤ (-3544679 / 10000000) ∧
    (-3373590 / 10000000) ≤ lower atTwo circleStripTwo chargeStripTwo ∧
    upper atTwo circleStripTwo chargeStripTwo ≤ (-3257469 / 10000000) := by
  norm_num [lower, upper, chargedCenter, List.sum_cons, circleAt, atOne, atTwo,
    circleStripOne, circleStripTwo, chargeStripOne, chargeStripTwo, finiteChargeError, U, S]

/-- A second route to both combined endpoints uses the four pinned diagonals. -/
theorem matrix_endpoints :
    let center := fun t => pinnedCenter t + chargedCenter t;
    let err₁ := 4*32*inverseError/768 + circleStripOne + finiteChargeError + chargeStripOne;
    let err₂ := 2*(4*32*inverseError/768) + circleStripTwo + finiteChargeError + chargeStripTwo;
    (-3545983 / 10000000) ≤ center atOne - err₁ ∧ center atOne + err₁ ≤ (-3544679 / 10000000) ∧
    (-3373590 / 10000000) ≤ center atTwo - err₂ ∧ center atTwo + err₂ ≤ (-3257469 / 10000000) := by
  norm_num [pinnedCenter, chargedCenter, inverseError, List.sum_cons, atOne, atTwo,
    circleStripOne, circleStripTwo, chargeStripOne, chargeStripTwo, finiteChargeError, S]

/-- The pointwise interval hypotheses can be summed with any nonnegative weights. -/
theorem weighted_bounds {ι : Type*} (nodes : Finset ι) (w lo x hi : ι → ℚ)
    (hw : ∀ i ∈ nodes, 0 ≤ w i)
    (hb : ∀ i ∈ nodes, lo i ≤ x i ∧ x i ≤ hi i) :
    ∑ i ∈ nodes, w i * lo i ≤ ∑ i ∈ nodes, w i * x i ∧
    ∑ i ∈ nodes, w i * x i ≤ ∑ i ∈ nodes, w i * hi i :=
  ⟨Finset.sum_le_sum fun i h => mul_le_mul_of_nonneg_left (hb i h).1 (hw i h),
   Finset.sum_le_sum fun i h => mul_le_mul_of_nonneg_left (hb i h).2 (hw i h)⟩

/-- Inputs for one real coefficient. They identify the computed meshes and bound
their errors. The printed endpoint comparison itself has no hypotheses. -/
structure MeshBounds (t : Totals) (sc ch : ℚ) (neutral charged : ℝ) : Prop where
  neutralLower : (circleAt t t.scalarHigh - sc : ℚ) ≤ neutral
  neutralUpper : neutral ≤ (circleAt t t.scalarLow + sc : ℚ)
  chargedError : |charged - (chargedCenter t : ℝ)| ≤ (finiteChargeError + ch : ℚ)

theorem combine (t : Totals) (sc ch : ℚ) {u v : ℝ} (h : MeshBounds t sc ch u v) :
    (lower t sc ch : ℝ) ≤ u + v ∧ u + v ≤ (upper t sc ch : ℝ) := by
  obtain ⟨hl,hh,hv⟩ := h
  rw [abs_le] at hv
  push_cast [lower, upper] at *
  constructor <;> linarith [hv.1,hv.2]

theorem su2_one {u v : ℝ} (h : MeshBounds atOne circleStripOne chargeStripOne u v) :
    (-3545983 / 10000000) ≤ u + v ∧ u + v ≤ (-3544679 / 10000000) := by
  obtain ⟨ha,hb⟩ := combine _ _ _ h
  constructor
  · exact le_trans (by exact_mod_cast combined_endpoints.1) ha
  · exact le_trans hb (by exact_mod_cast combined_endpoints.2.1)

theorem su2_two {u v : ℝ} (h : MeshBounds atTwo circleStripTwo chargeStripTwo u v) :
    (-3373590 / 10000000) ≤ u + v ∧ u + v ≤ (-3257469 / 10000000) := by
  obtain ⟨ha,hb⟩ := combine _ _ _ h
  constructor
  · exact le_trans (by exact_mod_cast combined_endpoints.2.2.1) ha
  · exact le_trans hb (by exact_mod_cast combined_endpoints.2.2.2)


/-- Finite Neumann polynomial, with the rational inverse mass acting centrally.
The seven Laurent stencils and the constant-coefficient trace are inputs to this route. -/
def neumann {R : Type*} [Ring R] [Algebra ℚ R] (K : R) (M : ℚ) (m : ℕ) : R :=
  M⁻¹ • ∑ j ∈ Finset.range (m+1), (1 - M⁻¹ • K)^j

def seriesPrefix (J : ℕ → ℚ) (m : ℕ) := J 0 + ∑ j ∈ Finset.range m, (J (j+1) - J j)

theorem prefix_eq (J : ℕ → ℚ) (m : ℕ) : seriesPrefix J m = J m := by
  induction m with
  | zero => simp [seriesPrefix]
  | succ m ih => unfold seriesPrefix at *; rw [Finset.sum_range_succ]; linarith

def rho (alpha : ℕ) : ℚ := 1 - 1 / (43008 * (24 + 2*(alpha:ℚ)))
def tailScale (alpha : ℕ) : ℚ := 588 * (43008*23)^4 + (alpha:ℚ)*43008/192
def tail (alpha m : ℕ) : ℚ := tailScale alpha * rho alpha ^ (m+1)

/-- Bernoulli bounds a block of powers without constructing an enormous rational. -/
theorem block_power {n : ℕ} (h : 1 ≤ (n:ℚ)) :
    (1-1/(n:ℚ))^n ≤ 1/2 := by
  have hn : (0:ℚ) < n := by linarith
  have hpos : 0 ≤ 1-1/(n:ℚ) := by
    have : 1/(n:ℚ) ≤ 1 := (div_le_iff₀ hn).2 (by simpa using h)
    linarith
  have hx : 0 ≤ 1/(n:ℚ) := by positivity
  have hb := one_add_mul_le_pow (a := 1/(n:ℚ)) (by linarith) n
  have htwo : (2:ℚ) ≤ (1+1/(n:ℚ))^n := by
    rw [mul_one_div_cancel hn.ne'] at hb
    linarith
  have hprod : (1-1/(n:ℚ))*(1+1/(n:ℚ)) ≤ 1 := by nlinarith [sq_nonneg (1/(n:ℚ))]
  have hp0 := mul_nonneg hpos (add_nonneg zero_le_one hx)
  have hp : ((1-1/(n:ℚ))*(1+1/(n:ℚ)))^n ≤ 1 := by
    simpa using pow_le_pow_left₀ hp0 hprod n
  rw [mul_pow] at hp
  linarith [mul_le_mul_of_nonneg_left htwo (pow_nonneg hpos n)]

/-- At these degrees the printed Neumann remainder is smaller than 2⁻⁶⁰. -/
theorem neumann_tail_cut {alpha n : ℕ} (hn : 1 ≤ (n:ℚ))
    (hr : rho alpha = 1 - 1/(n:ℚ)) (hs : tailScale alpha < 2^90) :
    tailScale alpha * (rho alpha)^(n*150) < 1/2^60 := by
  have hz : 0 ≤ 1-1/(n:ℚ) := by
    have hpos : 0 < (n:ℚ) := by linarith
    exact sub_nonneg.mpr ((div_le_iff₀ hpos).2 (by simpa using hn))
  have h := pow_le_pow_left₀ (pow_nonneg hz n) (block_power hn) 150
  have hcoef : 0 ≤ tailScale alpha := by unfold tailScale; positivity
  rw [hr, pow_mul]
  calc
    _ ≤ tailScale alpha * (1/2)^150 := mul_le_mul_of_nonneg_left h hcoef
    _ < (2:ℚ)^90 * (1/2)^150 := mul_lt_mul_of_pos_right hs (by norm_num)
    _ = _ := by norm_num

theorem neumann_tail_one : tail 1 (43008*26*150-1) < 1/2^60 := by
  apply neumann_tail_cut (n := 43008*26) <;> norm_num [rho, tailScale]

theorem neumann_tail_two : tail 2 (43008*28*150-1) < 1/2^60 := by
  apply neumann_tail_cut (n := 43008*28) <;> norm_num [rho, tailScale]

#print axioms six_slot_errors
#print axioms finite_error_budget
#print axioms strip_budgets
#print axioms scalar_endpoints
#print axioms combined_endpoints
#print axioms matrix_endpoints
#print axioms weighted_bounds
#print axioms combine
#print axioms su2_one
#print axioms su2_two
#print axioms prefix_eq
#print axioms block_power
#print axioms neumann_tail_cut
#print axioms neumann_tail_one
#print axioms neumann_tail_two

namespace Scalar

set_option maxRecDepth 100000
set_option maxHeartbeats 20000000

structure Bounds where
  lo : Nat
  hi : Nat
  deriving Repr

structure Axis where
  plus : Bounds
  minus : Bounds
  w : Bounds

/-- Trigonometric grid unit and scalar grid unit. -/
def C : Nat := 2^49
def U : Nat := 2^60

def axis (c radius : Nat) : Axis :=
  let lo := c - radius
  let hi := min C (c + radius)
  ⟨⟨C + lo, C + hi⟩, ⟨C - hi, C - lo⟩,
   ⟨4*U*(C*C - hi*hi)/(C*C), (4*U*(C*C-lo*lo) + (C*C-1))/(C*C)⟩⟩

def ceilDiv (a b : Nat) : Nat := (a + (b-1)) / b

structure Four (α : Type) where
  a : α
  b : α
  c : α
  d : α

def addB (x y : Bounds) : Bounds := ⟨x.lo+y.lo, x.hi+y.hi⟩

def add4 (x y : Four Bounds) : Four Bounds :=
  ⟨addB x.a y.a, addB x.b y.b, addB x.c y.c, addB x.d y.d⟩

/-- The denominator is eight times twice the sum of the complementary coordinates. -/
def aliasTerm (a b c d a' b' c' d' : Bounds) : Four Bounds :=
  let dl := 16*(a'.lo+b'.lo+c'.lo+d'.lo)
  let dh := 16*(a'.hi+b'.hi+c'.hi+d'.hi)
  let f := fun (x : Bounds) => Bounds.mk (U*x.lo/dh) (ceilDiv (U*x.hi) dl)
  ⟨f a, f b, f c, f d⟩


/-- Choose one sign for an axis. Pass both the numerator interval and its complement. -/
def both (x : Axis) (f : Bounds → Bounds → Four Bounds) :=
  add4 (f x.plus x.minus) (f x.minus x.plus)

def aliases (a b c d : Axis) :=
  both a fun ap am => both b fun bp bm => both c fun cp cm => both d fun dp dm =>
    aliasTerm ap bp cp dp am bm cm dm
def t (alpha : Nat) (s : Bounds) : Bounds :=
  ⟨U^2 / (U+alpha*s.hi), ceilDiv (U^2) (U+alpha*s.lo)⟩

def dot (u v w x : Nat) := u+v+w+x

def node (alpha : Nat) (a b c d : Axis) : Option Bounds :=
  let s := aliases a b c d
  let ta := t alpha s.a
  let tb := t alpha s.b
  let tc := t alpha s.c
  let td := t alpha s.d
  let dl := dot (a.w.lo*ta.lo) (b.w.lo*tb.lo) (c.w.lo*tc.lo) (d.w.lo*td.lo)
  let dh := dot (a.w.hi*ta.hi) (b.w.hi*tb.hi) (c.w.hi*tc.hi) (d.w.hi*td.hi)
  let nl := dot (a.w.lo*ta.lo^2) (b.w.lo*tb.lo^2) (c.w.lo*tc.lo^2) (d.w.lo*td.lo^2)
  let nh := dot (a.w.hi*ta.hi^2) (b.w.hi*tb.hi^2) (c.w.hi*tc.hi^2) (d.w.hi*td.hi^2)
  if a.minus.lo + b.minus.lo + c.minus.lo + d.minus.lo == 0 || dl == 0 then none else
    some ⟨dot ta.lo tb.lo tc.lo td.lo - ceilDiv nh dl,
     min (3*U) (dot ta.hi tb.hi tc.hi td.hi - nl/dh)⟩
def co104 : Nat → Nat
  | 0 => 562949953421312
  | 1 => 562693126920945
  | 2 => 561922881756309
  | 3 => 560639920722986
  | 4 => 558845414434423
  | 5 => 556541000253823
  | 6 => 553728780800170
  | 7 => 550411322029731
  | 8 => 546591650894800
  | 9 => 542273252581809
  | 10 => 537460067331340
  | 11 => 532156486842926
  | 12 => 526367350267924
  | 13 => 520097939794132
  | 14 => 513353975826149
  | 15 => 506141611765902
  | 16 => 498467428398095
  | 17 => 490338427885692
  | 18 => 481762027380931
  | 19 => 472746052257680
  | 20 => 463298728971325
  | 21 => 453428677552698
  | 22 => 443144903742891
  | 23 => 432456790776141
  | 24 => 421374090818273
  | 25 => 409906916068525
  | 26 => 398065729532861
  | 27 => 385861335477201
  | 28 => 373304869569272
  | 29 => 360407788718083
  | 30 => 347181860620282
  | 31 => 333639153022946
  | 32 => 319792022712594
  | 33 => 305653104240471
  | 34 => 291235298394395
  | 35 => 276551760427674
  | 36 => 261615888055844
  | 37 => 246441309232183
  | 38 => 231041869713139
  | 39 => 215431620425035
  | 40 => 199624804643565
  | 41 => 183635844997790
  | 42 => 167479330310485
  | 43 => 151170002286838
  | 44 => 134722742063671
  | 45 => 118152556631420
  | 46 => 101474565141295
  | 47 => 84703985110100
  | 48 => 67856118535294
  | 49 => 50946337932976
  | 50 => 33990072311525
  | 51 => 17002793093693
  | 52 => 0
  | _ => 0
def co84 : Nat → Nat
  | 0 => 562949953421312
  | 1 => 562556285214513
  | 2 => 561375831174701
  | 3 => 559410242273590
  | 4 => 556662267564994
  | 5 => 553135750340022
  | 6 => 548835622751895
  | 7 => 543767898917873
  | 8 => 537939666507980
  | 9 => 531359076832248
  | 10 => 524035333440377
  | 11 => 515978679249736
  | 12 => 507200382219719
  | 13 => 497712719592485
  | 14 => 487528960722123
  | 15 => 476663348516260
  | 16 => 465131079516071
  | 17 => 452948282642537
  | 18 => 440131996638693
  | 19 => 426700146239404
  | 20 => 412671517102006
  | 21 => 398065729532861
  | 22 => 382903211046585
  | 23 => 367205167796326
  | 24 => 350993554915037
  | 25 => 334291045809238
  | 26 => 317121000448207
  | 27 => 299507432692953
  | 28 => 281474976710656
  | 29 => 263048852521561
  | 30 => 244254830726494
  | 31 => 225119196464352
  | 32 => 205668712649956
  | 33 => 185930582543696
  | 34 => 165932411705309
  | 35 => 145702169385013
  | 36 => 125268149405974
  | 37 => 104658930592844
  | 38 => 83903336801684
  | 39 => 63030396607199
  | 40 => 42069302703648
  | 41 => 21049371076225
  | 42 => 0
  | _ => 0

def axisAt (cos : Nat → Nat) (half j : Nat) :=
  axis (cos j) (if j == 0 || j == half then 0 else 1)

/-- Recursive sum over consecutive indices, returning none if any denominator test fails. -/
def sumFrom (f : Nat → Option Bounds) (start : Nat) : Nat → Option Bounds
  | 0 => some ⟨0,0⟩
  | n+1 => do
    let x ← sumFrom f start n
    let y ← f (start+n)
    return addB x y

def reflectWeight (h j : Nat) := if j == 0 || j == h then 1 else 2

/-- Divide 4! by the multiplicity factorials of a sorted four-tuple.
The factors count the length of the equal run ending at each new coordinate. -/
def weight (h i j k m : Nat) :=
  let rj := if i == j then 2 else 1
  let rk := if j == k then rj+1 else 1
  let rm := if k == m then rk+1 else 1
  (24 / (rj*rk*rm)) * reflectWeight h i * reflectWeight h j *
    reflectWeight h k * reflectWeight h m

def entry (cos : Nat → Nat) (alpha h i j k m : Nat) : Option Bounds := do
  if m == 0 then return ⟨0,0⟩
  let f := axisAt cos h
  let x ← node alpha (f i) (f j) (f k) (f m)
  let w := weight h i j k m
  return ⟨w*x.lo,w*x.hi⟩

def slice (cos : Nat → Nat) (alpha h i j : Nat) : Option Bounds :=
  sumFrom (fun k => sumFrom (entry cos alpha h i j k) k (h+1-k)) j (h+1-j)

/-- Join adjacent parts of a sorted row. This lemma lets the kernel discard the
definitional reduction for a part before it checks the next one. -/
def merge (x y : Option Bounds) : Option Bounds := do
  return addB (← x) (← y)

theorem merge_assoc (x y z : Option Bounds) : merge (merge x y) z = merge x (merge y z) := by
  cases x <;> cases y <;> cases z <;> simp [merge, addB, Nat.add_assoc]

theorem sumFrom_append (f : Nat → Option Bounds) (i a b : Nat) :
    sumFrom f i (a+b) = merge (sumFrom f i a) (sumFrom f (i+a) b) := by
  induction b with
  | zero => cases h : sumFrom f i a <;> simp [sumFrom, merge, addB]
  | succ b ih =>
    change merge (sumFrom f i (a+b)) (f (i+(a+b))) = _
    rw [ih, merge_assoc, ← Nat.add_assoc i a b]
    rfl

theorem extend_sum {f : Nat → Option Bounds} {i a b : Nat} {x y : Bounds}
    (hx : sumFrom f i a = some x) (hy : sumFrom f (i+a) b = some y) :
    sumFrom f i (a+b) = some (addB x y) := by
  rw [sumFrom_append, hx, hy]
  rfl

def row (cos : Nat → Nat) (alpha h i : Nat) := sumFrom (slice cos alpha h i) i (h+1-i)
def mesh (cos : Nat → Nat) (alpha h : Nat) := sumFrom (row cos alpha h) 0 (h+1)

/- Each record below gives the side, first index, half-open second-index range,
and two cumulative integers for that row. A separate declaration per band keeps
the kernel within its memory budget. The elaborator proposes the increment.
Reflexivity checks the actual node sum, and extend_sum joins it to the prefix.
The two final equalities compare with the independently specified published totals. -/
open Lean Elab Command in
elab "certify_band " side:num idx:num first:num stop:num low:num high:num : command => do
  let n := side.getNat
  let (i, start, stopAt) := (idx.getNat, first.getNat, stop.getNat)
  unless n == 84 || n == 104 do throwError "unexpected side"
  let (cos, cosName, alpha) := if n == 104 then (co104, ``co104, 1) else (co84, ``co84, 2)
  let h := n/2
  unless i ≤ start && start < stopAt && stopAt ≤ h+1 do throwError "invalid band"
  let cs := mkIdent cosName
  let len := stopAt-start
  let previous := mkIdent (Name.mkSimple s!"prefix{n}_{i}_{start}")
  let name := mkIdent (Name.mkSimple (if stopAt == h+1 then s!"row{n}_{i}" else s!"prefix{n}_{i}_{stopAt}"))
  let statement ← if stopAt == h+1 then
    `(row $cs $(quote alpha) $(quote h) $(quote i) = some ⟨$low, $high⟩)
  else
    `(sumFrom (slice $cs $(quote alpha) $(quote h) $(quote i)) $(quote i) $(quote (stopAt-i)) =
      some ⟨$low, $high⟩)
  let proof ← if start == i then `(by rfl) else do
    let some v := sumFrom (slice cos alpha h i) start len | throwError "invalid scalar denominator"
    `(by exact extend_sum (b := $(quote len)) (y := ⟨$(quote v.lo), $(quote v.hi)⟩) $previous (by rfl))
  elabCommand (← `(theorem $name : $statement := $proof))
  elabCommand (← `(#print axioms $name))

open Lean Elab Tactic in
elab "collect_rows " side:num : tactic => do
  let n := side.getNat
  for i in [0:n/2+1] do
    let name := mkIdent (Name.mkSimple s!"row{n}_{i}")
    let fact := mkIdent (Name.mkSimple s!"checked_{i}")
    evalTactic (← `(tactic|have $fact := $name))
  evalTactic (← `(tactic|simp only [mesh, sumFrom, Nat.reduceAdd, *] <;> rfl))
/-- Machin's alternating sums end at index 32. Index 33 provides the lower endpoint. -/
def atanPartial (d : ℚ) : Nat → ℚ
  | 0 => 0
  | k+1 => atanPartial d k + (-1 : ℚ)^k / ((2*k+1 : ℕ) * d^(2*k+1))

def piLo : ℚ := 314159265358979323845 / 10^20
def piHi : ℚ := 314159265358979323847 / 10^20

theorem machin_bounds :
    piLo < 16 * atanPartial 5 34 - 4 * atanPartial 239 33 ∧
    16 * atanPartial 5 33 - 4 * atanPartial 239 34 < piHi := by
  norm_num [atanPartial, piLo, piHi]

/-- Fold the phase into [0, π/4]. The alternating polynomial uses degree 23
for sine and 24 for cosine. Bound each positive and negative power separately. -/
def phasePoly (odd : Nat) (pos neg : ℚ) (terms : Nat) : ℚ :=
  ((List.range terms).map fun k =>
    let d := 2*k + odd
    if k % 2 == 0 then pos^d / (Nat.factorial d : ℚ)
    else -(neg^d / (Nat.factorial d : ℚ))).sum

def phaseLimits (n j : Nat) : ℚ × ℚ :=
  let sine := 4*j > n
  let odd := if sine then 1 else 0
  let f : ℚ := if sine then 1/2 - (j:ℚ)/n else (j:ℚ)/n
  let a := f * piLo
  let b := f * piHi
  let terms := 13 - odd
  (phasePoly odd a b terms, phasePoly odd b a terms)

/-- A strict sign test on the rational numerator. -/
def pos (q : ℚ) : Bool := match q.num with
  | .ofNat (_+1) => true
  | _ => false

theorem pos_iff (q : ℚ) : pos q = true ↔ 0 < q := by
  rw [← Rat.num_pos]
  unfold pos
  cases q.num with
  | ofNat n => cases n <;> simp
  | negSucc n => simp

def phaseGood (n j v : Nat) : Bool :=
  let p := phaseLimits n j
  let rad : ℚ := 1 / (2 * C)
  pos (p.1 - ((v:ℚ)/C - rad)) && pos (((v:ℚ)/C + rad) - p.2)

theorem phase_interval {n j v : Nat} (h : phaseGood n j v = true) :
    (v:ℚ)/C - 1/(2*(C:ℚ)) < (phaseLimits n j).1 ∧
    (phaseLimits n j).2 < (v:ℚ)/C + 1/(2*(C:ℚ)) := by
  simpa only [phaseGood, Bool.and_eq_true, pos_iff, sub_pos] using h

theorem phase_table_one : (List.range 53).all (fun j => phaseGood 104 j (co104 j)) = true := by with_unfolding_all rfl
theorem phase_table_two : (List.range 43).all (fun j => phaseGood 84 j (co84 j)) = true := by with_unfolding_all rfl

/-- Half a phase unit suffices for the Taylor tail and displacement of the centre. -/
theorem phase_remainder :
    1/(Nat.factorial 25 : ℚ) + (piHi-piLo)/4 < 1/(2*(C:ℚ)) := by
  norm_num [piLo, piHi, C, Nat.factorial]

#print axioms merge_assoc
#print axioms sumFrom_append
#print axioms extend_sum
#print axioms machin_bounds
#print axioms pos_iff
#print axioms phase_interval
#print axioms phase_table_one
#print axioms phase_table_two
#print axioms phase_remainder
certify_band 84 42 42 43 2305843009213693947 2305843009213693955
certify_band 84 41 41 43 184438412419349738824 184438412419350457528
certify_band 84 40 40 43 1253735725752398308232 1253735725752404340536
certify_band 84 39 39 43 4090687347997322258928 4090687347997343739256
certify_band 84 38 38 43 9573963959875331511952 9573963959875384568152
certify_band 84 37 37 43 18576054832026100822304 18576054832026208141296
certify_band 84 36 36 43 31961218054226677797504 31961218054226869042248
certify_band 84 35 35 43 50583440134674357615520 50583440134674670219752
certify_band 84 34 34 43 75284407550608715171528 75284407550609194878472
certify_band 84 33 33 43 106891492974347579489464 106891492974348281008640
certify_band 84 32 32 43 146215759053315195523080 146215759053316183381760
certify_band 84 31 31 43 194049982779109858001448 194049982779111207879688
certify_band 84 30 30 43 251166703627419287285888 251166703627421086146344
certify_band 84 29 29 43 318316298774102869944968 318316298774105217937344
certify_band 84 28 28 43 396225088777943362522248 396225088777946373797824
certify_band 84 27 27 43 485593477151621391760272 485593477151625196263768
certify_band 84 26 26 43 587094127204504440725832 587094127204509185273352
certify_band 84 25 25 43 701370179422976772989624 701370179422982623346736
certify_band 84 24 24 43 829033512454793491549536 829033512454800634389696
certify_band 84 23 23 34 882151645677810247152984 882151645677818249818040
certify_band 84 23 34 43 970663050500493093303000 970663050500501738741216
certify_band 84 22 22 30 847383536094211665628112 847383536094219834096288
certify_band 84 22 30 43 1126803119638525088376304 1126803119638535471726192
certify_band 84 21 21 28 864234725420676774148272 864234725420685545068400
certify_band 84 21 28 43 1297961855432183900981248 1297961855432196286687832
certify_band 84 20 20 26 849482063484105548366800 849482063484114657877984
certify_band 84 20 26 43 1484609664297287721960080 1484609664297302406289208
certify_band 84 19 19 24 798135371496782600248904 798135371496791679123280
certify_band 84 19 24 43 1687177741929326262879256 1687177741929343577953920
certify_band 84 18 18 23 869915025226297870954464 869915025226308257601480
certify_band 84 18 23 34 1818371136860073386556752 1818371136860093032903976
certify_band 84 18 34 43 1906056654253626614317144 1906056654253646933004808
certify_band 84 17 17 21 763934091393030521940792 763934091393040264466464
certify_band 84 17 21 28 1711349369937810467309048 1711349369937830455276560
certify_band 84 17 28 43 2141594990980685442272656 2141594990980709182870624
certify_band 84 16 16 20 823707859428808790483384 823707859428819870444168
certify_band 84 16 20 26 1764212384324675856121848 1764212384324697698884136
certify_band 84 16 26 43 2394098110768771532426392 2394098110768799164082704
certify_band 84 15 15 18 654963339010507675880368 654963339010517163531200
certify_band 84 15 18 23 1634381594744304640466528 1634381594744326469495088
certify_band 84 15 23 34 2576631685280216345199024 2576631685280247707706592
certify_band 84 15 34 43 2663827013269873793442072 2663827013269905844590384
certify_band 84 14 14 17 699788497196819100960760 699788497196829855968704
certify_band 84 14 17 21 1582475822173633686410328 1582475822173656339755984
certify_band 84 14 21 28 2523272418816676704530776 2523272418816709923492496
certify_band 84 14 28 43 2950997401981011688981064 2950997401981048755760944
certify_band 84 13 13 16 745192734997958173701400 745192734997970358598760
certify_band 84 13 16 20 1695820419414419768047976 1695820419414445485130888
certify_band 84 13 20 26 2629608219281341287730632 2629608219281378107009288
certify_band 84 13 26 43 3255779051058927689868504 3255779051058970444073808
certify_band 84 12 12 15 791034436586300511717168 791034436586314314889048
certify_band 84 12 15 18 1583076384642695638812816 1583076384642721604297192
certify_band 84 12 18 23 2555068422431843648923552 2555068422431882366513816
certify_band 84 12 23 34 3491553558333744959905072 3491553558333793459635080
certify_band 84 12 34 43 3578295672480848823813640 3578295672480898026684272
certify_band 84 11 11 13 517297991750980168805032 517297991750990081567560
certify_band 84 11 13 16 1419447025452075941875224 1419447025452101285764472
certify_band 84 11 16 20 2365007955108837423549336 2365007955108876610812088
certify_band 84 11 20 26 3294705597147872907511240 3294705597147923401754504
certify_band 84 11 26 43 3918625618815658753452608 3918625618815715269398712
certify_band 84 10 10 12 545132258005157502040856 545132258005168745645976
certify_band 84 10 12 15 1501991023258785909997384 1501991023258814639574072
certify_band 84 10 15 18 2289707733948118635734136 2289707733948159812644424
certify_band 84 10 18 23 3257266142445278236043064 3257266142445332409467240
certify_band 84 10 23 34 4190329849897226137771944 4190329849897290238900184
certify_band 84 10 34 43 4276803985896396002634216 4276803985896460815265816
certify_band 84 9 9 11 572893074827886173376136 572893074827898943044536
certify_band 84 9 11 13 1266871822374782172288840 1266871822374808883503528
certify_band 84 9 13 16 2163810116479216789657752 2163810116479259315421672
certify_band 84 9 16 20 3104842624903743344064184 3104842624903799992148424
certify_band 84 9 20 26 4030901858014792337199192 4030901858014860473654616
certify_band 84 9 26 43 4652827052091460561685000 4652827052091534795706936
certify_band 84 8 8 10 600479651840347493380984 600479651840362020408872
certify_band 84 8 10 12 1331318301426866239581080 1331318301426896586551192
certify_band 84 8 12 15 2282681795838400092931416 2282681795838448357307848
certify_band 84 8 15 18 3066618100304104199113288 3066618100304165161424440
certify_band 84 8 18 23 4030318722773737545935768 4030318722773811717656360
certify_band 84 8 23 34 4960418017874842603630056 4960418017874926828141432
certify_band 84 8 34 43 5046660584125817162748672 5046660584125902105915792
certify_band 84 7 7 9 627796876858786561821528 627796876858803120391480
certify_band 84 7 9 11 1395405289932547250867688 1395405289932581783245976
certify_band 84 7 11 13 2085330230792827895335016 2085330230792876719997768
certify_band 84 7 13 16 2977827907090108282245800 2977827907090173251795224
certify_band 84 7 16 20 3915020847231388032394520 3915020847231467361673400
certify_band 84 7 20 26 4838008059788491761956824 4838008059788582732445304
certify_band 84 7 26 43 5458254453357345221362696 5458254453357442352698896
certify_band 84 6 6 8 654765116956761254746016 654765116956780168491120
certify_band 84 6 8 10 1458940899868064228828768 1458940899868103594222288
certify_band 84 6 10 12 2185616271608350198765600 2185616271608405773632048
certify_band 84 6 12 15 3132447550816926040313888 3132447550816999892885184
certify_band 84 6 15 18 3913281314408653347718560 3913281314408740105161392
certify_band 84 6 18 23 4873828207166944487359488 4873828207167044628166928
certify_band 84 6 23 34 5801512957918337362495744 5801512957918447657515552
certify_band 84 6 34 43 5887567334872005518666728 5887567334872116538027512
certify_band 84 5 5 6 232322225597957201533352 232322225597964921637560
certify_band 84 5 6 8 1111179000785541507122696 1111179000785575501678312
certify_band 84 5 8 10 1913118543092204779842648 1913118543092259474153960
certify_band 84 5 10 12 2638091266330969386835688 2638091266331040452330264
certify_band 84 5 12 15 3583076205538403705186344 3583076205538493196513560
certify_band 84 5 15 18 4362650100321010419165464 4362650100321112899765384
certify_band 84 5 18 23 5321919548480110565977416 5321919548480226500559368
certify_band 84 5 23 34 6248628556284440027055192 6248628556284566156658680
certify_band 84 5 34 43 6334606993691329695126928 6334606993691456551378904
certify_band 84 4 4 5 240965557754987800457216 240965557754996655016720
certify_band 84 4 5 6 707519453904389001430256 707519453904413806319728
certify_band 84 4 6 8 1583884164848305197342272 1583884164848356609790560
certify_band 84 4 8 10 2383950571619589539354256 2383950571619661861642880
certify_band 84 4 10 12 3107500664720089862252752 3107500664720178691624624
certify_band 84 4 12 15 4050946167650514036338000 4050946167650621415545728
certify_band 84 4 15 18 4829471425922252597632224 4829471425922373036434896
certify_band 84 4 18 23 5787679034811296061935248 5787679034811430013202880
certify_band 84 4 23 34 6713577994683957805099056 6713577994684101985197088
certify_band 84 4 34 43 6799493436455867261677968 6799493436456012170304712
certify_band 84 3 3 4 249525798378113914952384 249525798378124063923928
certify_band 84 3 4 5 733415552552618428600912 733415552552646853280648
certify_band 84 3 5 6 1198736301583300269478896 1198736301583344836075048
certify_band 84 3 6 8 2073119875676669464443552 2073119875676740906828472
certify_band 84 3 8 10 2871701421725895914523664 2871701421725988434735496
certify_band 84 3 10 12 3594126108662082374897456 3594126108662191510564840
certify_band 84 3 12 15 4536355921526262707995424 4536355921526390491853288
certify_band 84 3 15 18 5314054246896853733620608 5314054246896994632767480
certify_band 84 3 18 23 6271425429704084490363248 6271425429704238948290328
certify_band 84 3 23 34 7196686951370114503507312 7196686951370279216920920
certify_band 84 3 34 43 7282552851903006518771528 7282552851903171962253368
certify_band 84 2 2 3 258106415525502852154800 258106415525514445618256
certify_band 84 2 3 4 759263295826183147485248 759263295826215646063264
certify_band 84 2 4 5 1242109826713474327236672 1242109826713525282195008
certify_band 84 2 5 6 1706533150654927294373840 1706533150654994532260800
certify_band 84 2 6 8 2579477910167507386492304 2579477910167601696937648
certify_band 84 2 8 10 3376983451504546461010704 3376983451504661971973072
certify_band 84 2 10 12 4098593915105735210716224 4098593915105867415844336
certify_band 84 2 12 15 5039945360309014144494912 5039945360309165069149584
certify_band 84 2 15 18 5817046853146528191060816 5817046853146692271158496
certify_band 84 2 18 23 6773814856807690795992288 6773814856807868468140640
certify_band 84 2 23 34 7698617052665989369413936 7698617052666177316191856
certify_band 84 2 34 43 7784447271657747043459520 7784447271657935721384448
certify_band 84 1 1 2 266878588460267844380744 266878588460280994508800
certify_band 84 1 2 3 785483592816440297478744 785483592816477248672720
certify_band 84 1 3 4 1285902798134884081849368 1285902798134942080389328
certify_band 84 1 4 5 1768114743741723319670120 1768114743741799885823456
certify_band 84 1 5 6 2231992786319838785785304 2231992786319931721530736
certify_band 84 1 6 8 3104064545368936980318392 3104064545369057109018768
certify_band 84 1 8 10 3900918208920490319749208 3900918208920631723705600
certify_band 84 1 10 12 4622035926663113380563800 4622035926663271526583168
certify_band 84 1 12 15 5562856289511521615764600 5562856289511698524673776
certify_band 84 1 15 18 6339597187692733983699432 6339597187692924072455648
certify_band 84 1 18 23 7296000967945925243757224 7296000967946128944705200
certify_band 84 1 23 34 8220525949269423290417336 8220525949269637277512784
certify_band 84 1 34 43 8306334640440840448217080 8306334640441055167085312
certify_band 84 0 0 1 68624769301621420862176 68624769301623176156026
certify_band 84 0 1 2 336934752998931459479720 336934752998943213881826
certify_band 84 0 2 3 596093700408795380248392 596093700408816009675218
certify_band 84 0 3 4 846179426110432542692704 846179426110461011690538
certify_band 84 0 4 5 1087178900295171685917696 1087178900295207062691674
certify_band 84 0 5 6 1319026462972298537595384 1319026462972339996813602
certify_band 84 0 6 8 1754916021521971695786968 1754916021522023239685530
certify_band 84 0 8 10 2153233677993149412163832 2153233677993208824435386
certify_band 84 0 10 12 2513710058142415533490664 2513710058142481119634170
certify_band 84 0 12 15 2984031384579930009498384 2984031384580002488341442
certify_band 84 0 15 18 3372341525179856873827048 3372341525179934169359746
certify_band 84 0 18 23 3850482517240799006544616 3850482517240881237955898
certify_band 84 0 23 34 4312698669855714807194304 4312698669855800697231154
certify_band 84 0 34 43 4355599417517036779325800 4355599417517122917324842

theorem mesh84 : mesh co84 2 42 = some ⟨atTwo.scalarLow, atTwo.scalarHigh⟩ := by
  collect_rows 84
#print axioms mesh84

certify_band 104 52 52 53 2767011611056432737 2767011611056432745
certify_band 104 51 51 53 221347293599057700040 221347293599058223768
certify_band 104 50 50 53 1504952302811163174528 1504952302811167590640
certify_band 104 49 49 53 4912102877639316957848 4912102877639332761928
certify_band 104 48 48 53 11502146396300796491000 11502146396300835758880
certify_band 104 47 47 53 22331517685227932118408 22331517685228011920872
certify_band 104 46 46 53 38452764746356136695160 38452764746356279621760
certify_band 104 45 45 53 60913571593733825848664 60913571593734060505160
certify_band 104 44 44 53 90755777528177316313144 90755777528177677863944
certify_band 104 43 43 53 129014392210032563461728 129014392210033094240248
certify_band 104 42 42 53 176716605924602592958344 176716605924603343045832
certify_band 104 41 41 53 234880794470513866828928 234880794470514895009560
certify_band 104 40 40 53 304515518135747736739840 304515518135749110859288
certify_band 104 39 39 53 386618514256128328150960 386618514256130126378360
certify_band 104 38 38 53 482175682872826543911400 482175682872828855396856
certify_band 104 37 37 53 592160065014064656878624 592160065014067582885424
certify_band 104 36 36 53 717530813115712605033664 717530813115716259868096
certify_band 104 35 35 53 859232153058543865756672 859232153058548378198024
certify_band 104 34 34 53 1018192337227678151984928 1018192337227683666445568
certify_band 104 33 33 44 1087599714006001752179808 1087599714006007936492224
certify_band 104 33 44 53 1195322587881456381217008 1195322587881463059355104
certify_band 104 32 32 40 1049911347570660146772240 1049911347570666457988096
certify_band 104 32 40 53 1391516029939855769795184 1391516029939863791821352
certify_band 104 31 31 38 1075610317821352004830848 1075610317821358773212840
certify_band 104 31 38 53 1607646612051397442576384 1607646612051407009450096
certify_band 104 30 30 36 1062542548989238065278112 1062542548989245078875072
certify_band 104 30 36 53 1844568014454651972844800 1844568014454663307928664
certify_band 104 29 29 34 1003849816391902923713856 1003849816391909888850376
certify_band 104 29 34 53 2103112541695665379093776 2103112541695678730287304
certify_band 104 28 28 33 1099263617949661408529600 1099263617949669348516416
certify_band 104 28 33 44 2276817565944362850177536 2276817565944377970965264
certify_band 104 28 44 53 2384089997673305311405096 2384089997673320954060664
certify_band 104 27 27 31 971620587186638876707384 971620587186646278515672
certify_band 104 27 31 38 2158173427247717620617096 2158173427247732935739576
certify_band 104 27 38 53 2688286539736380052140424 2688286539736398291238392
certify_band 104 26 26 30 1053281600087092962049160 1053281600087101332549560
certify_band 104 26 30 36 2237375808491210449403016 2237375808491227107765720
certify_band 104 26 36 53 3016463507624866681323032 3016463507624887854714320
certify_band 104 25 25 28 843878173227395645631712 843878173227402745411960
certify_band 104 25 28 33 2088366576778473812655296 2088366576778490333440728
certify_band 104 25 33 44 3262376368525960917419040 3262376368525984860532664
certify_band 104 25 44 53 3369356221910652631105880 3369356221910677112737856
certify_band 104 24 24 27 907195222662813730973952 907195222662821712190376
certify_band 104 24 27 31 2036328736480755463268160 2036328736480772464697960
certify_band 104 24 31 38 3219082085098592644110192 3219082085098617830638504
certify_band 104 24 38 53 3747672745236223555628976 3747672745236251759271424
certify_band 104 23 23 26 972365604764993423011352 972365604765002378467352
certify_band 104 23 26 30 2195136836119273430094776 2195136836119292582112712
certify_band 104 23 30 36 3375303047662313407838360 3375303047662341133887176
certify_band 104 23 36 53 4152092598074001487880240 4152092598074033872061024
certify_band 104 22 22 25 1039318091838080070318928 1039318091838090102857112
certify_band 104 22 25 28 2066088627549715074011776 2066088627549734176229944
certify_band 104 22 28 33 3306200713794529038308352 3306200713794557895146968
certify_band 104 22 33 44 4476584209826566946185504 4476584209826603462903688
certify_band 104 22 44 53 4583265418966304605652576 4583265418966341677035976
certify_band 104 21 21 23 686532689518215151068920 686532689518222223488752
certify_band 104 21 23 26 1869314386007990771387784 1869314386008009138187184
certify_band 104 21 26 30 3089023615357327778333720 3089023615357356586558576
certify_band 104 21 30 36 4266556666985820589077224 4266556666985858158521136
certify_band 104 21 36 53 5041809557342777408842496 5041809557342819728992416
certify_band 104 20 20 22 729236613660055824716392 729236613660063723688904
certify_band 104 20 22 25 1992547311547998165913752 1992547311548018715786408
certify_band 104 20 25 28 3016644638858983765927608 3016644638859013606414376
certify_band 104 20 28 33 4253847180634950509139624 4253847180634990321719112
certify_band 104 20 33 44 5421826927910306759123464 5421826927910354384699784
certify_band 104 20 44 53 5528310585231339079460944 5528310585231387269983216
certify_band 104 19 19 21 772837934167564237985984 772837934167573053342288
certify_band 104 19 21 23 1698442074321568278155488 1698442074321586986773904
certify_band 104 19 23 26 2877961086493885092247424 2877961086493915379055008
certify_band 104 19 26 30 4094643297172587290854608 4094643297172628258591664
certify_band 104 19 30 36 5269579273639810878564192 5269579273639860789219120
certify_band 104 19 36 53 6043319712828142315374040 6043319712828197065960944
certify_band 104 18 18 20 817278257615242626634672 817278257615252459298960
certify_band 104 18 20 22 1799863893758074262686976 1799863893758095145333376
certify_band 104 18 22 25 3059600395898409872041280 3059600395898443725083968
certify_band 104 18 25 28 4081074883232728504395680 4081074883232771862850320
certify_band 104 18 28 33 5315428949869425857937968 5315428949869479398688512
certify_band 104 18 33 44 6481061053758542027671040 6481061053758603528436416
certify_band 104 18 44 53 6587352092601612708396040 6587352092601674783906064
certify_band 104 17 17 19 862494601945366101528416 862494601945377065403096
certify_band 104 17 19 21 1903230446022089091187072 1903230446022112387964520
certify_band 104 17 21 23 2826106189367957193554496 2826106189367990638215704
certify_band 104 17 23 26 4002447673779325371670528 4002447673779370669494744
certify_band 104 17 26 30 5216188966302528387377360 5216188966302584596620168
certify_band 104 17 30 36 6388607559310471355394352 6388607559310536681286296
certify_band 104 17 36 53 7160884998483989055649728 7160884998484059306152408
certify_band 104 16 16 18 908418863563841599542376 908418863563853823809520
certify_band 104 16 18 20 2008395187856580570472200 2008395187856606552792128
certify_band 104 16 20 22 2988018019073855361052824 2988018019073892678959088
certify_band 104 16 22 25 4244303649036221334373384 4244303649036271930008064
certify_band 104 16 25 28 5263251781809249967312072 5263251781809310273913888
certify_band 104 16 28 33 6494868120198848097432744 6494868120198918786421104
certify_band 104 16 33 44 7658249218604971723608008 7658249218605050511305264
certify_band 104 16 44 53 7764355872671774291071464 7764355872671853662698424
certify_band 104 15 15 16 327273873831718644004136 327273873831723437077192
certify_band 104 15 16 18 1550748102835468747193592 1550748102835490417315272
certify_band 104 15 18 20 2648972672698774510799720 2648972672698810120383288
certify_band 104 15 20 22 3627168843811830131150792 3627168843811877213991704
certify_band 104 15 22 25 4881795918583758200104696 4881795918583818708263960
certify_band 104 15 25 28 5899531964969584187675992 5899531964969654505037032
certify_band 104 15 28 33 7129836912480397677313272 7129836912480478472274536
certify_band 104 15 33 44 8292141651731820515854344 8292141651731909475248952
certify_band 104 15 44 53 8398160245911151895535176 8398160245911241443148048
certify_band 104 14 14 15 343090432480203801523240 343090432480209150149472
certify_band 104 14 15 16 1002089490628765352663576 1002089490628780560892816
certify_band 104 14 16 18 2223473444988633574926504 2223473444988665894571808
certify_band 104 14 18 20 3320000975024296981985656 3320000975024343417271600
certify_band 104 14 20 22 4296816817610149386719048 4296816817610207428590720
certify_band 104 14 22 25 5549841158321123172070920 5549841158321194781866448
certify_band 104 14 25 28 6566407242214527582159208 6566407242214609095880304
certify_band 104 14 28 33 7795447685082870264661352 7795447685082962347472624
certify_band 104 14 33 44 8956715718826289389878920 8956715718826389700025072
certify_band 104 14 44 53 9062649563511718689657560 9062649563511819592191008
certify_band 104 13 13 14 359045901976366038245624 359045901976372012018968
certify_band 104 13 14 15 1049668461694243402971880 1049668461694260381750888
certify_band 104 13 15 16 1707487433214203992455496 1707487433214230972044360
certify_band 104 13 16 18 2926856829987669850160200 2926856829987714168068216
certify_band 104 13 18 20 4021751397039663623137368 4021751397039722226528056
certify_band 104 13 20 22 4997240695135179743717480 4997240695135250081981016
certify_band 104 13 22 25 6248726585532748988998904 6248726585532833031937496
certify_band 104 13 25 28 7264170872916314681932488 7264170872916408719240568
certify_band 104 13 28 33 8492000088692560785590136 8492000088692665479387496
certify_band 104 13 33 44 9652276182242824914985864 9652276182242937896075592
certify_band 104 13 44 53 9758128998264829172232568 9758128998264942749621384
certify_band 104 12 12 13 375106945782613766678544 375106945782620446682280
certify_band 104 12 13 14 1097619294219175593818560 1097619294219194568772920
certify_band 104 12 14 15 1786981080140944997311904 1786981080140975136242200
certify_band 104 12 15 16 2443669712280590504092336 2443669712280630780067336
certify_band 104 12 16 18 3661112191395821945840576 3661112191395879778016088
certify_band 104 12 18 20 4754447259366368426629424 4754447259366440707189320
certify_band 104 12 20 22 5728671234528558134857936 5728671234528642272826040
certify_band 104 12 22 25 6978691367072431023264752 6978691367072528996150136
certify_band 104 12 25 28 7993068003187987347969920 7993068003188095401412744
certify_band 104 12 28 33 9219745570906779596940304 9219745570906898389718824
certify_band 104 12 33 44 10379079508992351242119568 10379079508992478378958088
certify_band 104 12 44 53 10484855419065352439857312 10484855419065480176672208
certify_band 104 11 11 12 391237399346764239223680 391237399346771720433656
certify_band 104 11 12 13 1145839108105689946770368 1145839108105711181203848
certify_band 104 11 13 14 1867010771103664284998384 1867010771103697993000840
certify_band 104 11 14 15 2555173959578506767921600 2555173959578551792071032
certify_band 104 11 15 16 3210789182436928701923440 3210789182436983993099352
certify_band 104 11 16 18 4426404291903081974579104 4426404291903155029502408
certify_band 104 11 18 20 5518262646213754210374416 5518262646213841868115560
certify_band 104 11 20 22 6491289872594727124309472 6491289872594826755494184
certify_band 104 11 22 25 7739925217576242697413600 7739925217576356286656040
certify_band 104 11 25 28 8753294211017325355728784 8753294211017449106727352
certify_band 104 11 28 33 9978885867228826243672208 9978885867228960811728824
certify_band 104 11 33 44 11137332320347310169891024 11137332320347453134952696
certify_band 104 11 44 53 11243035837307317180362912 11243035837307460748846096
certify_band 104 10 10 11 407398358014221637170624 407398358014230031552304
certify_band 104 10 11 12 1194217027665289987995600 1194217027665313791164016
certify_band 104 10 12 13 1947400700169737310004416 1947400700169775067210560
certify_band 104 10 13 14 2667308799446944466149760 2667308799446994866801520
certify_band 104 10 14 15 3354343722225282001329840 3354343722225343862254160
certify_band 104 10 15 16 4008949597238326622254752 4008949597238398873219712
certify_band 104 10 16 18 5222848648022390396618720 5222848648022480607112144
certify_band 104 10 18 20 6313322231243374899208400 6313322231243479857957776
certify_band 104 10 20 22 7285228475119072503212400 7285228475119189544257248
certify_band 104 10 22 25 8532568067674209241185312 8532568067674340355497696
certify_band 104 10 25 28 9544995118466941270714208 9544995118467082622557344
certify_band 104 10 28 33 10769572556684378680787040 10769572556684530922431520
certify_band 104 10 33 44 11927190904650854644257808 11927190904651015332192704
certify_band 104 10 44 53 12032826916398476057106336 12032826916398637351669576
certify_band 104 9 9 10 423548656574538578341200 423548656574548018831992
certify_band 104 9 10 11 1242635136708300901886752 1242635136708327639567432
certify_band 104 9 11 12 2027963501421671498920304 2027963501421713870957080
certify_band 104 9 12 13 2779824280881894122350352 2779824280881950637505992
certify_band 104 9 13 14 3498555192918144343704368 3498555192918213661680584
certify_band 104 9 14 15 4184540208581591189851536 4184540208581672103081864
certify_band 104 9 15 16 4838207788242276586272368 4838207788242368004465736
certify_band 104 9 16 18 6050513567292914022673280 6050513567293023582811832
certify_band 104 9 18 20 7139703208908841530447488 7139703208908965973827864
certify_band 104 9 20 22 8110571188239737004605760 8110571188239873631148392
certify_band 104 9 22 25 9356711829376183206669504 9356711829376334013073368
certify_band 104 9 25 28 10368268098969208142524592 10368268098969369256410184
certify_band 104 9 28 33 11591908710940394078966752 11591908710940566149498296
certify_band 104 9 33 44 12748762822841807931072672 12748762822841988493318136
certify_band 104 9 44 53 12854336573952849886796680 12854336573953031058588440
certify_band 104 8 8 9 439646068900604831275160 439646068900615476277920
certify_band 104 8 9 10 1290971131792671129403752 1290971131792701236292992
certify_band 104 8 10 11 2108503719616731063303048 2108503719616778720200080
certify_band 104 8 11 12 2892458735260102391652776 2892458735260165892816064
certify_band 104 8 12 13 3643102259398171274756120 3643102259398249094462112
certify_band 104 8 13 14 4360751376356703882673768 4360751376356794652655536
certify_band 104 8 14 15 5045772628676659256426152 5045772628676761746413504
certify_band 104 8 15 16 5698579720545419472537000 5698579720545532573273296
certify_band 104 8 16 18 6909426052931658337787464 6909426052931789748322688
certify_band 104 8 18 20 7997441088106075467270504 7997441088106221884852800
certify_band 104 8 20 22 8967360149137756988199944 8967360149137915681334912
certify_band 104 8 22 25 10212406018415487637276376 10212406018415660607714304
certify_band 104 8 25 28 11223167840505423939100712 11223167840505607280803888
certify_band 104 8 28 33 12445954398697381623317384 12445954398697575982541232
certify_band 104 8 33 44 13602112369174655511564440 13602112369174858403638256
certify_band 104 8 44 53 13707629439192934997505016 13707629439193138501771240
certify_band 104 7 7 8 455649766084774089790456 455649766084786128243616
certify_band 104 7 8 9 1339103979371759914447368 1339103979371793908324704
certify_band 104 7 9 10 2188825432208102688889656 2188825432208156427281008
certify_band 104 7 10 11 3004947603268131173939192 3004947603268202694609312
certify_band 104 7 11 12 3787658109370406136206424 3787658109370493693219536
certify_band 104 7 12 13 4537200112955338127425336 4537200112955440163037760
certify_band 104 7 13 14 5253871459316643793861096 5253871459316758913946864
certify_band 104 7 14 15 5938022515481756905900056 5938022515481883859161728
certify_band 104 7 15 16 6590053345565082041714840 6590053345565219701860704
certify_band 104 7 16 18 7799584499893873382558968 7799584499894029504036848
certify_band 104 7 18 20 8886542274415383264181816 8886542274415554504400144
certify_band 104 7 20 22 9855607984025203657312216 9855607984025387256341952
certify_band 104 7 22 25 11099670163287837564122568 11099670163288035527898496
certify_band 104 7 25 28 12109718695545125167657128 12109718695545333559991008
certify_band 104 7 28 33 13331738977320914088159512 13331738977321133552537072
certify_band 104 7 33 44 14487272819871521744265464 14487272819871749778357344
certify_band 104 7 44 53 14592739098354779508676344 14592739098355008157332072
certify_band 104 6 6 7 471524863844356412445624 471524863844370068655328
certify_band 104 6 7 8 1386924632766154352831608 1386924632766192848422608
certify_band 104 6 8 9 2268746916640276432828568 2268746916640337197518752
certify_band 104 6 9 10 3117040629312615026795336 3117040629312695790890736
certify_band 104 6 10 11 3931909277376133501661352 3931909277376232256680592
certify_band 104 6 11 12 4713515371650791435193384 4713515371650906398684928
certify_band 104 6 12 13 5462081104443698090712312 5462081104443827675850672
certify_band 104 6 13 14 6177886802861259008155784 6177886802861401797317264
certify_band 104 6 14 15 6861268167561681546088680 6861268167561836269205088
certify_band 104 6 15 16 7512612940664826978396232 7512612940664992493649872
certify_band 104 6 16 18 8720982875790366090649352 8720982875790550201809040
certify_band 104 6 18 20 9807008137080948909498264 9807008137081148238215488
certify_band 104 6 20 22 10775321791503112279657336 10775321791503324040566224
certify_band 104 6 22 25 12018517701010093893183944 12018517701010320096035728
certify_band 104 6 25 28 13027938519012050443592984 13027938519012287125432320
certify_band 104 6 28 33 14249284874149522174834120 14249284874149769976786880
certify_band 104 6 33 44 15404270172957649132435816 15404270172957905536440096
certify_band 104 6 44 53 15509691831406150722097808 15509691831406407742766000
certify_band 104 5 5 6 487250216745449849965952 487250216745465385397112
certify_band 104 5 6 7 1434354785253969221760256 1434354785254012940519320
certify_band 104 5 7 8 2348126635552999867663296 2348126635553068769650792
certify_band 104 5 8 9 3228532591380421306634128 3228532591380512753592360
certify_band 104 5 9 10 4075589497649716732796304 4075589497649828402328872
certify_band 104 5 10 11 4889373978447346599589392 4889373978447476442061032
certify_band 104 5 11 12 5670026154587373747416048 5670026154587519948043784
certify_band 104 5 12 13 6417749610101027950710336 6417749610101188897006216
certify_band 104 5 13 14 7132809194552978707841712 7132809194553152961940456
certify_band 104 5 14 15 7815527699578049260618144 7815527699578235535722088
certify_band 104 5 15 16 8466282057202612774697728 8466282057202809915515272
certify_band 104 5 16 18 9673653512631279347909632 9673653512631495200587656
certify_band 104 5 18 20 10758877689689362638348768 10758877689689593793616152
certify_band 104 5 20 22 11726545742345562258822448 11726545742345805909362680
certify_band 104 5 22 25 12968998492742992547847888 12968998492743250706541624
certify_band 104 5 25 28 13977881128728876896161424 13977881128729145576936232
certify_band 104 5 28 33 15198649993147925726903296 15198649993148205568733768
certify_band 104 5 33 44 16353165515783895417132960 16353165515784183888717992
certify_band 104 5 44 53 16458548976640856145868232 16458548976641145235855432
certify_band 104 4 4 5 502830774624227571082608 502830774624245281550544
certify_band 104 4 5 6 1481377344158889873361488 1481377344158939640905968
certify_band 104 4 6 7 2426906062141106265908624 2426906062141184584877552
certify_band 104 4 7 8 3339314421020985997743104 3339314421021089791999680
certify_band 104 4 8 9 4218536372310644163193728 4218536372310770735807280
certify_band 104 4 9 10 5064561029458742075668320 5064561029458889058953936
certify_band 104 4 10 11 5877441900626732109201760 5877441900626897418388624
certify_band 104 4 11 12 6657299949203868258614512 6657299949204050051450816
certify_band 104 4 12 13 7404322906509777969881888 7404322906509974612282720
certify_band 104 4 13 14 8118762486123146186784544 8118762486123356223417136
certify_band 104 4 14 15 8800930559285869780653232 8800930559286091910807104
certify_band 104 4 15 16 9451194938935508942164976 9451194938935741999320432
certify_band 104 4 16 18 10657738376097612784254816 10657738376097864649481248
certify_band 104 4 18 20 11742298754423259237401232 11742298754423526475611360
certify_band 104 4 20 22 12709432167772683305878896 12709432167772963091652336
certify_band 104 4 22 25 13951269833489369323085440 13951269833489663671782528
certify_band 104 4 25 28 14959707263881538122768304 14959707263881843029214832
certify_band 104 4 28 33 16179998623669470908691792 16179998623669787009959616
certify_band 104 4 33 44 17334125897828898468211264 17334125897829223221925104
certify_band 104 4 44 53 17439477800800488609215768 17439477800800813982774256
certify_band 104 3 3 4 518315294202764116429520 518315294202784316587928
certify_band 104 3 4 5 1528081722119334303338976 1528081722119391020573448
certify_band 104 3 5 6 2505174644720899894318128 2505174644720989046218776
certify_band 104 3 6 7 3449451791289713509998640 3449451791289831509939704
certify_band 104 3 7 8 4360779254562800176877024 4360779254562943886311496
certify_band 104 3 8 9 5239064093468347150379200 5239064093468513824837688
certify_band 104 3 9 10 6084272853716030817131920 6084272853716218052126984
certify_band 104 3 10 11 6896440320011211589956800 6896440320011417272445288
certify_band 104 3 11 12 7675672002532787746639008 7675672002533010012429208
certify_band 104 3 12 13 8422142890989933953519984 8422142890990171151067896
certify_band 104 3 13 14 9136094173703332176043744 9136094173703582836239048
certify_band 104 3 14 15 9817828995353411428336896 9817828995353674239424376
certify_band 104 3 15 16 10467707898577486800245040 10467707898577760586744344
certify_band 104 3 16 18 11673600305065030711165776 11673600305065323381850008
certify_band 104 3 18 20 12757639105834766478410912 12757639105835074577669480
certify_band 104 3 20 22 13724352634345329534147280 13724352634345650222121048
certify_band 104 3 22 25 14965707456125372696362512 14965707456125707990379672
certify_band 104 3 25 28 15973795543061212840743392 15973795543061558720553784
certify_band 104 3 28 33 17193712354071445438352064 17193712354071802539762184
certify_band 104 3 33 44 18347535212319826124043552 18347535212320191895713560
certify_band 104 3 44 53 18452862378318345565139016 18452862378318711957810480
certify_band 104 2 2 3 533818120170437472192576 533818120170460460898024
certify_band 104 2 3 4 1574723036672959399608096 1574723036673023965880248
certify_band 104 2 4 5 2583257698390680779285760 2583257698390782218987240
certify_band 104 2 5 6 3559293853765469771465392 3559293853765603923743480
certify_band 104 2 6 7 4502662657923854520151888 4502662657924017737847016
certify_band 104 2 7 8 5413206785973283034811792 5413206785973472133078712
certify_band 104 2 8 9 6290813330912281985618816 6290813330912494184703976
certify_band 104 2 9 10 7135432151950165911418048 7135432151950398780060264
certify_band 104 2 10 11 7947084240066478813821872 7947084240066730218194616
certify_band 104 2 11 12 8725863757194016952993424 8725863757194285012691080
certify_band 104 2 12 13 9471936361966168432399664 9471936361966451483296280
certify_band 104 2 13 14 10185535553134477546060608 10185535553134774109079608
certify_band 104 2 14 15 10866958113011046021753376 10866958113011354777021416
certify_band 104 2 15 16 11516559292968261283740704 11516559292968581049182728
certify_band 104 2 16 18 12721982866672494857102928 12721982866672833561380888
certify_band 104 2 18 20 13805646242541338971330784 13805646242541693144117640
certify_band 104 2 20 22 14772057655973601225121616 14772057655973968016203224
certify_band 104 2 22 25 16013065182266174059057184 16013065182266555487000952
certify_band 104 2 25 28 17020902075604653526777376 17020902075605045560566184
certify_band 104 2 28 33 18240549645006711504672432 18240549645007114779072600
certify_band 104 2 33 44 19394153742228584619948160 19394153742228996577355608
certify_band 104 2 44 53 19499463135293570592828360 19499463135293983172055304
certify_band 104 1 1 2 549539401324041765596672 549539401324067769247296
certify_band 104 1 2 3 1621784434802791819314976 1621784434802864993557552
certify_band 104 1 3 4 2661815448034249217666448 2661815448034364250421456
certify_band 104 1 4 5 3669601234467569171914368 3669601234467721296970224
certify_band 104 1 5 6 4644995740662631474211264 4644995740662816482159520
certify_band 104 1 6 7 5587813649748020709711568 5587813649748234915950848
certify_band 104 1 7 8 6497883169465354352129488 6497883169465594543396784
certify_band 104 1 8 9 7375079096058649744524320 7375079096058913119430752
certify_band 104 1 9 10 8219341040529781105498480 8219341040530065216243280
certify_band 104 1 10 11 9030681543320977210616896 9030681543321279910771328
certify_band 104 1 11 12 9809187829110202586172752 9809187829110521985498320
certify_band 104 1 12 13 10555019863112814969092432 10555019863113149395700240
certify_band 104 1 13 14 11268406459842676128517904 11268406459843024097118176
certify_band 104 1 14 15 11949640531261070998588560 11949640531261431184516512
certify_band 104 1 15 16 12599074113813341769795664 12599074113813712987073424
certify_band 104 1 16 18 13804214848361937578376688 13804214848362327767630672
certify_band 104 1 18 20 14887651811106882673409216 14887651811107288355386016
certify_band 104 1 20 22 15853881069190715470564096 15853881069191133788663472
certify_band 104 1 22 25 17094679247919257345532080 17094679247919690319288976
certify_band 104 1 25 28 18102364755271223078985472 18102364755271666670793440
certify_band 104 1 28 33 19321850092405516528135424 19321850092405971372075280
certify_band 104 1 33 44 20475322401301638037344560 20475322401302101572094496
certify_band 104 1 44 53 20580621088898396066692064 20580621088898860223753608
certify_band 104 0 0 1 140751364588072549263668 140751364588075959328854
certify_band 104 0 1 2 692873387325324573669940 692873387325347640154078
certify_band 104 0 2 3 1228825079077419729191372 1228825079077460278525590
certify_band 104 0 3 4 1748693856379343714026740 1748693856379399750929318
certify_band 104 0 4 5 2252461103245458125185412 2252461103245527860933678
certify_band 104 0 5 6 2740050771544846934285300 2740050771544928790684614
certify_band 104 0 6 7 3211367411981705994365316 3211367411981798591562382
certify_band 104 0 7 8 3666322681353881008803692 3666322681353983144900078
certify_band 104 0 8 9 4104851901134208474024972 4104851901134319102560438
certify_band 104 0 9 10 4526923148593674779330764 4526923148593792987113006
certify_band 104 0 10 11 4932541270674145250529620 4932541270674270237924350
certify_band 104 0 11 12 5321748712595103383762588 5321748712595234447609126
certify_band 104 0 12 13 5694624500018901835806932 5694624500019038355202238
certify_band 104 0 13 14 6051282253524527671133116 6051282253524669095287094
certify_band 104 0 14 15 6391867779557362751650572 6391867779557508590119350
certify_band 104 0 15 16 6716556557125961670288692 6716556557126111484708414
certify_band 104 0 16 18 7319079655484693333789468 7319079655484849960354014
certify_band 104 0 18 20 7860760304296568870957180 7860760304296731030604278
certify_band 104 0 20 22 8343844499883299880808828 8343844499883466527502406
certify_band 104 0 22 25 8964208616753161363315940 8964208616753333174507174
certify_band 104 0 25 28 9468026083370087890251244 9468026083370263404553774
certify_band 104 0 28 33 10077741655719093161082140 10077741655719272539280982
certify_band 104 0 33 44 10654455800972173853500300 10654455800972356111482062
certify_band 104 0 44 53 10707103357038027426622184 10707103357038209875059502

theorem mesh104 : mesh co104 1 52 = some ⟨atOne.scalarLow, atOne.scalarHigh⟩ := by
  collect_rows 104
#print axioms mesh104


end Scalar
end FL2b

set_option Elab.async false
set_option maxRecDepth 100000
set_option maxHeartbeats 6000000
/-! ## Constant Laurent traces for the first Neumann polynomial

Directions are 0 through 3. Bit 0 is the first coordinate. We keep 64 row labels
and leave the 15 tree rows empty. Each slot is an integer in units of 1/D.
The factors of i in K₁, V₀ and V₂ are applied in the final signed traces.
-/
namespace FL2b.Laurent

def D : ℤ := 2 * 192^2

structure Jet where
  c : ℤ
  u : ℤ
  uu : ℤ
  deriving Inhabited

def Jet.add (x y : Jet) : Jet := ⟨x.c+y.c, x.u+y.u, x.uu+y.uu⟩
def Jet.neg (x : Jet) : Jet := ⟨-x.c,-x.u,-x.uu⟩

structure Occ where
  link : Nat
  disp : ℤ
  dx : ℤ
  sign : ℤ
  angle : Jet
  deriving Inhabited

def bit (r j : Nat) : Nat := (r / 2^j) % 2
def flipBit (r j : Nat) := r ^^^ (2^j)
def character (r j : Nat) : ℤ := if bit r j == 0 then 1 else -1

/-- The seven nonzero high aliases in (9), after multiplication by 192. -/
def lift (alpha r j : Nat) (z₁ : ℤ) : Jet :=
  if j != 1 then ⟨0,0,0⟩ else
  let x := character r 0
  let y := character r 2
  let z := character r 3
  let high := 6*(x+y+z) + 3*(x*y+x*z+y*z) + 2*x*y*z
  ⟨96, 48*z₁, 12*z₁^2 + (if alpha == 1 then 125 else 77) - high⟩

/-- offset = 4 denotes the unshifted base. A cell displacement is packed
as d₀ + 17d₁ + 17²d₂ + 17³d₃. The lemma below checks the zero test. -/
def occurrence (alpha r offset j : Nat) (sign : ℤ) : Occ :=
  let shifted := offset < 4
  let c := if shifted then flipBit r offset else r
  let crosses := shifted && bit r offset == 1
  let dx := if crosses && offset == 0 then 1 else 0
  let a := lift alpha c j ((bit r 0 : ℤ) + if offset == 0 then 1 else 0)
  ⟨4*c+j, if crosses then (17:ℤ)^offset else 0, dx, sign, if sign == 1 then a else a.neg⟩

theorem packed_zero {a b c d : ℤ}
    (ha : -4 ≤ a ∧ a ≤ 4) (hb : -4 ≤ b ∧ b ≤ 4)
    (hc : -4 ≤ c ∧ c ≤ 4) (hd : -4 ≤ d ∧ d ≤ 4) :
    a + 17*b + 289*c + 4913*d = 0 ↔ a=0 ∧ b=0 ∧ c=0 ∧ d=0 := by
  constructor
  · intro h; omega
  · rintro ⟨rfl,rfl,rfl,rfl⟩; rfl

structure Coeff where
  k : ℤ
  k₁ : ℤ
  k₂ : ℤ
  v₀ : ℤ
  v₁ : ℤ
  v₂ : ℤ
  u₂ : ℤ
  deriving Inhabited

def Coeff.add (x y : Coeff) : Coeff :=
  ⟨x.k+y.k,x.k₁+y.k₁,x.k₂+y.k₂,x.v₀+y.v₀,x.v₁+y.v₁,x.v₂+y.v₂,x.u₂+y.u₂⟩

structure Entry where
  col : Nat
  disp : ℤ
  v : Coeff
  deriving Inhabited

def free (link : Nat) : Bool := (link/4) / 2^(link%4) != 0

/-- Insert into the sparse row, merging equal columns and Laurent powers. -/
def insert (x : Entry) : List Entry → List Entry
  | [] => [x]
  | y :: ys => if x.col == y.col && x.disp == y.disp then
      {y with v := x.v.add y.v} :: ys else y :: insert x ys

def face (alpha r mu nu atPos : Nat) : List Entry :=
  let word := [occurrence alpha r 4 mu 1, occurrence alpha r mu nu 1,
    occurrence alpha r nu mu (-1), occurrence alpha r 4 nu (-1)]
  let row := word[atPos]!
  let flux := word.foldl (fun s o => s.add o.angle) (⟨0,0,0⟩ : Jet)
  word.zipIdx.filterMap fun (col,j) => Id.run do
    if !free col.link then return none
    if atPos == j then
      return some ⟨col.link,0,⟨D,0,0,0,0,0,2*(2*flux.c*flux.uu-flux.u^2)⟩⟩
    let lo := min atPos j
    let hi := max atPos j
    let l := word.zipIdx.foldl (fun s (o,k) =>
      if k == lo || k == hi then s else
      s.add (if lo < k && k < hi then o.angle else o.angle.neg)) (⟨0,0,0⟩ : Jet)
    let signed := row.sign * col.sign
    let oriented := signed * (if atPos < j then 1 else -1)
    let dx := col.dx-row.dx
    let x := row.dx
    return some ⟨col.link,col.disp-row.disp,
      ⟨signed*D, signed*D*dx, -signed*(D/2)*dx^2,
       oriented*(D/192)*l.c, -oriented*(D/192)*(l.u-x*l.c),
       -oriented*(D/384)*(2*l.uu-2*x*l.u+x^2*l.c),
       2*signed*(2*l.c*l.uu-l.u^2)⟩⟩

/-- Each free link reads its six incident plaquettes, with the other direction
both ahead of and behind it. Its crossing pin contributes to K alone. -/
def row (alpha link : Nat) : List Entry := Id.run do
  if !free link then return []
  let r := link/4
  let j := link%4
  let mut entries : List Entry := []
  if r == 2^j then
    entries := [⟨link,0,⟨(alpha:ℤ)*D,0,0,0,0,0,0⟩⟩]
  for v in List.range 4 do
    if v != j then
      let a := min j v
      let b := max j v
      let same := face alpha r a b (if j < v then 0 else 3)
      let back := face alpha (flipBit r v) a b (if j < v then 2 else 1)
      entries := (same ++ back).foldl (fun es e => insert e es) entries
  return entries

inductive Slot | k | k₁ | k₂ | v₀ | v₁ | v₂ | u₂
  deriving Inhabited

def get (s : Slot) (v : Coeff) : ℤ :=
  match s with
  | .k => v.k | .k₁ => v.k₁ | .k₂ => v.k₂ | .v₀ => v.v₀
  | .v₁ => v.v₁ | .v₂ => v.v₂ | .u₂ => v.u₂

/-- Only closed walks with zero net displacement enter a constant trace. -/
def walk (rows : Nat → List Entry) (start here : Nat) (power : ℤ) : List Slot → ℤ
  | [] => if here == start && power == 0 then 1 else 0
  | s :: ss => ((rows here).map fun e =>
      let a := get s e.v
      if a == 0 then 0 else a * walk rows start e.col (power+e.disp) ss).sum

/-- One diagonal entry of each of the six constant traces, including its sign. -/
def rowMoments (rows : Nat → List Entry) (i : Nat) : List ℤ :=
  [walk rows i i 0 [.u₂], 2*walk rows i i 0 [.v₂,.v₀],
   -((rows i).map fun e => e.v.v₁^2).sum,
   -2*walk rows i i 0 [.v₁,.v₀,.k₁], -walk rows i i 0 [.k₂,.v₀,.v₀],
   -walk rows i i 0 [.k₁,.k₁,.v₀,.v₀]]

def moments (rows : Nat → List Entry) : List ℤ :=
  ((List.range 64).map (rowMoments rows)).foldr (List.zipWith (· + ·)) [0,0,0,0,0,0]

def rowTable (alpha : Nat) := (List.range 64).map (row alpha)
def rowsFrom (table : List (List Entry)) (i : Nat) : List Entry := table[i]?.getD []

open Lean Elab Command

private def signedLit (z : ℤ) : CommandElabM (TSyntax `term) :=
  match z with
  | .ofNat n => pure (quote n)
  | .negSucc n => `(-$(quote (n+1)))

/- Make one data declaration and one kernel-checked equality for each row.
All four coordinates, including the tree angles, enter via row and face. -/
elab "certify_stencil " alpha:num : command => do
  let a := alpha.getNat
  let mut names : Array (TSyntax `term) := #[]
  let mut lhs : Array (TSyntax `term) := #[]
  let mut consProof ← `(rfl)
  for off in [0:64] do
    let i := 63-off
    let r := row a i
    let mut es : Array (TSyntax `term) := #[]
    for e in r do
      let v := e.v
      es := es.push (← `(Entry.mk $(quote e.col) $(← signedLit e.disp)
        (Coeff.mk $(← signedLit v.k) $(← signedLit v.k₁) $(← signedLit v.k₂)
          $(← signedLit v.v₀) $(← signedLit v.v₁) $(← signedLit v.v₂) $(← signedLit v.u₂))))
    let name := mkIdent (Name.mkSimple s!"stencil{a}_{i}")
    let fact := mkIdent (Name.mkSimple s!"checkedStencil{a}_{i}")
    let left ← `(row $alpha $(quote i))
    elabCommand (← `(def $name : List Entry := [$es,*]))
    elabCommand (← `(theorem $fact : $left = $name := by with_unfolding_all rfl))
    elabCommand (← `(#print axioms $fact))
    consProof ← `(congrArg₂ List.cons $fact $consProof)
    names := names.push (← `($name))
    lhs := lhs.push left
  names := names.reverse
  lhs := lhs.reverse
  let name := mkIdent (Name.mkSimple s!"table{a}")
  let fact := mkIdent (Name.mkSimple s!"coefficients_{a}")
  elabCommand (← `(def $name : List (List Entry) := [$names,*]))
  elabCommand (← `(theorem $fact : rowTable $alpha = $name := by
    change [$lhs,*] = $name
    exact $consProof))
  elabCommand (← `(#print axioms $fact))

certify_stencil 1
certify_stencil 2

/- The same split by starting link bounds the cost of the four-step walks. -/
elab "certify_moments " alpha:num nums:term : command => do
  let a := alpha.getNat
  let rows := rowsFrom (rowTable a)
  let table := mkIdent (Name.mkSimple s!"table{a}")
  let eqTable := mkIdent (Name.mkSimple s!"coefficients_{a}")
  let mut vals : Array (TSyntax `term) := #[]
  let mut lhs : Array (TSyntax `term) := #[]
  let mut consProof ← `(rfl)
  for off in [0:64] do
    let i := 63-off
    let v ← (rowMoments rows i).toArray.mapM signedLit
    let val ← `([$v,*])
    let left ← `(rowMoments (rowsFrom $table) $(quote i))
    let fact := mkIdent (Name.mkSimple s!"walks{a}_{i}")
    elabCommand (← `(theorem $fact : $left = $val := by with_unfolding_all rfl))
    elabCommand (← `(#print axioms $fact))
    consProof ← `(congrArg₂ List.cons $fact $consProof)
    vals := vals.push val
    lhs := lhs.push left
  lhs := lhs.reverse
  vals := vals.reverse
  let fact := mkIdent (Name.mkSimple s!"moments_{a}")
  elabCommand (← `(theorem $fact : moments (rowsFrom (rowTable $alpha)) = $nums := by
    rw [($eqTable:term)]
    have allRows : (List.range 64).map (rowMoments (rowsFrom $table)) = [$vals,*] := by
      change [$lhs,*] = _
      exact $consProof
    unfold moments
    rw [allRows]
    with_unfolding_all rfl))
  elabCommand (← `(#print axioms $fact))

certify_moments 1 [-267264, 2049756364800, -161036107776, 7614667778162688, -601157982486528, -6855163180001255227392]

certify_moments 2 [-267264, 1337664208896, -161036107776, 7614667778162688, -601157982486528, -6855163180001255227392]

def chargedFrom (scale : ℚ) (slots : List ℤ) : ℚ :=
  (((slots.zip [1,2,2,3,3,4]).map fun (z,d) => (z:ℚ)/scale^(d:ℕ)).sum)/4

/-- With C₀=I/M the four pinned diagonals give 4/M. -/
def Jzero (alpha : Nat) : ℚ :=
  let m : ℚ := 24 + 2*(alpha:ℚ);
  -(49-4*(alpha:ℚ)/m)/768 + chargedFrom (m*(D:ℚ)) (moments (rowsFrom (rowTable alpha)))

theorem first_one : Jzero 1 = 661607/21934848 := by
  unfold Jzero
  rw [moments_1]
  norm_num [chargedFrom,D,List.sum_cons]

theorem first_two : Jzero 2 = -24587/921984 := by
  unfold Jzero
  rw [moments_2]
  norm_num [chargedFrom,D,List.sum_cons]

def incMass (j v : Nat) : List (Nat × Nat) → List (Nat × Nat)
  | [] => [(j,v)]
  | (k,w)::ks => if k == j then (k,v+w)::ks else (k,w)::incMass j v ks

def pairMasses (s : Slot) (r : List Entry) : List (Nat × Nat) :=
  r.foldl (fun xs e =>
    let v := (get s e.v).natAbs
    if v == 0 then xs else incMass e.col v xs) []

def maxN (xs : List Nat) := xs.foldl max 0

/-- Maximum absolute row, column and pair sums, number of occupied pairs,
and maximum number of occupied columns in any row. The first three use D units. -/
def stencilStats (table : List (List Entry)) (s : Slot) : List Nat :=
  let pairs := table.map (pairMasses s)
  let col := fun j => (pairs.map fun r => ((r.lookup j).getD 0)).sum
  [maxN (pairs.map fun r => (r.map Prod.snd).sum), maxN ((List.range 64).map col),
   maxN (pairs.map fun r => maxN (r.map Prod.snd)), (pairs.map List.length).sum,
   maxN (pairs.map List.length)]

theorem stats_1_k : stencilStats (rowTable 1) .k = [1695744, 1695744, 516096, 637, 15] := by
  rw [coefficients_1]
  with_unfolding_all rfl

theorem stats_1_k₁ : stencilStats (rowTable 1) .k₁ = [368640, 368640, 73728, 102, 5] := by
  rw [coefficients_1]
  with_unfolding_all rfl

theorem stats_1_k₂ : stencilStats (rowTable 1) .k₂ = [184320, 184320, 36864, 102, 5] := by
  rw [coefficients_1]
  with_unfolding_all rfl

theorem stats_1_v₀ : stencilStats (rowTable 1) .v₀ = [368640, 368640, 147456, 286, 10] := by
  rw [coefficients_1]
  with_unfolding_all rfl

theorem stats_1_v₁ : stencilStats (rowTable 1) .v₁ = [221184, 221184, 110592, 178, 8] := by
  rw [coefficients_1]
  with_unfolding_all rfl

theorem stats_1_v₂ : stencilStats (rowTable 1) .v₂ = [571392, 571392, 251904, 286, 10] := by
  rw [coefficients_1]
  with_unfolding_all rfl

theorem stats_1_u₂ : stencilStats (rowTable 1) .u₂ = [635904, 635904, 420864, 315, 11] := by
  rw [coefficients_1]
  with_unfolding_all rfl

theorem tuple_count_1 : ((rowTable 1).map List.length).sum = 773 := by
  rw [coefficients_1]
  with_unfolding_all rfl

theorem stats_2_k : stencilStats (rowTable 2) .k = [1695744, 1695744, 589824, 637, 15] := by
  rw [coefficients_2]
  with_unfolding_all rfl

theorem stats_2_k₁ : stencilStats (rowTable 2) .k₁ = [368640, 368640, 73728, 102, 5] := by
  rw [coefficients_2]
  with_unfolding_all rfl

theorem stats_2_k₂ : stencilStats (rowTable 2) .k₂ = [184320, 184320, 36864, 102, 5] := by
  rw [coefficients_2]
  with_unfolding_all rfl

theorem stats_2_v₀ : stencilStats (rowTable 2) .v₀ = [368640, 368640, 147456, 286, 10] := by
  rw [coefficients_2]
  with_unfolding_all rfl

theorem stats_2_v₁ : stencilStats (rowTable 2) .v₁ = [221184, 221184, 110592, 178, 8] := by
  rw [coefficients_2]
  with_unfolding_all rfl

theorem stats_2_v₂ : stencilStats (rowTable 2) .v₂ = [387072, 387072, 178176, 286, 10] := by
  rw [coefficients_2]
  with_unfolding_all rfl

theorem stats_2_u₂ : stencilStats (rowTable 2) .u₂ = [414720, 414720, 273408, 315, 11] := by
  rw [coefficients_2]
  with_unfolding_all rfl

theorem tuple_count_2 : ((rowTable 2).map List.length).sum = 773 := by
  rw [coefficients_2]
  with_unfolding_all rfl


#print axioms packed_zero
#print axioms first_one
#print axioms first_two
#print axioms stats_1_k
#print axioms stats_1_k₁
#print axioms stats_1_k₂
#print axioms stats_1_v₀
#print axioms stats_1_v₁
#print axioms stats_1_v₂
#print axioms stats_1_u₂
#print axioms tuple_count_1
#print axioms stats_2_k
#print axioms stats_2_k₁
#print axioms stats_2_k₂
#print axioms stats_2_v₀
#print axioms stats_2_v₁
#print axioms stats_2_v₂
#print axioms stats_2_u₂
#print axioms tuple_count_2

end FL2b.Laurent

namespace FL2b

/-- The trace argument reads the constant Laurent coefficient of the trace.
The pin argument reads the sum of the four pinned constant diagonal entries.
The return slot is the adjoint of the first external derivative. -/
structure Stencils (R : Type*) where
  k : R
  k₁ : R
  k₂ : R
  v₀ : R
  v₁ : R
  vReturn : R
  v₂ : R
  u₂ : R

def orderedApprox {R : Type*} [Ring R] [Algebra ℚ R]
    (ct pin : R → ℚ) (alpha mass : ℚ) (a : Stencils R) (m : Nat) : ℚ :=
  let c := neumann a.k mass m
  let p := c*a.v₀
  let l := c*a.k₁
  let y := c*a.v₁;
  -(49-alpha*pin c)/768 +
    (ct (c*a.u₂) - 2*ct (c*a.v₂*p) - ct (y*(c*a.vReturn)) +
     2*ct (y*(p*l)) + ct ((c*a.k₂)*(p*p)) - ct ((l*l)*(p*p)))/4

theorem ordered_prefix {R : Type*} [Ring R] [Algebra ℚ R]
    (ct pin : R → ℚ) (alpha mass : ℚ) (a : Stencils R) (m : Nat) :
    seriesPrefix (orderedApprox ct pin alpha mass a) m = orderedApprox ct pin alpha mass a m :=
  prefix_eq _ _


#print axioms ordered_prefix

end FL2b

namespace FL2b.Scalar

/-- At j=N/4 the nearest-quadrant convention in row 1770 uses the sine
polynomial. It gives the same rounded phase as the cosine test in phaseLimits. -/
theorem quarter_phase :
    co104 26 = co84 21 ∧
    let l := phasePoly 1 (piLo/4) (piHi/4) 12
    let h := phasePoly 1 (piHi/4) (piLo/4) 12
    (pos (l - ((co104 26:ℚ)/C - 1/(2*(C:ℚ)))) &&
     pos (((co104 26:ℚ)/C + 1/(2*(C:ℚ))) - h)) = true := by
  exact ⟨rfl, by with_unfolding_all rfl⟩


#print axioms quarter_phase

end FL2b.Scalar

namespace FL2b.Scalar

/-- For m>k, the fourth index starts a new multiplicity run. -/
def firstThree (h i j k : Nat) :=
  let rj := if i == j then 2 else 1
  let rk := if j == k then rj+1 else 1
  (24/(rj*rk)) * reflectWeight h i * reflectWeight h j * reflectWeight h k

theorem fresh_index (h i j k m : Nat) (hm : k < m) :
    weight h i j k m = firstThree h i j k * reflectWeight h m := by
  simp [weight,firstThree,Nat.ne_of_lt hm]

theorem reflect_tail (h k : Nat) (hk : k ≤ h) :
    ∑ v ∈ Finset.range (h-k), reflectWeight h (k+(v+1)) = 2*(h-k)-1 := by
  obtain ⟨d,rfl⟩ := Nat.exists_eq_add_of_le hk
  simp only [Nat.add_sub_cancel_left]
  cases d with
  | zero => simp
  | succ d =>
    rw [Finset.sum_range_succ]
    have mid : ∑ v ∈ Finset.range d, reflectWeight (k+(d+1)) (k+(v+1)) = d*2 := by
      calc
        _ = ∑ v ∈ Finset.range d, 2 := Finset.sum_congr rfl fun v hv => by
          have hv' := Finset.mem_range.mp hv
          have hvd : v ≠ d := by omega
          simp [reflectWeight,hvd]
        _ = _ := by simp
    rw [mid]
    simp [reflectWeight]
    omega

def lastMass (h i j k : Nat) := weight h i j k k + firstThree h i j k*(2*(h-k)-1)

theorem last_mass (h i j k : Nat) (hk : k ≤ h) :
    ∑ v ∈ Finset.range (h+1-k), weight h i j k (k+v) = lastMass h i j k := by
  rw [show h+1-k = (h-k)+1 by omega, Finset.sum_range_succ']
  simp only [Nat.add_zero]
  have step : ∀ v, weight h i j k (k+(v+1)) = firstThree h i j k * reflectWeight h (k+(v+1)) :=
    fun v => fresh_index _ _ _ _ _ (by omega)
  simp_rw [step]
  rw [← Finset.mul_sum,reflect_tail h k hk]
  exact Nat.add_comm _ _

def nsum (f : Nat → Nat) (start : Nat) : Nat → Nat
  | 0 => 0
  | n+1 => nsum f start n + f (start+n)

theorem nsum_eq (f : Nat → Nat) (start n : Nat) :
    nsum f start n = ∑ i ∈ Finset.range n, f (start+i) := by
  induction n with
  | zero => simp [nsum]
  | succ n ih => rw [nsum, ih, Finset.sum_range_succ]

def weightRow (h i : Nat) :=
  nsum (fun j => nsum (lastMass h i j) j (h+1-j)) i (h+1-i)

def scalarMass (h : Nat) :=
  ∑ i ∈ Finset.range (h+1), ∑ u ∈ Finset.range (h+1-i),
    ∑ v ∈ Finset.range (h+1-(i+u)), ∑ z ∈ Finset.range (h+1-(i+u+v)),
      weight h i (i+u) (i+u+v) (i+u+v+z)

theorem compress_mass (h : Nat) : scalarMass h = nsum (weightRow h) 0 (h+1) := by
  unfold scalarMass
  simp only [nsum_eq, Nat.zero_add, weightRow]
  apply Finset.sum_congr rfl; intro i hi
  apply Finset.sum_congr rfl; intro u hu
  apply Finset.sum_congr rfl; intro v hv
  apply last_mass
  have := Finset.mem_range.mp hi
  have := Finset.mem_range.mp hu
  have := Finset.mem_range.mp hv
  omega

open Lean Elab Tactic in
elab "gather_mass " half:num : tactic => do
  let n := half.getNat
  for i in [0:n+1] do
    let name := mkIdent (Name.mkSimple s!"mass{n}_{i}")
    let localFact := mkIdent (Name.mkSimple s!"w_{i}")
    evalTactic (← `(tactic|have $localFact := $name))
  evalTactic (← `(tactic|simp only [nsum, Nat.reduceAdd, *] <;> rfl))

open Lean Elab Command in
elab "certify_mass " half:num : command => do
  let h := half.getNat
  for i in [0:h+1] do
    let name := mkIdent (Name.mkSimple s!"mass{h}_{i}")
    let v := weightRow h i
    elabCommand (← `(theorem $name : weightRow $half $(quote i) = $(quote v) := by rfl))
    elabCommand (← `(#print axioms $name))
  let name := mkIdent (Name.mkSimple s!"mass{h}")
  elabCommand (← `(theorem $name : scalarMass $half = (2*$half)^4 := by
    rw [compress_mass]; gather_mass $half))
  elabCommand (← `(#print axioms $name))

certify_mass 42
certify_mass 52


#print axioms fresh_index
#print axioms reflect_tail
#print axioms last_mass
#print axioms nsum_eq
#print axioms compress_mass

end FL2b.Scalar

namespace FL2b.Scalar

noncomputable section
set_option maxHeartbeats 220000
attribute [local irreducible] C U

/-- Values here are in integer grid units. This keeps outward division visible. -/
def Holds (b : Bounds) (x : ℝ) : Prop := (b.lo:ℝ) ≤ x ∧ x ≤ (b.hi:ℝ)

theorem floor_le (a b : Nat) (hb : 0 < b) : ((a/b : Nat):ℝ) ≤ a / (b:ℝ) := by
  apply (le_div_iff₀ (by exact_mod_cast hb : (0:ℝ) < b)).2
  exact_mod_cast Nat.div_mul_le_self a b

theorem le_ceiling (a b : Nat) (hb : 0 < b) : (a:ℝ)/b ≤ (ceilDiv a b:ℝ) := by
  have h := Nat.mod_add_div (a+(b-1)) b
  have h' := Nat.mod_lt (a+(b-1)) hb
  have hu : a ≤ b*((a+(b-1))/b) := by omega
  apply (div_le_iff₀ (by exact_mod_cast hb : (0:ℝ) < b)).2
  rw [mul_comm]
  exact_mod_cast hu

theorem Holds.nonneg {b : Bounds} {x : ℝ} (h : Holds b x) : 0 ≤ x :=
  (Nat.cast_nonneg b.lo).trans h.1

theorem add_bounds {a b : Bounds} {x y : ℝ} (ha : Holds a x) (hb : Holds b y) :
    Holds (addB a b) (x+y) := by
  simpa only [Holds, addB, Nat.cast_add] using
    And.intro (add_le_add ha.1 hb.1) (add_le_add ha.2 hb.2)

theorem scale_bounds (n : Nat) {a : Bounds} {x : ℝ} (h : Holds a x) :
    Holds ⟨n*a.lo,n*a.hi⟩ ((n:ℝ)*x) := by
  simpa only [Holds, Nat.cast_mul] using And.intro
    (mul_le_mul_of_nonneg_left h.1 (Nat.cast_nonneg n : (0:ℝ) ≤ n))
    (mul_le_mul_of_nonneg_left h.2 (Nat.cast_nonneg n : (0:ℝ) ≤ n))

theorem mul_bounds {a b : Bounds} {x y : ℝ} (ha : Holds a x) (hb : Holds b y) :
    Holds ⟨a.lo*b.lo,a.hi*b.hi⟩ (x*y) := by
  simpa only [Holds, Nat.cast_mul] using And.intro
    (mul_le_mul ha.1 hb.1 (Nat.cast_nonneg _) ha.nonneg)
    (mul_le_mul ha.2 hb.2 hb.nonneg (Nat.cast_nonneg _))

theorem ratio_bounds {a b : Bounds} {x y : ℝ} (ha : Holds a x) (hb : Holds b y)
    (hp : 0 < b.lo) : Holds ⟨a.lo/b.hi,ceilDiv a.hi b.lo⟩ (x/y) := by
  have hl : (0:ℝ) < b.lo := by exact_mod_cast hp
  have hy := hl.trans_le hb.1
  have hh : 0 < b.hi := by exact_mod_cast hy.trans_le hb.2
  exact ⟨(floor_le _ _ hh).trans (div_le_div₀ ha.nonneg ha.1 hy hb.2),
    (div_le_div₀ (Nat.cast_nonneg _) ha.2 hl hb.1).trans (le_ceiling _ _ hp)⟩

/-- Each axis stores C+c, C-c and the U-scaled weight 4(1-(c/C)^2). -/
structure ActualAxis where
  plus : ℝ
  minus : ℝ
  w : ℝ

def exactAxis (x : ℝ) : ActualAxis :=
  ⟨C+x,C-x,4*(U:ℝ)*((C:ℝ)^2-x^2)/(C:ℝ)^2⟩

def AxisHolds (a : Axis) (x : ActualAxis) : Prop :=
  Holds a.plus x.plus ∧ Holds a.minus x.minus ∧ Holds a.w x.w ∧ a.minus.lo ≤ a.plus.lo

theorem weight_numerator {u cap lo hi : Nat} {x : ℝ}
    (hl : (lo:ℝ) ≤ x) (hh : x ≤ (hi:ℝ)) (hlc : lo ≤ cap) (hhc : hi ≤ cap) :
    Holds ⟨4*u*(cap*cap-hi*hi),4*u*(cap*cap-lo*lo)⟩ (4*(u:ℝ)*((cap:ℝ)^2-x^2)) := by
  have hx := (Nat.cast_nonneg lo).trans hl
  have hl2 := Nat.mul_self_le_mul_self hlc
  have hh2 := Nat.mul_self_le_mul_self hhc
  have hLow := mul_self_le_mul_self hx hh
  have hHigh := mul_self_le_mul_self (Nat.cast_nonneg lo) hl
  unfold Holds
  push_cast [Nat.cast_sub hh2,Nat.cast_sub hl2]
  constructor <;> apply mul_le_mul_of_nonneg_left _ (by positivity)
  · nlinarith only [hLow]
  · nlinarith only [hHigh]

theorem axis_bounds (c r : Nat) {x : ℝ}
    (hx : Holds ⟨c-r,min C (c+r)⟩ x) :
    AxisHolds (axis c r) (exactAxis x) := by
  let lo := c-r
  let hi := min C (c+r)
  have hl : (lo:ℝ) ≤ x := hx.1
  have hh : x ≤ (hi:ℝ) := hx.2
  have hhi : hi ≤ C := Nat.min_le_left _ _
  have hlh : lo ≤ hi := by exact_mod_cast hl.trans hh
  have hlo := hlh.trans hhi
  have hC : 0 < C*C := by norm_num [C]
  have hw := weight_numerator (u := U) hl hh hlo hhi
  have hd : Holds ⟨C*C,C*C⟩ ((C:ℝ)^2) := by simp [Holds,pow_two]
  have bound := ratio_bounds hw hd hC
  refine ⟨?_,?_,bound,?_⟩
  · change ((C+lo:Nat):ℝ) ≤ (C:ℝ)+x ∧ (C:ℝ)+x ≤ ((C+hi:Nat):ℝ)
    push_cast; exact ⟨add_le_add_right hl _,add_le_add_right hh _⟩
  · change ((C-hi:Nat):ℝ) ≤ (C:ℝ)-x ∧ (C:ℝ)-x ≤ ((C-lo:Nat):ℝ)
    rw [Nat.cast_sub hhi,Nat.cast_sub hlo]
    exact ⟨sub_le_sub_left hh _,sub_le_sub_left hl _⟩
  · change C-hi ≤ C+lo
    omega

def FourHolds (b : Four Bounds) (x : Four ℝ) : Prop :=
  Holds b.a x.a ∧ Holds b.b x.b ∧ Holds b.c x.c ∧ Holds b.d x.d

def addActual (x y : Four ℝ) : Four ℝ := ⟨x.a+y.a, x.b+y.b, x.c+y.c, x.d+y.d⟩

theorem add4_bounds {a b : Four Bounds} {x y : Four ℝ}
    (hx : FourHolds a x) (hy : FourHolds b y) : FourHolds (add4 a b) (addActual x y) :=
  ⟨add_bounds hx.1 hy.1, add_bounds hx.2.1 hy.2.1,
   add_bounds hx.2.2.1 hy.2.2.1, add_bounds hx.2.2.2 hy.2.2.2⟩

def chooseActual (x : ActualAxis) (f : ℝ → ℝ → Four ℝ) :=
  addActual (f x.plus x.minus) (f x.minus x.plus)

theorem both_bounds {a : Axis} {x : ActualAxis} (ha : AxisHolds a x)
    {f : Bounds → Bounds → Four Bounds} {g : ℝ → ℝ → Four ℝ}
    (h : ∀ p m u v, Holds p u → Holds m v → a.minus.lo ≤ m.lo → FourHolds (f p m) (g u v)) :
    FourHolds (both a f) (chooseActual x g) :=
  add4_bounds (h _ _ _ _ ha.1 ha.2.1 le_rfl) (h _ _ _ _ ha.2.1 ha.1 ha.2.2.2)

def sum4B (a b c d : Bounds) := addB (addB (addB a b) c) d

theorem sum4_bounds {a b c d : Bounds} {x y z w : ℝ}
    (hx : Holds a x) (hy : Holds b y) (hz : Holds c z) (hw : Holds d w) :
    Holds (sum4B a b c d) (x+y+z+w) :=
  add_bounds (add_bounds (add_bounds hx hy) hz) hw

def actualTerm (a b c d am bm cm dm : ℝ) : Four ℝ :=
  let den := 16*(am+bm+cm+dm)
  ⟨U*a/den,U*b/den,U*c/den,U*d/den⟩

theorem alias_term_bounds {a b c d am bm cm dm : Bounds} {x y z w xm ym zm wm : ℝ}
    (ha : Holds a x) (hb : Holds b y) (hc : Holds c z) (hd : Holds d w)
    (ham : Holds am xm) (hbm : Holds bm ym) (hcm : Holds cm zm) (hdm : Holds dm wm)
    (hn : 0 < am.lo+bm.lo+cm.lo+dm.lo) :
    FourHolds (aliasTerm a b c d am bm cm dm) (actualTerm x y z w xm ym zm wm) := by
  have den := scale_bounds 16 (sum4_bounds ham hbm hcm hdm)
  have hp : 0 < 16*(sum4B am bm cm dm).lo := Nat.mul_pos (by norm_num) hn
  have ra := ratio_bounds (scale_bounds U ha) den hp
  have rb := ratio_bounds (scale_bounds U hb) den hp
  have rc := ratio_bounds (scale_bounds U hc) den hp
  have rd := ratio_bounds (scale_bounds U hd) den hp
  simpa only [FourHolds, aliasTerm, actualTerm, sum4B, addB, Nat.cast_ofNat] using
    And.intro ra (And.intro rb (And.intro rc rd))

def actualAliases (a b c d : ActualAxis) :=
  chooseActual a fun ap am => chooseActual b fun bp bm =>
  chooseActual c fun cp cm => chooseActual d fun dp dm => actualTerm ap bp cp dp am bm cm dm

theorem aliases_bounds {a b c d : Axis} {x y z w : ActualAxis}
    (ha : AxisHolds a x) (hb : AxisHolds b y) (hc : AxisHolds c z) (hd : AxisHolds d w)
    (hmin : 0 < a.minus.lo+b.minus.lo+c.minus.lo+d.minus.lo) :
    FourHolds (aliases a b c d) (actualAliases x y z w) := by
  apply both_bounds ha; intro ap am u um hap ham ha'
  apply both_bounds hb; intro bp bm v vm hbp hbm hb'
  apply both_bounds hc; intro cp cm t tm hcp hcm hc'
  apply both_bounds hd; intro dp dm s sm hdp hdm hd'
  exact alias_term_bounds hap hbp hcp hdp ham hbm hcm hdm (by omega)

def trueT (alpha : Nat) (s : ℝ) := (U:ℝ)^2/((U:ℝ)+(alpha:ℝ)*s)

theorem single (k : Nat) : Holds ⟨k,k⟩ (k:ℝ) := ⟨le_rfl,le_rfl⟩

theorem squared_unit (unit : Nat) : Holds ⟨unit^2,unit^2⟩ ((unit:ℝ)^2) := by
  unfold Holds; rw [Nat.cast_pow]; exact ⟨le_rfl,le_rfl⟩

theorem reciprocal_den (unit alpha : Nat) {b : Bounds} {x : ℝ} (hx : Holds b x) :
    Holds ⟨unit+alpha*b.lo,unit+alpha*b.hi⟩ ((unit:ℝ)+(alpha:ℝ)*x) := by
  have hd := add_bounds (single unit) (scale_bounds alpha hx)
  exact hd

theorem reciprocal_bounds (unit alpha : Nat) (hu : 0 < unit) {b : Bounds} {x : ℝ}
    (hx : Holds b x) : Holds ⟨unit^2/(unit+alpha*b.hi),ceilDiv (unit^2) (unit+alpha*b.lo)⟩
      ((unit:ℝ)^2/((unit:ℝ)+(alpha:ℝ)*x)) := by
  have hpos : 0 < unit+alpha*b.lo := Nat.add_pos_left hu _
  have q := ratio_bounds (squared_unit unit) (reciprocal_den unit alpha hx) hpos
  exact q

theorem t_bounds (alpha : Nat) {b : Bounds} {x : ℝ} (hx : Holds b x) :
    Holds (t alpha b) (trueT alpha x) :=
  reciprocal_bounds U alpha (by norm_num [U]) hx

def mulB (a b : Bounds) : Bounds := ⟨a.lo*b.lo, a.hi*b.hi⟩
def sqB (a : Bounds) : Bounds := ⟨a.lo^2,a.hi^2⟩

theorem sq_bounds {b : Bounds} {x : ℝ} (hx : Holds b x) : Holds (sqB b) (x^2) := by
  simpa only [sqB,pow_two] using mul_bounds hx hx

def finish (sum den num : Bounds) : Bounds :=
  ⟨sum.lo - ceilDiv num.hi den.lo, min (3*U) (sum.hi - num.lo/den.hi)⟩

theorem finish_bounds {s d n : Bounds} {sum den num : ℝ}
    (hs : Holds s sum) (hd : Holds d den) (hn : Holds n num) (hp : d.lo > 0)
    (range : 0 ≤ sum-num/den ∧ sum-num/den ≤ 3*(U:ℝ)) :
    Holds (finish s d n) (sum-num/den) := by
  obtain ⟨rl,rh⟩ := ratio_bounds hn hd hp
  dsimp only at rl rh
  obtain ⟨sl,sh⟩ := hs
  constructor
  · change ((s.lo-ceilDiv n.hi d.lo : Nat):ℝ) ≤ _
    by_cases h : ceilDiv n.hi d.lo ≤ s.lo
    · rw [Nat.cast_sub h]; linarith
    · rw [Nat.sub_eq_zero_of_le (by omega),Nat.cast_zero]; exact range.1
  · change _ ≤ ((min (3*U) (s.hi-n.lo/d.hi) : Nat):ℝ)
    rw [Nat.cast_min,Nat.cast_mul,Nat.cast_ofNat]
    apply le_min range.2
    by_cases h : n.lo/d.hi ≤ s.hi
    · rw [Nat.cast_sub h]; linarith
    · have h' : (s.hi:ℝ) ≤ ((n.lo/d.hi:Nat):ℝ) := by exact_mod_cast (le_of_not_ge h)
      exact (by linarith : sum-num/den ≤ 0) |>.trans (Nat.cast_nonneg _)

structure Parts (α : Type) where
  total : α
  den : α
  num : α

def bParts (alpha : Nat) (s : Four Bounds) (a b c d : Axis) : Parts Bounds :=
  let x := t alpha s.a
  let y := t alpha s.b
  let z := t alpha s.c
  let w := t alpha s.d
  ⟨sum4B x y z w, sum4B (mulB a.w x) (mulB b.w y) (mulB c.w z) (mulB d.w w),
   sum4B (mulB a.w (sqB x)) (mulB b.w (sqB y)) (mulB c.w (sqB z)) (mulB d.w (sqB w))⟩

def rParts (alpha : Nat) (s : Four ℝ) (a b c d : ActualAxis) : Parts ℝ :=
  let x := trueT alpha s.a
  let y := trueT alpha s.b
  let z := trueT alpha s.c
  let w := trueT alpha s.d
  ⟨x+y+z+w, a.w*x+b.w*y+c.w*z+d.w*w, a.w*x^2+b.w*y^2+c.w*z^2+d.w*w^2⟩

def value (alpha : Nat) (a b c d : ActualAxis) : ℝ :=
  let p := rParts alpha (actualAliases a b c d) a b c d
  p.total-p.num/p.den

theorem parts_bounds {alpha : Nat} {s : Four Bounds} {v : Four ℝ}
    {a b c d : Axis} {x y z w : ActualAxis}
    (hs : FourHolds s v) (ha : Holds a.w x.w) (hb : Holds b.w y.w)
    (hc : Holds c.w z.w) (hd : Holds d.w w.w) :
    let B := bParts alpha s a b c d
    let R := rParts alpha v x y z w
    Holds B.total R.total ∧ Holds B.den R.den ∧ Holds B.num R.num := by
  obtain ⟨h1,h2,h3,h4⟩ := hs
  have h1' := t_bounds alpha h1
  have h2' := t_bounds alpha h2
  have h3' := t_bounds alpha h3
  have h4' := t_bounds alpha h4
  exact ⟨sum4_bounds h1' h2' h3' h4',
    sum4_bounds (mul_bounds ha h1') (mul_bounds hb h2') (mul_bounds hc h3') (mul_bounds hd h4'),
    sum4_bounds (mul_bounds ha (sq_bounds h1')) (mul_bounds hb (sq_bounds h2'))
      (mul_bounds hc (sq_bounds h3')) (mul_bounds hd (sq_bounds h4'))⟩

theorem trueT_range {s : ℝ} (alpha : Nat) (hs : 0 ≤ s) :
    0 ≤ trueT alpha s ∧ trueT alpha s ≤ U := by
  have hu : (0:ℝ) < U := by norm_num [U]
  have hx := mul_nonneg (Nat.cast_nonneg alpha : (0:ℝ) ≤ alpha) hs
  unfold trueT
  exact ⟨div_nonneg (sq_nonneg _) (by linarith),
    (div_le_iff₀ (by linarith)).2 (by nlinarith [mul_nonneg hu.le hx])⟩

/-- The subtracted quotient averages the four t values with weights w*t. -/
theorem trace_range {u a b c d wa wb wc wd : ℝ}
    (ha : 0 ≤ a ∧ a ≤ u) (hb : 0 ≤ b ∧ b ≤ u)
    (hc : 0 ≤ c ∧ c ≤ u) (hd : 0 ≤ d ∧ d ≤ u)
    (hwa : 0 ≤ wa) (hwb : 0 ≤ wb) (hwc : 0 ≤ wc) (hwd : 0 ≤ wd)
    (hp : 0 < wa*a+wb*b+wc*c+wd*d) :
    let total := a+b+c+d
    let num := wa*a^2+wb*b^2+wc*c^2+wd*d^2
    let den := wa*a+wb*b+wc*c+wd*d
    0 ≤ total-num/den ∧ total-num/den ≤ 3*u := by
  dsimp only
  let s := a+b+c+d
  have ma := mul_nonneg hwa ha.1
  have mb := mul_nonneg hwb hb.1
  have mc := mul_nonneg hwc hc.1
  have md := mul_nonneg hwd hd.1
  have up : ∀ t : ℝ, a ≤ t → b ≤ t → c ≤ t → d ≤ t →
      wa*a^2+wb*b^2+wc*c^2+wd*d^2 ≤ t*(wa*a+wb*b+wc*c+wd*d) := by
    intro t h1 h2 h3 h4
    nlinarith only [mul_nonneg ma (sub_nonneg.mpr h1),mul_nonneg mb (sub_nonneg.mpr h2),
      mul_nonneg mc (sub_nonneg.mpr h3),mul_nonneg md (sub_nonneg.mpr h4)]
  have low : ∀ t : ℝ, t ≤ a → t ≤ b → t ≤ c → t ≤ d →
      t*(wa*a+wb*b+wc*c+wd*d) ≤ wa*a^2+wb*b^2+wc*c^2+wd*d^2 := by
    intro t h1 h2 h3 h4
    nlinarith only [mul_nonneg ma (sub_nonneg.mpr h1),mul_nonneg mb (sub_nonneg.mpr h2),
      mul_nonneg mc (sub_nonneg.mpr h3),mul_nonneg md (sub_nonneg.mpr h4)]
  constructor
  · apply sub_nonneg.mpr ((div_le_iff₀ hp).2 _)
    apply up <;> linarith [ha.1,hb.1,hc.1,hd.1]
  · have h := (le_div_iff₀ hp).2 (low (s-3*u) (by dsimp [s]; linarith [hb.2,hc.2,hd.2])
        (by dsimp [s]; linarith [ha.2,hc.2,hd.2]) (by dsimp [s]; linarith [ha.2,hb.2,hd.2])
        (by dsimp [s]; linarith [ha.2,hb.2,hc.2]))
    dsimp [s] at h
    linarith

theorem node_bounds {alpha : Nat} {a b c d : Axis} {x y z w : ActualAxis} {o : Bounds}
    (ha : AxisHolds a x) (hb : AxisHolds b y) (hc : AxisHolds c z) (hd : AxisHolds d w)
    (pass : node alpha a b c d = some o) : Holds o (value alpha x y z w) := by
  let s := aliases a b c d
  let v := actualAliases x y z w
  let B := bParts alpha s a b c d
  let R := rParts alpha v x y z w
  change (if (a.minus.lo+b.minus.lo+c.minus.lo+d.minus.lo == 0 || B.den.lo == 0)
    then none else some (finish B.total B.den B.num)) = some o at pass
  split at pass
  · contradiction
  · rename_i good
    have hm : 0 < a.minus.lo+b.minus.lo+c.minus.lo+d.minus.lo := by
      by_contra! h; simp [Nat.eq_zero_of_le_zero h] at good
    have hp : 0 < B.den.lo := by
      by_contra! h; simp [Nat.eq_zero_of_le_zero h] at good
    have hs : FourHolds s v := aliases_bounds ha hb hc hd hm
    obtain ⟨hst,hden,hnum⟩ := parts_bounds (alpha := alpha) hs ha.2.2.1 hb.2.2.1 hc.2.2.1 hd.2.2.1
    have hp' : 0 < R.den := lt_of_lt_of_le (by exact_mod_cast hp : (0:ℝ) < B.den.lo) hden.1
    cases pass
    apply finish_bounds hst hden hnum hp
    exact trace_range (trueT_range alpha hs.1.nonneg) (trueT_range alpha hs.2.1.nonneg)
      (trueT_range alpha hs.2.2.1.nonneg) (trueT_range alpha hs.2.2.2.nonneg)
      ha.2.2.1.nonneg hb.2.2.1.nonneg hc.2.2.1.nonneg hd.2.2.1.nonneg hp'

def realFrom (f : Nat → ℝ) (start : Nat) : Nat → ℝ
  | 0 => 0
  | n+1 => realFrom f start n + f (start+n)

theorem sumFrom_bounds {f : Nat → Option Bounds} {g : Nat → ℝ} {start len : Nat} {b : Bounds}
    (h : sumFrom f start len = some b)
    (points : ∀ j, start ≤ j → j < start+len → ∀ p, f j = some p → Holds p (g j)) :
    Holds b (realFrom g start len) := by
  induction len generalizing b with
  | zero => simp [sumFrom] at h; subst b; simp [realFrom,Holds]
  | succ n ih =>
    cases hprev : sumFrom f start n with
    | none => simp [sumFrom,hprev] at h
    | some a =>
      cases hnext : f (start+n) with
      | none => simp [sumFrom,hprev,hnext] at h
      | some c =>
        have he : addB a c = b := by simpa [sumFrom,hprev,hnext] using h
        rw [← he]
        exact add_bounds (ih hprev (fun j hl hh => points j hl (by omega)))
          (points (start+n) (by omega) (by omega) c hnext)

def rad (h j : Nat) := if j == 0 || j == h then 0 else 1
def phaseCell (cos : Nat → Nat) (h j : Nat) : Bounds :=
  ⟨cos j - rad h j, min C (cos j + rad h j)⟩

def actualEntry (c : Nat → ℝ) (alpha h i j k m : Nat) : ℝ :=
  if m == 0 then 0 else
    (weight h i j k m:ℝ) * value alpha (exactAxis (c i)) (exactAxis (c j))
      (exactAxis (c k)) (exactAxis (c m))

def actualMesh (c : Nat → ℝ) (alpha h : Nat) : ℝ :=
  realFrom (fun i => realFrom (fun j => realFrom (fun k =>
    realFrom (actualEntry c alpha h i j k) k (h+1-k)) j (h+1-j)) i (h+1-i)) 0 (h+1)

theorem entry_bounds {cos : Nat → Nat} {c : Nat → ℝ} {alpha h i j k m : Nat} {b : Bounds}
    (ph : ∀ u ≤ h, Holds (phaseCell cos h u) (c u))
    (hi : i ≤ h) (hj : j ≤ h) (hk : k ≤ h) (hm : m ≤ h)
    (pass : entry cos alpha h i j k m = some b) :
    Holds b (actualEntry c alpha h i j k m) := by
  by_cases hz : m = 0
  · subst m; simp [entry] at pass; subst b; simp [actualEntry,Holds]
  · let f := axisAt cos h
    have axis_ok (u : Nat) (hu : u ≤ h) : AxisHolds (f u) (exactAxis (c u)) :=
      axis_bounds _ _ (ph u hu)
    cases hn : node alpha (f i) (f j) (f k) (f m) with
    | none => simp [entry,hz,show node alpha (axisAt cos h i) (axisAt cos h j)
                  (axisAt cos h k) (axisAt cos h m) = none from hn] at pass
    | some x =>
      have h := scale_bounds (weight h i j k m) (node_bounds (axis_ok i hi) (axis_ok j hj)
        (axis_ok k hk) (axis_ok m hm) hn)
      simp only [entry, beq_iff_eq, hz, ite_false] at pass
      change (do let z ← node alpha (f i) (f j) (f k) (f m)
                 return ⟨weight _ i j k m * z.lo, weight _ i j k m * z.hi⟩) = some b at pass
      rw [hn] at pass
      injection pass with he
      rw [← he]
      simpa [actualEntry,hz] using h

theorem scalar_mesh_bounds {cos : Nat → Nat} {c : Nat → ℝ} {alpha h : Nat} {b : Bounds}
    (ph : ∀ u ≤ h, Holds (phaseCell cos h u) (c u)) (pass : mesh cos alpha h = some b) :
    Holds b (actualMesh c alpha h) := by
  apply sumFrom_bounds pass
  intro i hi hi' p hp
  apply sumFrom_bounds hp
  intro j hj hj' q hq
  apply sumFrom_bounds hq
  intro k hk hk' r hr
  apply sumFrom_bounds hr
  intro m hm hm' o ho
  exact entry_bounds ph (by omega) (by omega) (by omega) (by omega) ho

end

#print axioms floor_le
#print axioms le_ceiling
#print axioms Holds.nonneg
#print axioms add_bounds
#print axioms scale_bounds
#print axioms mul_bounds
#print axioms ratio_bounds
#print axioms weight_numerator
#print axioms axis_bounds
#print axioms add4_bounds
#print axioms both_bounds
#print axioms sum4_bounds
#print axioms alias_term_bounds
#print axioms aliases_bounds
#print axioms single
#print axioms squared_unit
#print axioms reciprocal_den
#print axioms reciprocal_bounds
#print axioms t_bounds
#print axioms sq_bounds
#print axioms finish_bounds
#print axioms parts_bounds
#print axioms trueT_range
#print axioms trace_range
#print axioms node_bounds
#print axioms sumFrom_bounds
#print axioms entry_bounds
#print axioms scalar_mesh_bounds

end FL2b.Scalar

namespace FL2b

/-- Full first direction, reflected second through fourth directions, with an
interchange of the last two directions. The offset v lists m=l+v. -/
def matrixWeight (h j l m : Nat) :=
  (if l < m then 2 else 1) * Scalar.reflectWeight h j *
    Scalar.reflectWeight h l * Scalar.reflectWeight h m

def chargeSum (n : Nat) (f : Nat → Nat → Nat → Nat → ℤ) : ℤ :=
  let h := n/2
  ∑ i ∈ Finset.range n, ∑ j ∈ Finset.range (h+1), ∑ l ∈ Finset.range (h+1),
    ∑ v ∈ Finset.range (h+1-l), (matrixWeight h j l (l+v) : ℤ) * f i j l (l+v)

def chargedNumerators (n : Nat) (f : Nat → Nat → Nat → Nat → Nat → ℤ) :=
  (List.range 6).map fun slot => chargeSum n (f slot)

/-- Separate the two unconstrained indices before evaluating the total weight. -/
def matrixMass (n : Nat) : Nat :=
  let h := n/2
  n * ((List.range (h+1)).map (Scalar.reflectWeight h)).sum *
    ((List.range (h+1)).map fun l => ((List.range (h+1-l)).map fun v =>
      (if v == 0 then 1 else 2) * Scalar.reflectWeight h l *
        Scalar.reflectWeight h (l+v)).sum).sum

def matrixCount (n : Nat) : Nat :=
  let h := n/2
  n * (h+1) * ((List.range (h+1)).map fun l => h+1-l).sum

theorem folded_matrix_sizes :
    matrixCount 104 = 7887672 ∧ matrixMass 104 = 104^4 ∧
    matrixCount 84 = 3416952 ∧ matrixMass 84 = 84^4 := by
  exact ⟨rfl,rfl,rfl,rfl⟩

/-- Nonnegative normalized weights preserve each absolute error allowance. -/
theorem mean_error {ι : Type*} (s : Finset ι) (w x y : ι → ℝ) {mass e : ℝ}
    (hp : 0 < mass) (hw : ∀ i ∈ s, 0 ≤ w i) (hm : ∑ i ∈ s, w i = mass)
    (he : ∀ i ∈ s, |x i-y i| ≤ e) :
    |(∑ i ∈ s, w i * (x i-y i))/mass| ≤ e := by
  rw [abs_div, abs_of_pos hp, div_le_iff₀ hp]
  calc
    |∑ i ∈ s, w i * (x i-y i)| ≤ ∑ i ∈ s, |w i * (x i-y i)| := Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ i ∈ s, w i*e := Finset.sum_le_sum fun i hi => by
      rw [abs_mul,abs_of_nonneg (hw i hi)]
      exact mul_le_mul_of_nonneg_left (he i hi) (hw i hi)
    _ = e*mass := by rw [← Finset.sum_mul,hm,mul_comm]


#print axioms folded_matrix_sizes
#print axioms mean_error

end FL2b

namespace FL2b

/-- mass is the sum of the weighted ordinates in units of 1/U. -/
noncomputable def scalarValue (t : Totals) (mass : ℝ) : ℝ :=
  -(45 + mass/((U*(t.side:ℚ)^4 : ℚ):ℝ))/768

theorem scalarValue_nat (t : Totals) (m : Nat) :
    scalarValue t m = (circleAt t m:ℝ) := by
  simp [scalarValue,circleAt]

theorem scalarValue_antitone (t : Totals) : Antitone (scalarValue t) := by
  intro x y h
  have hz : (0:ℝ) ≤ ((U*(t.side:ℚ)^4:ℚ):ℝ) := by unfold U; positivity
  have hm := div_le_div_of_nonneg_right h hz
  dsimp [scalarValue]
  linarith

def observedChargeCenter (t : Totals) (f : Nat → Nat → Nat → Nat → Nat → ℤ) :=
  chargedCenter {t with traces := chargedNumerators t.side f}

/-- The scalar integer sums now follow from the grid. The remaining finite
charge inputs identify all six weighted traces and bound the error of the
dyadic inverses and products. The strip inputs compare each grid to its integral. -/
theorem from_two_grids (t : Totals) (sc ch : ℚ) (co : Nat → Nat) (c : Nat → ℝ)
    (alpha half : Nat) (u v chargeMesh : ℝ) (f : Nat → Nat → Nat → Nat → Nat → ℤ)
    (ph : ∀ j ≤ half, Scalar.Holds (Scalar.phaseCell co half j) (c j))
    (scalarTotals : Scalar.mesh co alpha half = some ⟨t.scalarLow,t.scalarHigh⟩)
    (neutralStrip : |u - scalarValue t (Scalar.actualMesh c alpha half)| ≤ (sc:ℝ))
    (traces : chargedNumerators t.side f = t.traces)
    (finite : |chargeMesh - (observedChargeCenter t f:ℝ)| ≤ (finiteChargeError:ℝ))
    (chargedStrip : |v-chargeMesh| ≤ (ch:ℝ)) : MeshBounds t sc ch u v := by
  have field := Scalar.scalar_mesh_bounds ph scalarTotals
  have lo := scalarValue_antitone t field.2
  have hi := scalarValue_antitone t field.1
  rw [scalarValue_nat] at lo hi
  rw [abs_le] at neutralStrip finite chargedStrip
  have same : observedChargeCenter t f = chargedCenter t := by
    simp [observedChargeCenter,chargedCenter,traces]
  rw [same] at finite
  constructor
  · push_cast; linarith [neutralStrip.1]
  · push_cast; linarith [neutralStrip.2]
  · rw [abs_le]; push_cast
    constructor <;> linarith [finite.1,finite.2,chargedStrip.1,chargedStrip.2]


#print axioms scalarValue_nat
#print axioms scalarValue_antitone
#print axioms from_two_grids

end FL2b

namespace FL2b

/-- Inputs common to both specializations. The six-trace equality is the
outstanding charged finite sum. No scalar sum equality occurs in these inputs. -/
structure Remaining (t : Totals) (co : Nat → Nat) (alpha half : Nat) (sc ch : ℚ)
    (c : Nat → ℝ) (u v sample : ℝ) (f : Nat → Nat → Nat → Nat → Nat → ℤ) : Prop where
  phases : ∀ j ≤ half, Scalar.Holds (Scalar.phaseCell co half j) (c j)
  circle : |u-scalarValue t (Scalar.actualMesh c alpha half)| ≤ (sc:ℝ)
  six : chargedNumerators t.side f = t.traces
  dyadic : |sample-(observedChargeCenter t f:ℝ)| ≤ (finiteChargeError:ℝ)
  strip : |v-sample| ≤ (ch:ℝ)

theorem one_from_replay {c : Nat → ℝ} {u v sample : ℝ} {f}
    (h : Remaining atOne Scalar.co104 1 52 circleStripOne chargeStripOne c u v sample f) :
    (-3545983/10000000) ≤ u+v ∧ u+v ≤ (-3544679/10000000) :=
  su2_one (from_two_grids _ _ _ _ _ _ _ _ _ _ _ h.phases Scalar.mesh104 h.circle h.six h.dyadic h.strip)

theorem two_from_replay {c : Nat → ℝ} {u v sample : ℝ} {f}
    (h : Remaining atTwo Scalar.co84 2 42 circleStripTwo chargeStripTwo c u v sample f) :
    (-3373590/10000000) ≤ u+v ∧ u+v ≤ (-3257469/10000000) :=
  su2_two (from_two_grids _ _ _ _ _ _ _ _ _ _ _ h.phases Scalar.mesh84 h.circle h.six h.dyadic h.strip)


#print axioms one_from_replay
#print axioms two_from_replay

end FL2b

namespace FL2b.Scalar

/-! An algebraic check of all phase cells. The first cosine is the unique
root with positive lower modes and zero last mode. A discrete Wronskian
compares it with two dyadic trial roots. No value of π enters this check. -/

def modePair {R : Type*} [Ring R] (x : R) : Nat → R × R
  | 0 => (1,x)
  | n+1 => let (u,v) := modePair x n; (v,2*x*v-u)

def mode {R : Type*} [Ring R] (x : R) (n : Nat) := (modePair x n).1

theorem mode_next {R : Type*} [Ring R] (x : R) (n : Nat) :
    mode x (n+1) = (modePair x n).2 := by
  simp only [mode,modePair]

theorem mode_step {R : Type*} [Ring R] (x : R) (n : Nat) :
    mode x (n+2) = 2*x*mode x (n+1) - mode x n := by
  rw [mode_next x (n+1),mode_next]; unfold mode; rw [modePair]

theorem mode_cast (q : ℚ) (n : Nat) : mode (q:ℝ) n = ((mode q n : ℚ) : ℝ) := by
  suffices h : modePair (q:ℝ) n = (((modePair q n).1:ℝ),((modePair q n).2:ℝ)) by exact congrArg (fun t : ℝ × ℝ => t.1) h
  induction n with
  | zero => simp [modePair]
  | succ n ih => simp only [modePair,ih]; push_cast; rfl

theorem cross_pos {x y : ℝ} (hxy : x < y) (n : Nat)
    (hx : ∀ i ≤ n, 0 ≤ mode x i) (hy : ∀ i ≤ n, 0 ≤ mode y i) :
    0 < mode y (n+1)*mode x n - mode x (n+1)*mode y n := by
  induction n with
  | zero => simpa [mode,modePair] using sub_pos.mpr hxy
  | succ n ih =>
    have h := ih (fun i hi => hx i (by omega)) (fun i hi => hy i (by omega))
    have extra := mul_nonneg (mul_nonneg (sub_nonneg.mpr hxy.le) (hx _ le_rfl)) (hy _ le_rfl)
    rw [mode_step,mode_step]
    nlinarith only [h,extra]

/-- At h=N/2, the cosine addition formula gives these two properties of
x=cos(π/N). They characterize the grid through rational arithmetic. -/
structure QuarterRoot (h : Nat) (x : ℝ) : Prop where
  positive : ∀ i < h, 0 < mode x i
  last : mode x h = 0

theorem bracket_root {k : Nat} {x a b : ℝ} (hx : QuarterRoot (k+1) x)
    (ha : ∀ j ≤ k, 0 ≤ mode a j) (hb : ∀ j ≤ k, 0 ≤ mode b j)
    (al : mode a (k+1) < 0) (bu : 0 < mode b (k+1)) :
    a ≤ x ∧ x ≤ b := by
  have hpos (j : Nat) (h : j ≤ k) := (hx.positive j (by omega)).le
  constructor
  · by_contra! h
    have c := cross_pos h k hpos ha
    rw [hx.last,zero_mul,sub_zero] at c
    exact (not_lt_of_ge (mul_nonpos_of_nonpos_of_nonneg al.le (hpos k le_rfl))) c
  · by_contra! h
    have c := cross_pos h k hb hpos
    rw [hx.last,zero_mul,zero_sub] at c
    linarith [mul_nonneg bu.le (hpos k le_rfl)]

def rootLo (n : Nat) : ℚ :=
  (if n == 104 then 115739263090216795936845369210624316523279833984424427619654834445997841706404
   else 115711116383771212726159933146815024221226282079997744408662605708186826540771) / 2^256

def rootHi (n : Nat) := rootLo n + 1/2^256

def goodRoots (n h : Nat) : Bool :=
  let a := rootLo n
  let b := rootHi n
  (List.range h).all (fun j => pos (mode a j) && pos (mode b j)) &&
    pos (-mode a h) && pos (mode b h)

abbrev QCell := ℚ × ℚ

def modeBox (a b : ℚ) : Nat → QCell × QCell
  | 0 => ((1,1),(a,b))
  | n+1 => let (p,q) := modeBox a b n; (q,(2*a*q.1-p.2,2*b*q.2-p.1))

def goodBoxes (n h : Nat) (co : Nat → Nat) :=
  (List.range (h-1)).all fun i =>
    let j := i+1
    let cell := phaseCell co h j
    let p := (modeBox (rootLo n) (rootHi n) j).1
    pos (C*p.1-(cell.lo:ℚ)) && pos ((cell.hi:ℚ)-C*p.2)

theorem root_trials_84 : goodRoots 84 42 = true := by with_unfolding_all rfl
theorem root_trials_104 : goodRoots 104 52 = true := by with_unfolding_all rfl
theorem root_boxes_84 : goodBoxes 84 42 co84 = true := by with_unfolding_all rfl
theorem root_boxes_104 : goodBoxes 104 52 co104 = true := by with_unfolding_all rfl

theorem roots_bound {n k : Nat} {x : ℝ}
    (good : goodRoots n (k+1) = true) (hx : QuarterRoot (k+1) x) :
    (rootLo n:ℝ) ≤ x ∧ x ≤ (rootHi n:ℝ) := by
  simp only [goodRoots, Bool.and_eq_true, List.all_eq_true, List.mem_range,
    pos_iff] at good
  obtain ⟨⟨both,lo⟩,hi⟩ := good
  apply bracket_root hx
  · intro j hj; rw [mode_cast]; exact_mod_cast (both j (by omega)).1.le
  · intro j hj; rw [mode_cast]; exact_mod_cast (both j (by omega)).2.le
  · rw [mode_cast]; exact_mod_cast (neg_pos.mp lo)
  · rw [mode_cast]; exact_mod_cast hi

def QHolds (p : QCell) (x : ℝ) : Prop := (p.1:ℝ) ≤ x ∧ x ≤ (p.2:ℝ)

theorem mode_box_holds {a b : ℚ} {x : ℝ} (ha : 0 ≤ a)
    (lower : (a:ℝ) ≤ x) (upper : x ≤ (b:ℝ)) (j : Nat)
    (hp : ∀ i ≤ j, 0 ≤ mode x i) :
    QHolds (modeBox a b j).1 (mode x j) ∧ QHolds (modeBox a b j).2 (mode x (j+1)) := by
  induction j with
  | zero => exact ⟨⟨by norm_num [modeBox,mode,modePair],by norm_num [modeBox,mode,modePair]⟩,
                     by simpa [QHolds,modeBox,mode,modePair] using And.intro lower upper⟩
  | succ j ih =>
    have old := ih (fun i hi => hp i (by omega))
    have eqbox : modeBox a b (j+1) = ((modeBox a b j).2,
        (2*a*(modeBox a b j).2.1-(modeBox a b j).1.2,
         2*b*(modeBox a b j).2.2-(modeBox a b j).1.1)) := by
      rw [modeBox]
    rw [eqbox]
    refine ⟨old.2,?_⟩
    rw [mode_step]
    have ar : (0:ℝ) ≤ a := by exact_mod_cast ha
    have br : (0:ℝ) ≤ b := ar.trans (lower.trans upper)
    have v := hp (j+1) le_rfl
    have l := (mul_le_mul_of_nonneg_left old.2.1 ar).trans (mul_le_mul_of_nonneg_right lower v)
    have h := (mul_le_mul_of_nonneg_right upper v).trans (mul_le_mul_of_nonneg_left old.2.2 br)
    unfold QHolds; dsimp only [Prod.fst,Prod.snd]; push_cast
    constructor <;> linarith [old.1.1,old.1.2]

/-- The scaled phases include the fixed endpoints 1 and 0. -/
noncomputable def scaledMode (x : ℝ) (j : Nat) := (C:ℝ)*mode x j

theorem grid_cells {n k : Nat} {co : Nat → Nat} {x : ℝ}
    (left : phaseCell co (k+1) 0 = ⟨C,C⟩) (right : phaseCell co (k+1) (k+1) = ⟨0,0⟩)
    (ha : 0 ≤ rootLo n) (trials : goodRoots n (k+1) = true)
    (bounds : goodBoxes n (k+1) co = true) (hx : QuarterRoot (k+1) x) :
    ∀ j ≤ k+1, Holds (phaseCell co (k+1) j) (scaledMode x j) := by
  intro j hj
  by_cases h0 : j = 0
  · subst j; rw [left]; simp [Holds,scaledMode,mode,modePair]
  by_cases hk : j = k+1
  · subst j; rw [right]; simp [Holds,scaledMode,hx.last]
  obtain ⟨i,rfl⟩ := Nat.exists_eq_succ_of_ne_zero h0
  have hi : i < k := by omega
  simp only [goodBoxes, Nat.add_sub_cancel, List.all_eq_true, List.mem_range,
    Bool.and_eq_true, pos_iff, sub_pos] at bounds
  have u := bounds i hi
  have rt := roots_bound trials hx
  have inner := (mode_box_holds ha rt.1 rt.2 (i+1)
    (fun j hj => (hx.positive j (by omega)).le)).1
  have lo : ((phaseCell co (k+1) (i+1)).lo:ℝ) <
      (C:ℝ)*((modeBox (rootLo n) (rootHi n) (i+1)).1.1:ℝ) := by exact_mod_cast u.1
  have up : (C:ℝ)*((modeBox (rootLo n) (rootHi n) (i+1)).1.2:ℝ) <
      ((phaseCell co (k+1) (i+1)).hi:ℝ) := by exact_mod_cast u.2
  have hc : (0:ℝ) ≤ C := Nat.cast_nonneg _
  exact ⟨lo.le.trans (mul_le_mul_of_nonneg_left inner.1 hc),
    (mul_le_mul_of_nonneg_left inner.2 hc).trans up.le⟩

theorem phases84 {x : ℝ} (hx : QuarterRoot 42 x) :
    ∀ j ≤ 42, Holds (phaseCell co84 42 j) (scaledMode x j) :=
  grid_cells (n := 84) (k := 41) (by rfl) (by rfl) (by norm_num [rootLo]) root_trials_84 root_boxes_84 hx

theorem phases104 {x : ℝ} (hx : QuarterRoot 52 x) :
    ∀ j ≤ 52, Holds (phaseCell co104 52 j) (scaledMode x j) :=
  grid_cells (n := 104) (k := 51) (by rfl) (by rfl) (by norm_num [rootLo]) root_trials_104 root_boxes_104 hx


#print axioms mode_next
#print axioms mode_step
#print axioms mode_cast
#print axioms cross_pos
#print axioms bracket_root
#print axioms root_trials_84
#print axioms root_trials_104
#print axioms root_boxes_84
#print axioms root_boxes_104
#print axioms roots_bound
#print axioms mode_box_holds
#print axioms grid_cells
#print axioms phases84
#print axioms phases104

end FL2b.Scalar

namespace FL2b

theorem one_from_root {x u v sample : ℝ} {f}
    (root : Scalar.QuarterRoot 52 x)
    (neutral : |u-scalarValue atOne (Scalar.actualMesh (Scalar.scaledMode x) 1 52)| ≤ (circleStripOne:ℝ))
    (six : chargedNumerators 104 f = atOne.traces)
    (finite : |sample-(observedChargeCenter atOne f:ℝ)| ≤ (finiteChargeError:ℝ))
    (strip : |v-sample| ≤ (chargeStripOne:ℝ)) :
    (-3545983/10000000) ≤ u+v ∧ u+v ≤ (-3544679/10000000) :=
  one_from_replay ⟨Scalar.phases104 root,neutral,six,finite,strip⟩

theorem two_from_root {x u v sample : ℝ} {f}
    (root : Scalar.QuarterRoot 42 x)
    (neutral : |u-scalarValue atTwo (Scalar.actualMesh (Scalar.scaledMode x) 2 42)| ≤ (circleStripTwo:ℝ))
    (six : chargedNumerators 84 f = atTwo.traces)
    (finite : |sample-(observedChargeCenter atTwo f:ℝ)| ≤ (finiteChargeError:ℝ))
    (strip : |v-sample| ≤ (chargeStripTwo:ℝ)) :
    (-3373590/10000000) ≤ u+v ∧ u+v ≤ (-3257469/10000000) :=
  two_from_replay ⟨Scalar.phases84 root,neutral,six,finite,strip⟩


#print axioms one_from_root
#print axioms two_from_root

end FL2b

namespace FL2b

/-! Propagate nodewise charged errors through the actual folded grid. -/

theorem list_range_sum {R : Type*} [AddCommMonoid R] (f : Nat → R) (n : Nat) :
    ((List.range n).map f).sum = ∑ i ∈ Finset.range n, f i := by
  induction n with
  | zero => simp
  | succ n ih => simp [List.range_succ, Finset.sum_range_succ, ih]

abbrev Grid (R : Type*) := Nat → Nat → Nat → Nat → R

noncomputable def gridR (n : Nat) (f : Grid ℝ) : ℝ :=
  let h := n/2
  ∑ i ∈ Finset.range n, ∑ j ∈ Finset.range (h+1), ∑ l ∈ Finset.range (h+1),
    ∑ v ∈ Finset.range (h+1-l), (matrixWeight h j l (l+v):ℝ) * f i j l (l+v)

theorem grid_add (n : Nat) (f g : Grid ℝ) :
    gridR n (fun i j l m => f i j l m + g i j l m) = gridR n f + gridR n g := by
  simp only [gridR, mul_add, Finset.sum_add_distrib]

theorem grid_smul (n : Nat) (f : Grid ℝ) (r : ℝ) :
    gridR n (fun i j l m => f i j l m * r) = gridR n f * r := by
  simp only [gridR, ← mul_assoc, Finset.sum_mul]

theorem grid_int (n : Nat) (f : Grid ℤ) :
    gridR n (fun i j l m => (f i j l m:ℝ)) = (chargeSum n f:ℝ) := by
  simp only [gridR,chargeSum,Int.cast_sum,Int.cast_mul,Int.cast_natCast]

theorem grid_const (n : Nat) (x : ℝ) :
    gridR n (fun _ _ _ _ => x) = (matrixMass n:ℝ)*x := by
  have one : gridR n (fun _ _ _ _ => 1) = (matrixMass n:ℝ) := by
    unfold gridR matrixMass
    simp only [mul_one,list_range_sum,Nat.cast_mul,Nat.cast_sum]
    simp only [Finset.sum_const,Finset.card_range,nsmul_eq_mul]
    rw [mul_assoc]
    congr 1
    rw [Finset.sum_mul]
    apply Finset.sum_congr rfl; intro j _
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl; intro l _
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl; intro v _
    by_cases hv : v = 0
    · subst v; simp [matrixWeight,mul_assoc]
    · have h := Nat.lt_add_of_pos_right (n := l) (Nat.pos_of_ne_zero hv)
      simp [matrixWeight,h,hv,mul_assoc,mul_left_comm]
  calc
    _ = gridR n (fun i j l m => (fun _ _ _ _ => (1:ℝ)) i j l m * x) := by simp
    _ = _ := by rw [grid_smul,one]

theorem grid_mono {n : Nat} {f g : Grid ℝ}
    (leNode : ∀ i < n, ∀ j ≤ n/2, ∀ l ≤ n/2, ∀ m, l ≤ m → m ≤ n/2 →
      f i j l m ≤ g i j l m) : gridR n f ≤ gridR n g := by
  unfold gridR
  apply Finset.sum_le_sum; intro i hi
  apply Finset.sum_le_sum; intro j hj
  apply Finset.sum_le_sum; intro l hl
  apply Finset.sum_le_sum; intro v hv
  simp only [Finset.mem_range] at hi hj hl hv
  exact mul_le_mul_of_nonneg_left (leNode i hi j (by omega) l (by omega) (l+v) (by omega) (by omega))
    (Nat.cast_nonneg _)

def sumSix {R : Type*} [AddMonoid R] (f : Nat → R) := f 0+f 1+f 2+f 3+f 4+f 5

theorem grid_six (n : Nat) (g : Nat → Grid ℝ) :
    gridR n (fun i j l m => sumSix (fun s => g s i j l m)) = sumSix (fun s => gridR n (g s)) := by
  unfold sumSix
  rw [grid_add,grid_add,grid_add,grid_add,grid_add]

noncomputable def nodeCenter (f : Nat → Grid ℤ) (i j l m : Nat) : ℝ :=
  sumSix (fun s => (f s i j l m:ℝ)) * (4*(S:ℝ)^2)⁻¹

theorem observed_mean (t : Totals) (f : Nat → Grid ℤ) :
    gridR t.side (nodeCenter f) / (t.side:ℝ)^4 = (observedChargeCenter t f:ℝ) := by
  unfold nodeCenter
  rw [grid_smul,grid_six t.side (fun s i j l m => (f s i j l m:ℝ))]
  unfold sumSix
  simp only [grid_int]
  have powers (q : ℚ) (k : Nat) : ((q^k:ℚ):ℝ) = (q:ℝ)^k := map_pow (Rat.castHom ℝ) q k
  simp [observedChargeCenter,chargedCenter,chargedNumerators,List.range_succ, powers,
    div_eq_mul_inv,mul_assoc,mul_comm,mul_left_comm,add_assoc]

/-- A bound on the charged coefficient at each folded matrix node. The mass
calculation and mean normalization carry the same bound to the finite mean. -/
theorem charged_mean_bound {t : Totals} (hpos : 0 < t.side) (mass : matrixMass t.side = t.side^4)
    (f : Nat → Grid ℤ) (g : Grid ℝ) (e : ℝ)
    (he : ∀ i < t.side, ∀ j ≤ t.side/2, ∀ l ≤ t.side/2, ∀ m, l ≤ m → m ≤ t.side/2 →
      |g i j l m - nodeCenter f i j l m| ≤ e) :
    |gridR t.side g/(t.side:ℝ)^4 - (observedChargeCenter t f:ℝ)| ≤ e := by
  rw [← observed_mean]
  have low := grid_mono (n := t.side) (f := fun i j l m => nodeCenter f i j l m + (-e)) (g := g)
    (fun i hi j hj l hl m hm hm' => by linarith [(abs_le.mp (he i hi j hj l hl m hm hm')).1])
  have high := grid_mono (n := t.side) (f := g) (g := fun i j l m => nodeCenter f i j l m + e)
    (fun i hi j hj l hl m hm hm' => by linarith [(abs_le.mp (he i hi j hj l hl m hm hm')).2])
  rw [grid_add,grid_const,mass,Nat.cast_pow] at low high
  have hn : 0 < (t.side:ℝ) := by exact_mod_cast hpos
  have hp := pow_pos hn 4
  rw [← sub_div,abs_le]
  constructor
  · apply (le_div_iff₀ hp).2; linarith only [low]
  · apply (div_le_iff₀ hp).2; linarith only [high]


/-- Six separate errors at one node, in row 1770 slot order. -/
theorem six_point {v w : Nat → ℝ}
    (err : ∀ i < 6, |v i-w i| ≤ (slotCaps[i]!:ℝ)/10^9) :
    |(sumSix v - sumSix w)/4| ≤ (finiteChargeError:ℝ) := by
  have h0 := abs_le.mp (err 0 (by norm_num))
  have h1 := abs_le.mp (err 1 (by norm_num))
  have h2 := abs_le.mp (err 2 (by norm_num))
  have h3 := abs_le.mp (err 3 (by norm_num))
  have h4 := abs_le.mp (err 4 (by norm_num))
  have h5 := abs_le.mp (err 5 (by norm_num))
  norm_num [slotCaps] at h0 h1 h2 h3 h4 h5
  rw [abs_le]
  norm_num [finiteChargeError]
  unfold sumSix
  constructor <;> linarith [h0.1,h0.2,h1.1,h1.2,h2.1,h2.2,h3.1,h3.2,h4.1,h4.2,h5.1,h5.2]

noncomputable def exactNode (g : Nat → Grid ℝ) (i j l m : Nat) :=
  sumSix (fun s => g s i j l m)/4

def SlotAccuracy (n : Nat) (f : Nat → Grid ℤ) (g : Nat → Grid ℝ) : Prop :=
  ∀ i < n, ∀ j ≤ n/2, ∀ l ≤ n/2, ∀ m, l ≤ m → m ≤ n/2 → ∀ s < 6,
    |g s i j l m - (f s i j l m:ℝ)/(S:ℝ)^2| ≤ (slotCaps[s]!:ℝ)/10^9

theorem slots_to_mean {t : Totals} (hpos : 0 < t.side) (hm : matrixMass t.side = t.side^4)
    {f : Nat → Grid ℤ} {g : Nat → Grid ℝ} (he : SlotAccuracy t.side f g) :
    |gridR t.side (exactNode g)/(t.side:ℝ)^4 - (observedChargeCenter t f:ℝ)| ≤
      (finiteChargeError:ℝ) := by
  apply charged_mean_bound hpos hm
  intro i hi j hj l hl m hm hm'
  have h := six_point (he i hi j hj l hl m hm hm')
  convert h using 1
  congr 1
  unfold exactNode nodeCenter sumSix
  simp only [div_eq_mul_inv,mul_inv_rev,add_mul,sub_mul]
  linarith


#print axioms list_range_sum
#print axioms grid_add
#print axioms grid_smul
#print axioms grid_int
#print axioms grid_const
#print axioms grid_mono
#print axioms grid_six
#print axioms observed_mean
#print axioms charged_mean_bound
#print axioms six_point
#print axioms slots_to_mean

end FL2b

namespace FL2b

/-- The hypotheses retain the charged integers and six per-node error bounds.
The finite-grid arithmetic and error averaging appear in the conclusion. -/
theorem first_enclosure {x u v : ℝ} {f : Nat → Grid ℤ} {g : Nat → Grid ℝ}
    (root : Scalar.QuarterRoot 52 x)
    (neutral : |u-scalarValue atOne (Scalar.actualMesh (Scalar.scaledMode x) 1 52)| ≤ (circleStripOne:ℝ))
    (six : chargedNumerators 104 f = atOne.traces) (accuracy : SlotAccuracy 104 f g)
    (strip : |v-gridR 104 (exactNode g)/(104:ℝ)^4| ≤ (chargeStripOne:ℝ)) :
    (-3545983/10000000) ≤ u+v ∧ u+v ≤ (-3544679/10000000) :=
  one_from_root root neutral six (slots_to_mean (t := atOne) (by norm_num [atOne])
    folded_matrix_sizes.2.1 accuracy) strip

theorem second_enclosure {x u v : ℝ} {f : Nat → Grid ℤ} {g : Nat → Grid ℝ}
    (root : Scalar.QuarterRoot 42 x)
    (neutral : |u-scalarValue atTwo (Scalar.actualMesh (Scalar.scaledMode x) 2 42)| ≤ (circleStripTwo:ℝ))
    (six : chargedNumerators 84 f = atTwo.traces) (accuracy : SlotAccuracy 84 f g)
    (strip : |v-gridR 84 (exactNode g)/(84:ℝ)^4| ≤ (chargeStripTwo:ℝ)) :
    (-3373590/10000000) ≤ u+v ∧ u+v ≤ (-3257469/10000000) :=
  two_from_root root neutral six (slots_to_mean (t := atTwo) (by norm_num [atTwo])
    folded_matrix_sizes.2.2.2 accuracy) strip


#print axioms first_enclosure
#print axioms second_enclosure

end FL2b

namespace FL2b.Dyadic

/-! Integer specification of the unverified charged replay in row 1770.
The tie rule is an argument. A witness producer can choose either nearest
integer at a tie. The printed trace totals must still match that same choice. -/

structure Gaussian where
  re : ℤ
  im : ℤ
  deriving Inhabited

def Gaussian.plus (x y : Gaussian) : Gaussian := ⟨x.re+y.re,x.im+y.im⟩
def Gaussian.times (x y : Gaussian) : Gaussian :=
  ⟨x.re*y.re-x.im*y.im, x.re*y.im+x.im*y.re⟩
def Gaussian.timesInt (x : Gaussian) (a : ℤ) : Gaussian := ⟨x.re*a,x.im*a⟩
def Gaussian.timesI (x : Gaussian) : Gaussian := ⟨-x.im,x.re⟩
def Gaussian.star (x : Gaussian) : Gaussian := ⟨x.re,-x.im⟩

abbrev Mat := Fin 49 → Fin 49 → Gaussian
abbrev Round := ℤ → ℤ → ℤ

def scale : ℤ := 2^40
def lawful (rd : Round) : Prop := ∀ a d, 0 < d → |2*(d*rd a d-a)| ≤ d
def nearest (a d : ℤ) := (2*a+d)/(2*d)

theorem nearest_lawful : lawful nearest := by
  intro a d hd
  have hp : 0 < 2*d := by linarith
  have h := Int.emod_add_mul_ediv (2*a+d) (2*d)
  have l := Int.emod_nonneg (2*a+d) hp.ne'
  have u := Int.emod_lt_of_pos (2*a+d) hp
  unfold nearest; rw [abs_le]
  constructor <;> linarith only [l,u,h]

def rounded (rd : Round) (z : Gaussian) (d : ℤ) : Gaussian := ⟨rd z.re d,rd z.im d⟩

def digit (v : ℤ) := (v+8)%17-8
def shiftTail (v : ℤ) := (v-digit v)/17

def digits (p : ℤ) : ℤ × ℤ × ℤ × ℤ :=
  (digit p,digit (shiftTail p),digit (shiftTail (shiftTail p)),shiftTail (shiftTail (shiftTail p)))

theorem unpack {a b c d : ℤ} (ha : -1 ≤ a ∧ a ≤ 1) (hb : -1 ≤ b ∧ b ≤ 1)
    (hc : -1 ≤ c ∧ c ≤ 1) :
    digits (a+17*b+289*c+4913*d) = (a,b,c,d) := by
  have ax (v y : ℤ) (h : -1 ≤ v ∧ v ≤ 1) :
      digit (v+17*y) = v ∧ shiftTail (v+17*y) = y := by
    unfold digit shiftTail; unfold digit; constructor <;> omega
  have e : a+17*b+289*c+4913*d = a+17*(b+17*(c+17*d)) := by linarith
  simp only [digits,e,(ax a _ ha).1,(ax a _ ha).2,(ax b _ hb).1,(ax b _ hb).2,
    (ax c _ hc).1,(ax c _ hc).2]

def phase (n : Nat) (co : Nat → Nat) (t : ℤ) : Gaussian :=
  let h := n/2
  let j := 2*(t % (n:ℤ)).toNat
  let r := j % h
  let c : ℤ := co r
  let s : ℤ := co (h-r)
  match j/h with
  | 0 => ⟨c,s⟩
  | 1 => ⟨-s,c⟩
  | 2 => ⟨-c,-s⟩
  | _ => ⟨s,-c⟩

def label (i : Fin 49) : Nat := ((List.range 64).filter Laurent.free)[i.val]!

def roundedFrom (rd : Round) (table : List (List Laurent.Entry)) (n : Nat) (co : Nat → Nat)
    (i j l m : Nat) (slot : Laurent.Slot) : Mat := fun row col =>
  let z := (Laurent.rowsFrom table (label row)).foldl (fun s e =>
    if e.col == label col then
      let (a,b,c,d) := digits e.disp
      let v := phase n co (a*i+b*j+c*l+d*m)
      s.plus (v.timesInt (Laurent.get slot e.v))
    else s) (⟨0,0⟩ : Gaussian)
  let w := match slot with
    | .k₁ | .v₀ | .v₂ => z.timesI
    | _ => z
  rounded rd w (512*Laurent.D)

def roundedSymbol (rd : Round) (alpha n : Nat) (co : Nat → Nat)
    (i j l m : Nat) (slot : Laurent.Slot) : Mat :=
  roundedFrom rd (Laurent.rowTable alpha) n co i j l m slot

def adj (a : Mat) : Mat := fun i j => (a j i).star
def productAt (a b : Mat) (i j : Fin 49) : Gaussian :=
  ⟨∑ k, ((a i k).times (b k j)).re, ∑ k, ((a i k).times (b k j)).im⟩
def prod (rd : Round) (a b : Mat) : Mat := fun i j => rounded rd (productAt a b i j) scale
def realTrace (a b : Mat) : ℤ := ∑ i, ∑ j, ((a i j).times (b j i)).re
def frobSq (a : Mat) : ℤ := ∑ i, ∑ j, ((a i j).re^2+(a i j).im^2)
def rowSize (a : Mat) (i : Fin 49) : ℤ := ∑ j, (|(a i j).re|+|(a i j).im|)
def residual (rd : Round) (b k : Mat) : Mat := fun i j =>
  let z := prod rd b k i j
  ⟨z.re - (if i=j then scale else 0), z.im⟩

structure Products where
  l : Mat
  d : Mat
  p : Mat
  y : Mat
  z : Mat
  ret : Mat

def firstProducts (rd : Round) (b : Mat) (a : Laurent.Slot → Mat) : Products :=
  ⟨prod rd b (a .k₁),prod rd b (a .k₂),prod rd b (a .v₀),prod rd b (a .v₁),
   prod rd b (a .v₂),prod rd b (adj (a .v₁))⟩

def passes (rd : Round) (b : Mat) (a : Laurent.Slot → Mat) : Prop :=
  let z := firstProducts rd b a
  b = adj b ∧ frobSq b ≤ (32*scale)^2 ∧ (∀ i, rowSize b i ≤ 64*scale) ∧
    (∀ i, rowSize (residual rd b (a .k)) i ≤ 512) ∧
    (∀ v ∈ [z.l,z.d,z.p,z.y,z.z,z.ret], frobSq v ≤ (64*scale)^2) ∧
    realTrace z.l z.l ≤ (7*scale)^2 ∧ realTrace z.d z.d ≤ (11*scale)^2 ∧
    realTrace z.p z.p ≤ (8*scale)^2 ∧ realTrace z.y z.ret ≤ (10*scale)^2

def slotValues (rd : Round) (b : Mat) (a : Laurent.Slot → Mat) : List ℤ :=
  let z := firstProducts rd b a
  let pp := prod rd z.p z.p
  [realTrace b (a .u₂), -2*realTrace z.z z.p, -realTrace z.y z.ret,
   2*realTrace z.y (prod rd z.p z.l), realTrace z.d pp, -realTrace (prod rd z.l z.l) pp]

def traceField (rd : Round) (alpha n : Nat) (co : Nat → Nat) (b : Grid Mat) : Nat → Grid ℤ :=
  fun s i j l m => (slotValues rd (b i j l m) (roundedSymbol rd alpha n co i j l m))[s]?.getD 0

def accepted (rd : Round) (alpha n : Nat) (co : Nat → Nat) (b : Grid Mat) : Prop :=
  ∀ i < n, ∀ j ≤ n/2, ∀ l ≤ n/2, ∀ m, l ≤ m → m ≤ n/2 →
    passes rd (b i j l m) (roundedSymbol rd alpha n co i j l m)

/-- These are the actual six finite sums for a supplied inverse field. -/
def fullSums (rd : Round) (alpha n : Nat) (co : Nat → Nat) (b : Grid Mat) :=
  chargedNumerators n (traceField rd alpha n co b)

theorem actual_units : 512*scale = (Scalar.C:ℤ) ∧ (scale:ℚ) = S := by
  norm_num [scale,Scalar.C,S]

theorem entry_allowances :
    2*637*(1/2+8/512:ℚ)^2 < 19^2 ∧
    15+2*23/512 < (16:ℚ) ∧
    512+49+64*16 = (1585:ℚ) ∧ 32*19 = (608:ℚ) ∧
    32*(69/8+19/S) < 280 ∧ 2*65*roundError+roundError^2 < 1 := by
  norm_num [S,roundError]


#print axioms nearest_lawful
#print axioms unpack
#print axioms actual_units
#print axioms entry_allowances

end FL2b.Dyadic

namespace FL2b.Dyadic

structure WitnessChecks (t : Totals) (rd : Round) (alpha : Nat) (co : Nat → Nat) (b : Grid Mat) : Prop where
  rule : lawful rd
  matrices : accepted rd alpha t.side co b
  sums : fullSums rd alpha t.side co b = t.traces

/-- The matrix norm argument in row 1770 connects the integer tests with these
six pointwise trace estimates. It is a distinct premise in the final theorems. -/
def NormEstimate (n alpha : Nat) (co : Nat → Nat) (rd : Round) (b : Grid Mat) (g : Nat → Grid ℝ) : Prop :=
  lawful rd → accepted rd alpha n co b → SlotAccuracy n (traceField rd alpha n co b) g

theorem one_with_witnesses {x u v : ℝ} {rd : Round} {b : Grid Mat} {g : Nat → Grid ℝ}
    (root : Scalar.QuarterRoot 52 x)
    (neutral : |u-scalarValue atOne (Scalar.actualMesh (Scalar.scaledMode x) 1 52)| ≤ (circleStripOne:ℝ))
    (checks : WitnessChecks atOne rd 1 Scalar.co104 b)
    (estimate : NormEstimate 104 1 Scalar.co104 rd b g)
    (strip : |v-gridR 104 (exactNode g)/(104:ℝ)^4| ≤ (chargeStripOne:ℝ)) :
    (-3545983/10000000) ≤ u+v ∧ u+v ≤ (-3544679/10000000) :=
  first_enclosure root neutral checks.sums (estimate checks.rule checks.matrices) strip

theorem two_with_witnesses {x u v : ℝ} {rd : Round} {b : Grid Mat} {g : Nat → Grid ℝ}
    (root : Scalar.QuarterRoot 42 x)
    (neutral : |u-scalarValue atTwo (Scalar.actualMesh (Scalar.scaledMode x) 2 42)| ≤ (circleStripTwo:ℝ))
    (checks : WitnessChecks atTwo rd 2 Scalar.co84 b)
    (estimate : NormEstimate 84 2 Scalar.co84 rd b g)
    (strip : |v-gridR 84 (exactNode g)/(84:ℝ)^4| ≤ (chargeStripTwo:ℝ)) :
    (-3373590/10000000) ≤ u+v ∧ u+v ≤ (-3257469/10000000) :=
  second_enclosure root neutral checks.sums (estimate checks.rule checks.matrices) strip


#print axioms one_with_witnesses
#print axioms two_with_witnesses

end FL2b.Dyadic

namespace FL2b.Dyadic

def oppositeTable (n : Nat) (co : Nat → Nat) :=
  (List.range n).all fun j =>
    let z := phase n co j
    let w := phase n co (-(j:ℤ))
    w.re == z.re && w.im == -z.im

theorem conjugation {n : Nat} {co : Nat → Nat} (h : oppositeTable n co = true)
    {j : Nat} (hj : j < n) : phase n co (-(j:ℤ)) = (phase n co j).star := by
  simp only [oppositeTable,List.all_eq_true,List.mem_range,Bool.and_eq_true,beq_iff_eq] at h
  obtain ⟨hr,hi⟩ := h j hj
  cases h₁ : phase n co (-(j:ℤ)) with
  | mk a b =>
    cases h₂ : phase n co j with
    | mk c d => rw [h₁,h₂] at hr hi; exact congrArg₂ Gaussian.mk hr hi

theorem complete_phase_tables : oppositeTable 104 Scalar.co104 = true ∧
    oppositeTable 84 Scalar.co84 = true := ⟨rfl,rfl⟩

theorem fixed_phases :
    phase 104 Scalar.co104 0 = ⟨Scalar.C,0⟩ ∧ phase 104 Scalar.co104 52 = ⟨-(Scalar.C:ℤ),0⟩ ∧
    phase 84 Scalar.co84 0 = ⟨Scalar.C,0⟩ ∧ phase 84 Scalar.co84 42 = ⟨-(Scalar.C:ℤ),0⟩ := by
  exact ⟨rfl,rfl,rfl,rfl⟩


#print axioms conjugation
#print axioms complete_phase_tables
#print axioms fixed_phases

end FL2b.Dyadic

namespace FL2b.Scalar

theorem all_pi_value :
    value 1 (exactAxis 0) (exactAxis 0) (exactAxis 0) (exactAxis 0) = 12*(U:ℝ)/5 := by
  norm_num [value,rParts,trueT,actualAliases,chooseActual,addActual,actualTerm,exactAxis,C,U]

theorem two_scalar_samples :
    -(45+(0:ℝ))/768 = -15/256 ∧
    -(45+value 1 (exactAxis 0) (exactAxis 0) (exactAxis 0) (exactAxis 0)/(U:ℝ))/768 = -79/1280 := by
  rw [all_pi_value]; norm_num [U]


#print axioms all_pi_value
#print axioms two_scalar_samples

end FL2b.Scalar

namespace FL2b.Dyadic

/-! The reported extrema at each stiffness, with their original units.
A maximum of squared Frobenius norms is compared without a square root. -/

structure RecordedPeaks where
  bFrob : ℤ
  bRow : ℤ
  residualRow : ℤ
  productsFrob : ℤ
  traceL : ℤ
  traceD : ℤ
  traceP : ℤ
  traceY : ℤ

def recordOne : RecordedPeaks := ⟨22,43427815200159,288,53,6,10,7,9⟩
def recordTwo : RecordedPeaks := ⟨16,34379232262680,283,29,5,7,7,6⟩

def caps (r : RecordedPeaks) : Nat → ℤ
  | 0 => (r.bFrob*scale)^2
  | 1 => r.bRow
  | 2 => r.residualRow
  | 3 => (r.productsFrob*scale)^2
  | 4 => (r.traceL*scale)^2
  | 5 => (r.traceD*scale)^2
  | 6 => (r.traceP*scale)^2
  | _ => (r.traceY*scale)^2

def permitted : RecordedPeaks := ⟨32,64*scale,512,64,7,11,8,10⟩

theorem both_peak_allowances (k : Nat) (hk : k < 8) :
    caps recordOne k ≤ caps permitted k ∧ caps recordTwo k ≤ caps permitted k := by
  have disj : k=0 ∨ k=1 ∨ k=2 ∨ k=3 ∨ k=4 ∨ k=5 ∨ k=6 ∨ k=7 := by omega
  rcases disj with h|h|h|h|h|h|h|h <;> subst k <;> norm_num [caps,recordOne,recordTwo,permitted,scale]

def peakFrom (f : Nat → ℤ) (start : Nat) : Nat → ℤ
  | 0 => 0
  | k+1 => max (peakFrom f start k) (f (start+k))

theorem below_peak (f : Nat → ℤ) (u n j : Nat) (hl : u ≤ j) (hh : j < u+n) :
    f j ≤ peakFrom f u n := by
  induction n with
  | zero => omega
  | succ n ih =>
    by_cases h : j = u+n
    · rw [h]; exact le_max_right _ _
    · exact (ih (by omega)).trans (le_max_left _ _)

def gridPeak (n : Nat) (f : Grid ℤ) : ℤ :=
  let h := n/2
  peakFrom (fun i => peakFrom (fun j => peakFrom (fun l => peakFrom
    (f i j l) l (h+1-l)) 0 (h+1)) 0 (h+1)) 0 n

theorem below_grid (f : Grid ℤ) {n i j l m : Nat}
    (hi : i < n) (hj : j ≤ n/2) (hl : l ≤ n/2) (hm : l ≤ m) (hm' : m ≤ n/2) :
    f i j l m ≤ gridPeak n f := by
  unfold gridPeak
  apply le_trans _ (below_peak _ 0 n i (by omega) (by omega))
  apply le_trans _ (below_peak _ 0 _ j (by omega) (by omega))
  apply le_trans _ (below_peak _ 0 _ l (by omega) (by omega))
  exact below_peak _ l _ m hm (by omega)

def rowPeak (a : Mat) : ℤ := peakFrom (fun j => rowSize a ⟨j%49,by omega⟩) 0 49

theorem below_rows (a : Mat) (i : Fin 49) : rowSize a i ≤ rowPeak a := by
  have h := below_peak (fun j => rowSize a ⟨j%49,by omega⟩) 0 49 i.val (by omega) i.isLt
  have eq : (⟨i.val%49,by omega⟩ : Fin 49) = i := Fin.ext (Nat.mod_eq_of_lt i.isLt)
  change rowSize a ⟨i.val%49,_⟩ ≤ rowPeak a at h
  rw [eq] at h
  exact h

def among (f : Mat → ℤ) : List Mat → ℤ
  | [] => 0
  | x::xs => max (f x) (among f xs)

theorem below_among (f : Mat → ℤ) {x : Mat} {xs : List Mat} (hx : x ∈ xs) :
    f x ≤ among f xs := by
  induction xs with
  | nil => simp at hx
  | cons y ys ih =>
    rcases List.mem_cons.mp hx with h|h
    · subst x; exact le_max_left _ _
    · exact (ih h).trans (le_max_right _ _)

def measurement (rd : Round) (b : Mat) (a : Laurent.Slot → Mat) (j : Nat) : ℤ :=
  let z := firstProducts rd b a
  match j with
  | 0 => frobSq b
  | 1 => rowPeak b
  | 2 => rowPeak (residual rd b (a .k))
  | 3 => among frobSq [z.l,z.d,z.p,z.y,z.z,z.ret]
  | 4 => realTrace z.l z.l
  | 5 => realTrace z.d z.d
  | 6 => realTrace z.p z.p
  | _ => realTrace z.y z.ret

def peakGrid (n alpha : Nat) (co : Nat → Nat) (rd : Round) (b : Grid Mat) (k : Nat) : ℤ :=
  gridPeak n (fun i j l m => measurement rd (b i j l m) (roundedSymbol rd alpha n co i j l m) k)

/-- This implication checks exactly how the eight recorded grid maxima suffice
for the integer tests. Realization of the maxima remains a finite obligation. -/
theorem accept_from_peaks {n alpha : Nat} {co : Nat → Nat} {rd : Round} {b : Grid Mat}
    {r : RecordedPeaks} (sizes : ∀ k < 8, caps r k ≤ caps permitted k)
    (recorded : ∀ k < 8, peakGrid n alpha co rd b k ≤ caps r k)
    (herm : ∀ i < n, ∀ j ≤ n/2, ∀ l ≤ n/2, ∀ m, l ≤ m → m ≤ n/2 →
      b i j l m = adj (b i j l m)) : accepted rd alpha n co b := by
  intro i hi j hj l hl m hm hm'
  let v := b i j l m
  let a := roundedSymbol rd alpha n co i j l m
  have h (k : Nat) (hk : k < 8) : measurement rd v a k ≤ caps permitted k :=
    (below_grid (fun i j l m => measurement rd (b i j l m) (roundedSymbol rd alpha n co i j l m) k)
      hi hj hl hm hm').trans ((recorded k hk).trans (sizes k hk))
  exact ⟨herm i hi j hj l hl m hm hm',h 0 (by omega),
    fun t => (below_rows _ t).trans (h 1 (by omega)),
    fun t => (below_rows _ t).trans (h 2 (by omega)),
    fun _ ht => (below_among _ ht).trans (h 3 (by omega)),
    h 4 (by omega),h 5 (by omega),h 6 (by omega),h 7 (by omega)⟩


theorem checks_one_of_recorded {rd : Round} {b : Grid Mat} (law : lawful rd)
    (maxima : ∀ k < 8, peakGrid 104 1 Scalar.co104 rd b k ≤ caps recordOne k)
    (herm : ∀ i < 104, ∀ j ≤ 52, ∀ l ≤ 52, ∀ m, l ≤ m → m ≤ 52 →
      b i j l m = adj (b i j l m))
    (totals : fullSums rd 1 104 Scalar.co104 b = atOne.traces) :
    WitnessChecks atOne rd 1 Scalar.co104 b :=
  ⟨law,accept_from_peaks (fun k hk => (both_peak_allowances k hk).1) maxima herm,totals⟩

theorem checks_two_of_recorded {rd : Round} {b : Grid Mat} (law : lawful rd)
    (maxima : ∀ k < 8, peakGrid 84 2 Scalar.co84 rd b k ≤ caps recordTwo k)
    (herm : ∀ i < 84, ∀ j ≤ 42, ∀ l ≤ 42, ∀ m, l ≤ m → m ≤ 42 →
      b i j l m = adj (b i j l m))
    (totals : fullSums rd 2 84 Scalar.co84 b = atTwo.traces) :
    WitnessChecks atTwo rd 2 Scalar.co84 b :=
  ⟨law,accept_from_peaks (fun k hk => (both_peak_allowances k hk).2) maxima herm,totals⟩


#print axioms both_peak_allowances
#print axioms below_peak
#print axioms below_grid
#print axioms below_rows
#print axioms below_among
#print axioms accept_from_peaks
#print axioms checks_one_of_recorded
#print axioms checks_two_of_recorded

end FL2b.Dyadic

namespace FL2b.Laurent
open Lean Elab Command
/-! ## The two real sample momenta of row 1770

Matrix rows and columns follow the increasing list of free links. The return
vertex at these two phases is the transpose of V₁. The minus signs from the
imaginary units are already in the six integer contractions.
-/
abbrev Dense := List (List ℤ)
def ids := (List.range 64).filter free
def denseSymbol (table : List (List Entry)) (negative : Bool) (s : Slot) : Dense :=
  ids.map fun i => ids.map fun j =>
    ((rowsFrom table i).map fun e =>
      if e.col == j then
        if negative && e.disp % 2 == 1 then -(get s e.v) else get s e.v
      else 0).sum

def dotInt : List ℤ → List ℤ → ℤ
  | x::xs,y::ys => x*y + dotInt xs ys
  | _,_ => 0



/- Matrix multiplication by integer row combinations. A single integer
encodes each output row. A proved bound excludes carries between columns. -/
def axpy (x : ℤ) : List ℤ → List ℤ → List ℤ
  | [],v => v
  | u,[] => u.map (x*·)
  | a::u,b::v => (x*a+b) :: axpy x u v

def combo : List ℤ → Dense → List ℤ
  | x::xs,u::us => axpy x u (combo xs us)
  | _,_ => List.replicate 49 0

def product (a b : Dense) : Dense := a.map (fun r => combo r b)

def pack (base : ℤ) : List ℤ → ℤ
  | [] => 0
  | x::xs => x + base * pack base xs

theorem pack_scale (base c : ℤ) (r : List ℤ) : pack base (r.map (c*·)) = c*pack base r := by
  induction r with
  | nil => simp [pack]
  | cons x xs ih => simp only [List.map_cons,pack,ih]; linarith

theorem pack_axpy (base x : ℤ) (r s : List ℤ) :
    pack base (axpy x r s) = x*pack base r + pack base s := by
  induction r generalizing s with
  | nil => simp [axpy,pack]
  | cons a r ih =>
    cases s with
    | nil => simpa [axpy,pack] using pack_scale base x (a::r)
    | cons b s => simp only [axpy,pack,ih]; linarith

theorem pack_zeros (base : ℤ) (n : Nat) : pack base (List.replicate n 0) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => simp [List.replicate_succ,pack,ih]

theorem pack_combo (base : ℤ) (a : List ℤ) (b : Dense) :
    pack base (combo a b) = dotInt a (b.map (pack base)) := by
  induction a generalizing b with
  | nil => exact pack_zeros base 49
  | cons x xs ih =>
    cases b with
    | nil => exact pack_zeros base 49
    | cons y ys => simp [combo,List.map_cons,dotInt,pack_axpy,ih]

def magnitude (a : List ℤ) : ℤ := (a.map abs).sum

def maxSize (f : List ℤ → ℤ) : Dense → ℤ
  | [] => 0
  | r::rs => max (f r) (maxSize f rs)

def rowCap : List ℤ → ℤ
  | [] => 0
  | a::r => max |a| (rowCap r)

theorem cap_nonneg (r : List ℤ) : 0 ≤ rowCap r := by
  cases r with
  | nil => rfl
  | cons a r => exact (abs_nonneg a).trans (le_max_left _ _)

theorem mag_nonneg (r : List ℤ) : 0 ≤ magnitude r := by
  induction r with
  | nil => exact le_rfl
  | cons a r ih => exact add_nonneg (abs_nonneg a) ih

theorem maxSize_nonneg (f : List ℤ → ℤ) (a : Dense) : 0 ≤ maxSize f a := by
  induction a with
  | nil => exact le_rfl
  | cons x xs ih => exact ih.trans (le_max_right _ _)

theorem cap_zero_row (n : Nat) : rowCap (List.replicate n 0) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => simp [List.replicate_succ,rowCap,ih]

theorem cap_scaled {r : List ℤ} (x b : ℤ) (h : rowCap r ≤ b) :
    rowCap (r.map (x*·)) ≤ |x| * b := by
  induction r with
  | nil => exact mul_nonneg (abs_nonneg _) h
  | cons a r ih =>
    apply max_le
    · rw [abs_mul]; exact mul_le_mul_of_nonneg_left ((le_max_left _ _).trans h) (abs_nonneg _)
    · exact ih ((le_max_right _ _).trans h)

theorem cap_axpy (x : ℤ) (r s : List ℤ) {b c : ℤ} (hb : rowCap r ≤ b) (hc : rowCap s ≤ c) :
    rowCap (axpy x r s) ≤ |x| * b+c := by
  have hb' := (cap_nonneg r).trans hb
  have hc' := (cap_nonneg s).trans hc
  induction r generalizing s with
  | nil => change rowCap s ≤ _; linarith [mul_nonneg (abs_nonneg x) hb']
  | cons a r ih =>
    cases s with
    | nil => exact (cap_scaled _ _ hb).trans (le_add_of_nonneg_right hc')
    | cons v s =>
      apply max_le
      · have cross : |x*a| ≤ |x| * b := by
          rw [abs_mul]
          exact mul_le_mul_of_nonneg_left ((le_max_left _ _).trans hb) (abs_nonneg _)
        exact (abs_add_le _ _).trans (add_le_add cross ((le_max_left _ _).trans hc))
      · exact ih _ ((le_max_right _ _).trans hb) ((le_max_right _ _).trans hc)

theorem combo_cap (r : List ℤ) (b : Dense) {q : ℤ} (hb : maxSize rowCap b ≤ q) :
    rowCap (combo r b) ≤ magnitude r*q := by
  have q0 := (maxSize_nonneg _ b).trans hb
  induction r generalizing b with
  | nil => change rowCap (List.replicate 49 0) ≤ 0*q; rw [cap_zero_row,zero_mul]
  | cons x xs ih =>
    cases b with
    | nil => change rowCap (List.replicate 49 0) ≤ _; rw [cap_zero_row]; exact mul_nonneg (mag_nonneg _) q0
    | cons y ys =>
      have z := cap_axpy x y (combo xs ys) ((le_max_left _ _).trans hb)
        (ih ys ((le_max_right _ _).trans hb))
      simpa only [combo,magnitude,List.map_cons,List.sum_cons,add_mul] using z

def width (b : Dense) := b.all (fun row => row.length == 49)

theorem axpy_size (x : ℤ) (r s : List ℤ) : (axpy x r s).length = max r.length s.length := by
  induction r generalizing s with
  | nil => simp [axpy]
  | cons a r ih =>
    cases s with
    | nil => simp [axpy]
    | cons b s => simp only [axpy,List.length_cons,ih]; omega

theorem combo_size (r : List ℤ) (b : Dense) (hb : width b = true) : (combo r b).length = 49 := by
  induction r generalizing b with
  | nil => simp [combo]
  | cons x xs ih =>
    cases b with
    | nil => simp [combo]
    | cons y ys =>
      simp only [width,List.all_cons,Bool.and_eq_true,beq_iff_eq] at hb
      rw [combo,axpy_size,hb.1,ih ys hb.2, max_self]

theorem code_injective {base p q : ℤ} {r s : List ℤ}
    (hp : rowCap r ≤ p) (hq : rowCap s ≤ q) (hb : p+q < base)
    (len : r.length = s.length) (code : pack base r = pack base s) : r=s := by
  induction r generalizing s with
  | nil => cases s <;> simp_all
  | cons x r ih =>
    cases s with
    | nil => simp at len
    | cons y s =>
      have xp : |x| ≤ p := (le_max_left _ _).trans hp
      have yq : |y| ≤ q := (le_max_left _ _).trans hq
      have gap : |x-y| < base := lt_of_le_of_lt ((abs_sub _ _).trans (add_le_add xp yq)) hb
      have diff : x-y = base*(pack base s-pack base r) := by
        simp only [pack] at code; linarith only [code]
      have base0 : 0 < base := lt_of_le_of_lt (abs_nonneg _) gap
      have tail : pack base s = pack base r := by
        by_contra ne
        have one : (1:ℤ) ≤ |pack base s-pack base r| :=
          Int.add_one_le_iff.mpr (abs_pos.mpr (sub_ne_zero.mpr ne))
        rw [diff,abs_mul,abs_of_pos base0] at gap
        linarith only [gap,mul_le_mul_of_nonneg_left one base0.le]
      simp only [pack] at code
      have xy : x=y := by rw [tail] at code; exact add_right_cancel code
      exact congrArg₂ List.cons xy
        (ih ((le_max_right _ _).trans hp) ((le_max_right _ _).trans hq) (by simpa using len) tail.symm)

def radix (a b c : Dense) : ℤ := maxSize magnitude a * maxSize rowCap b + maxSize rowCap c + 1

theorem checked_product (a b c : Dense) (base : ℤ)
    (choice : base = radix a b c) (bw : width b = true) (cw : width c = true)
    (codes : a.map (fun r => dotInt r (b.map (pack base))) = c.map (pack base)) :
    product a b = c := by
  let q := maxSize rowCap b
  let p := maxSize magnitude a
  let u := maxSize rowCap c
  have compare (x y : Dense) (px : maxSize magnitude x ≤ p) (uy : maxSize rowCap y ≤ u)
      (wy : width y = true)
      (vals : x.map (fun r => dotInt r (b.map (pack base))) = y.map (pack base)) :
      product x b = y := by
    induction x generalizing y with
    | nil => cases y <;> simp_all [product]
    | cons r rs ih =>
      cases y with
      | nil => simp at vals
      | cons s ss =>
        simp only [List.map_cons,List.cons.injEq] at vals
        simp only [width,List.all_cons,Bool.and_eq_true,beq_iff_eq] at wy
        apply congrArg₂ List.cons
        · apply code_injective (base := base) (p := p*q) (q := u)
          · exact (combo_cap r b le_rfl).trans
              (mul_le_mul_of_nonneg_right ((le_max_left _ _).trans px) (maxSize_nonneg _ _))
          · exact (le_max_left _ _).trans uy
          · rw [choice]; exact lt_add_one _
          · rw [combo_size _ _ bw,wy.1]
          · rw [pack_combo]; exact vals.1
        · exact ih ss ((le_max_right _ _).trans px) ((le_max_right _ _).trans uy) wy.2 vals.2
  exact compare a c le_rfl le_rfl cw codes

def coord : List ℤ → Nat → ℤ
  | [],_ => 0
  | x::_,0 => x
  | _::xs,n+1 => coord xs n

theorem coord_scale (x : ℤ) (r : List ℤ) (j : Nat) : coord (r.map (x*·)) j = x*coord r j := by
  induction r generalizing j with
  | nil => simp [coord]
  | cons v vs ih => cases j <;> simp [coord,ih]

theorem coord_axpy (x : ℤ) (r s : List ℤ) (j : Nat) :
    coord (axpy x r s) j = x*coord r j + coord s j := by
  induction r generalizing s j with
  | nil => simp [axpy,coord]
  | cons a r ih =>
    cases s with
    | nil => simpa only [axpy,coord,add_zero] using coord_scale x (a::r) j
    | cons b s => cases j <;> simp [axpy,coord,ih]

theorem coord_zeros (n j : Nat) : coord (List.replicate n 0) j = 0 := by
  induction n generalizing j with
  | zero => rfl
  | succ n ih => cases j <;> simp [List.replicate_succ,coord,ih]

/-- Entry j of a row combination is the usual dot product with column j. -/
theorem combo_entry (r : List ℤ) (b : Dense) (j : Nat) :
    coord (combo r b) j = dotInt r (b.map fun s => coord s j) := by
  induction r generalizing b with
  | nil => exact coord_zeros 49 j
  | cons x xs ih =>
    cases b with
    | nil => exact coord_zeros 49 j
    | cons y ys => simp only [combo,coord_axpy,List.map_cons,dotInt,ih]

/-- Read 49 balanced integer digits. A checker compares the decoded matrix
with its source. This keeps the syntax for one candidate row to one numeral. -/
def decodeRow (radius : Nat) : Nat → Nat → List ℤ
  | 0,_ => []
  | n+1,v =>
    let b := 2*radius+1
    (((v % b : Nat) : ℤ) - (radius:ℤ)) :: decodeRow radius n (v/b)

def decodeMatrix (radius : Nat) (codes : List Nat) : Dense :=
  codes.map (decodeRow radius 49)
def columns (a : Dense) : Dense :=
  (List.range 49).map fun j => a.map fun r => r[j]!
def diag (scale : ℤ) : Dense :=
  (List.range 49).map fun i => (List.range 49).map fun j => if i == j then scale else 0
def trProd (a b : Dense) : ℤ := (List.zipWith dotInt a (columns b)).sum
theorem free_count : ids.length = 49 := by rfl

def sampleMoments (negative : Bool) (b : Dense) : List ℤ :=
  let op := denseSymbol (rowTable 1) negative
  let l := product b (op .k₁)
  let d := product b (op .k₂)
  let p := product b (op .v₀)
  let y := product b (op .v₁)
  let z := product b (op .v₂)
  let ya := product b (columns (op .v₁))
  let pp := product p p
  [trProd b (op .u₂), 2*trProd z p, -trProd y ya, -2*trProd y (product p l),
   -trProd d pp, -trProd (product l l) pp]


private def denseLit (v : Dense) : CommandElabM (TSyntax `term) := do
  let radius := v.foldl (fun q r => r.foldl (fun p z => max p z.natAbs) q) 0
  let base := 2*radius+1
  let codes := v.toArray.map fun r =>
    r.foldr (fun (z : ℤ) (n : Nat) => (z+(radius:ℤ)).toNat + base*n) 0
  let ls : Array (TSyntax `term) := codes.map quote
  `(decodeMatrix $(quote radius) [$ls,*])

private def productCertificate (tag : String) (an bn : Ident) (a b : Dense) :
    CommandElabM (Ident × Dense × Ident) := do
  let name := mkIdent (Name.mkSimple tag)
  let fact := mkIdent (Name.mkSimple (tag++"_product"))
  let value := product a b
  let base ← signedLit (radix a b value)
  elabCommand (← `(def $name : Dense := $(← denseLit value)))
  elabCommand (← `(theorem $fact : product $an $bn = $name :=
    checked_product _ _ _ $base (by with_unfolding_all rfl)
      (by with_unfolding_all rfl) (by with_unfolding_all rfl) (by with_unfolding_all rfl)))
  elabCommand (← `(#print axioms $fact))
  return (name,value,fact)

def zeroInverse : Dense := decodeMatrix 402 [
  12105093345811288372194613853490532318947089062000616266462965388613117492526611140831733908399128495285292845512306798014220711821541609720754,
  12105090919237275254582804456624357851458187916019915364060406699672341362480824665287160596544377972161666945152843719736780456085845630644762,
  12105102245440113693312621609897173572143208142246631833787528058754977010828706438898565878779110468973043376369613977052489665873497664317362,
  12105095763160976422128500067703210795934618538820204465447938363803443747686397277193604515285906233180459265706209511958224562665488422814634,
  12105106332738551185991718204684729581435750759183749211291186086342706975561259184459040432835185651880427033961070398054582537903367515359282,
  12103786524955670057097212341746874775835846079245771049268580519657918950820746143454558139612221211540101103816878208922470590020153867220622,
  12103786341506902424441130374028593713178763503859288337022566814870503762150345087730351391600268590358215243865652197170170605774956400922502,
  12112266446644497172089704746668365485205579811016257581018666783255359696673896581191789196304194024630437462940849335719783453504727440976562,
  12106400157442581619614092182580697794651912611843357334493645941943595826463676124975931098481893157141162243875345658193048084580678810620294,
  12103857808810232690747195088377922468423359764158311995548732557714712894479115873044285307765148366046502754143851697714465597377849189030622,
  12114805996501317214082755453209268599046056378953772215755999726004899542509922640920889296135825859866590447992136759502846675424908355176562,
  12103857249354920184941741633603814523373963647506040443512334143855193157384442921328605767703683955710586661665943998561863503826331676000702,
  12106411653142396029669485750754118362740912220379289814174971463803525715489809286789627573441402459491346006999492741872215584319822963207822,
  12114807665181726232153437522957650162222927135431146837749071010469337407656848345623209747030870598434507350717820653455772212815558510976562,
  12106329433965763998539991129586779391604361143730313571364790113049932400437751763984278195411309274828873858311082582898180203752441649915094,
  12106341671877834166982393841852419506248617430485005176516192220292191061989106379882193069017995565662687070447400864033852572074532006468822,
  12116751314414843230591487033831109246558755576861071296589859368351462064330487447086030362138694431915698747682068460550453685242333907176562,
  11142813040389256349714849747875963494411588487001810033276578386935834294178698858843696267401023368035591155376091921760478584354594412820622,
  11142813783984303238395967599155707231528550916662181643969219797278690626965384981055799105675506249663257211541235804575472771967675389572502,
  11143523019047336272998629563395316897815699488519753582656120003756035361519940499035631326488466256222583181302219833340351210253351002376562,
  17879448416173197587641629806801637797648448950456739985113704393557206187914152574755329163337775476063694577800957180030556121301651000976562,
  13067373642008995326996454776451609076076170204087318350507894578904993771975359131647639795237262613814948206663753061911127186190732970220294,
  11624531128659076415289934413039995542120517369649429841259363234467323155093163083329018761060641807180434159018507846055793487539733279880622,
  11623674495799705267032905739112065640275351531675899035864011551634821743258796757211181700905709782362365607353248169697416293468359957076562,
  19804083818306126476061113777621473568485889761126589600771995247518227477631920010297600427767717500450176580357422031529331389416885375976562,
  11624529642159949388147281139267862797297076247950303960322246569370071507879712031887682763610705117517843119304826331169534991124460817300702,
  13067384210664995215714648525627004844391124807576396525136754394127827572376691025556167957359648333177848945215165108414790669035509598057822,
  11623672641708642858043441595099527564222400860347754787345143805720584779183542401964148358888938068724001342923616666508506580668497301076562,
  19804084374534644741790168965775523067234878643794626158151861368088525035306813260568909378087398742814065552747085525403093888635635375976562,
  12585657041160734795334451623922731117681248543286050054621617200252993916551388810390362241264601271429853016488260166182538967786900327015094,
  12585668352028990442439654517190346432551459824993887384530869281395882239899350153441803892839259711434073041444719862479111989055673790118822,
  11140532363721559397216994429602362145615662111790589278417605952320235791754877684274128435348696193195864457563583461376160332457020743376562,
  20765729875509681035398328857470440873049279084414552069025846258805555476278846671917684915470290776245541659760336161751037678967666625976562,
  11622478976919557799165174664305848311423630740870905293738437813457471367525785723366109274178352531678592895893426850724678195432335588908162,
  11622477866769453045439857155508963199605132845060902129839362992136843877096109407997844274468959796650946910555734375650437040415518966002962,
  13075929105847608979733576852762139704231009771091494118551237219844938934086922005056909007445850072028136282823276046522277829864895073576562,
  19804532137109920841739402290698568761646778079378388407727594424271388898355426729744839077799519012579315687676351711831336912073135375976562,
  12587707706401126384316558098884757372839550759112474383967070150542783058256916096761108109488444347286514650399171535959664963866358430201474,
  11140828271998445499097156392097471308677368439805073181068019697990293413219849735690919641552492103009748110751455221510723606770679956450162,
  12596823522736011954068816315506058102438489564761617832369386176993150768966343997677642972017210826181943519437459149882698955292469389076562,
  20767073163235500805143382688930450886094671956135875775277648006126563473681427734993961433925842809286804364750978432441444858655166625976562,
  11140828825345228355294835669011258870335222357667183977205785587072280540590311961676443462099023198024275960266234056815558237041341355813162,
  12587721056308163474873946485600671688064028270717848125659717231837316732805665864717415905992374450961567400566656608368063332544183386594642,
  12596825933053880215985916658975367220675193888465499256346066337318760254238414673742070080316742759243716019172193032072766952691298763676562,
  20767074831921064143042774782014530945716028804789822208707654343524119560236101279300544426618788427112693390071913294275399220373916625976562,
  13069357859820320841727753571905381656719186870112629854155015658565796245424627883350954077321557914963765402361825830619692651421471265633914,
  13069372507935807143013441876015127164708455940655515780396948495727635147261644305089863631818654780538646860965850858206971173246790874582002,
  13081610235747231508297375651436189236823684111282507333244422893573532885727734000519938852693256757540867928561397264081876434646677487976562,
  22692607989639462788188412536494866563300235375196940251367956965376777667603158675677306830849184561888370274066969724834949996399307250976562]

def piInverse : Dense := decodeMatrix 152 [
  32556399323869450913942131836989584630756790134746332602601579899851326723340938370041141500065551433359274645621724419304,
  20170831788772090985029826493751517167968443721135395527350310680556606136748090061834383724206683028072564293190685207344,
  29725408174069256630340418282888136776368356466189935830594510446098426678640803094049177251793330459768346093624954902568,
  36448993321973380932775058338215470108664153819772426496418390668727861369156288707962229776950923707397867594784180161636,
  39633858365498599501826986086579598944851141696898372864926343804199873919443940893453189556257172302687662215866799578204,
  23709532816271021071811058029198179458429549752519630298867797841680866219341586565475754163731275377018653791243610408174,
  26894416755234563017591933057242803415706047042871208878423500800468189327253340479678923606812335632834605564097571044742,
  29725408124016203921986451556012009562094708429458407656095297690300285323897525600202988538468661544030720204097878580728,
  32910292181855082252197401667297521586087339705742253332277674807057783238390417843166934732445826298786066027403031867866,
  19822777939700543576145125474156168235623246062369346092377890686518629253773427313099936694115898564847299028055315872112,
  36095157281689985118147541983397293538332181624191168897097242292802704812764257209234856814242397085928005428941374842504,
  16637894000737001630364250446111544278346748772017767512822187727731306145861673398896767251056085110713773308795589735544,
  29725408242891540306416526639252897628810842415390674752721971848270460130478663928963765295845110217752481793656680731298,
  29725408299201224603314739206988540744868696456713643949033586198543369154564851109540729568359992109449493066082469569368,
  39981931235139770080999999046252652300867627061288505655470814873145379805448567497633685314174168433537897248895011904136,
  43166815174103312026780874074297276258144124351640084235026517831932702913360321412020116298401581271196747618201300540704,
  46705516257911926410460318177479581664663084424347288202855619343329872020040005152133219090053963612436640619161380176404,
  23709551774274992373642648258713206807858665994812348378306855704468826557819856009661686202903208905641891680896524708174,
  26894416817799542763279696956962245162042327912276133090522086324056135234827847677533775230657528408681988181775703844742,
  26894416874109893048840685603097164056156428041642286333390435738681816209756702032390759776424329791624473380998367682812,
  29725408124016202169384707407766704460729333692863669231976197911109554080397821873830346044141474728965525006057849680728,
  32910273223851107007011887104230557758586130306111373798570642441090824643365513433834845315539796731397425426067697042866,
  23349914641085461148339016120480922550084207281233087753792909552902468037869022101092814992292862417231010334780313559612,
  26894378958101950664276196093378731916356128050153427109245563022188359193885675834772113075937594496119262740037268195312,
  36095138323686011844638989587106297949867018803229370090524201377911234674199761195894928271236000255437837351204497530004,
  20165049597560910758701967422231884195900545363769303041578959776519332643557448716343672670095263589220811783119884423044,
  29725408180326556617374838405981519404402468388647589086746069012545025940316868935864005354324293509796986395891642906298,
  26894416749183060318687079987957409651552891560920735052844566621245608867691717289491598558957221917966832278386252695312,
  29725408236636242885950013140493130759496369008639675350686210073599983962380105934932421610360026667102977845539889256868,
  36454775513185897517932829937141492412569175573400044218235156438662456265618741080577650114199458114599190875118369091636,
  39639640556710447907569878635390530766752837494233355805883796767140300468598516845776832433986291334410842063497548228204,
  21597891683734030865680803777685153324990167731609016044630376854297032521144942375937665092675478322248280142301215820312,
  43178360598523035564757875134863831761737274865845642780414074146595642479868026063664641584881057092942085728427317676404,
  23709513858267049989078158748994774668154282807111478045850212088716284583783114998503107766382354268923820200091675220674,
  26894416692872710033126091341822490786693416586891193655735653864379392817909057292838150108843226808845064852601088857242,
  29725408124016206331813849759846609432949040636948085141000439673748622516624336695886079869426805485998552710340854068228,
  29725408124016208303490811926625290160829490026278552312201116054102598443481565769837381198765550316407272583813311580728,
  32910311139859057716434661318938794661231087115153368831849425915841913224390370945170928470395775494602934471810625617866,
  18053427366717541349743624057946649218337640147127229322245828134168084389367792653614333803483321741416058010481761184612,
  36095176239693958391632775876080825584396152457014853736331218372409077704706354353601180944019330101841406796912468592504,
  36095195197697931665164801203155493083092978743040884463717043191025544373418322793208647996663070467122062851507158405004,
  14868524532111881312878485245351336584142076548108692199934635780358352882748478164129214922324893540293336307191097548044,
  29725408305253399863138908909752206078100822891783224622126423697362525585607123592141270750611461747272784790004336981298,
  29725408361564416137362673635119161622835391074351628558750755273958696304045617020529683786174659804011129364227000819368,
  29725408424332524396874103867385750047450474749112095093557887450135587599970713236273359004865996025714937316019581131868,
  41751300890645990832411033071536828876337664836903672864960756987188668042754976664831516617395033857307884168084465029136,
  44936222621098234073613986528238855523116077773224693725012825918500288263999911909391398603571526438122683508093878665704,
  48486450171322598721832529982801384895774188509573171713890259188264457282206232750940090886157718119891795288350833301404,
  53771391959113404913350834933156736746488252614980995376436166500572690447218700492399952207671523917864206111702083301404]
private def freezeDense (tag : String) (rhs : TSyntax `term) (v : Dense) :
    CommandElabM (Ident × Dense × Ident) := do
  let name := mkIdent (Name.mkSimple tag)
  let fact := mkIdent (Name.mkSimple (tag++"_eq"))
  elabCommand (← `(def $name : Dense := $(← denseLit v)))
  elabCommand (← `(theorem $fact : $rhs = $name := by with_unfolding_all rfl))
  elabCommand (← `(#print axioms $fact))
  return (name,v,fact)

private def rewriteWith (facts : Array Ident) (finish : TSyntax `term) : CommandElabM (TSyntax `term) := do
  let mut t := finish
  for fact in facts.reverse do
    t ← `(by try rw [($fact:term)]; all_goals exact $t)
  return t


/- Steps 0–2 make the visible symbols and verify the two inverse identities.
Steps 3–11 make the nine products in the six traces. A fresh kernel declaration
can reuse each earlier equality. The candidate generator runs outside the proof. -/
elab "sample_symbol " index:num number:num : command => do
  let neg := index.getNat == 1
  let step := number.getNat
  let tag := if neg then "pi" else "zero"
  let inv := if neg then piInverse else zeroInverse
  let origin := mkIdent (if neg then ``piInverse else ``zeroInverse)
  let flag ← if neg then `(true) else `(false)
  let id := fun (s : String) => mkIdent (Name.mkSimple (tag++s))
  let op := denseSymbol (rowTable 1) neg
  let makeSymbol (slot : Slot) (s : TSyntax `term) (label : String) := do
    let _ ← freezeDense (tag++label) (← `(denseSymbol table1 $flag $s)) (op slot)
  match step with
  | 0 => let _ ← freezeDense (tag++"B") (← `($origin)) inv
  | 1 => makeSymbol .k (← `(Slot.k)) "K"
  | 2 => makeSymbol .k₁ (← `(Slot.k₁)) "K1"
  | 3 => makeSymbol .k₂ (← `(Slot.k₂)) "K2"
  | 4 => makeSymbol .v₀ (← `(Slot.v₀)) "V0"
  | 5 => makeSymbol .v₁ (← `(Slot.v₁)) "V1"
  | 6 => makeSymbol .v₂ (← `(Slot.v₂)) "V2"
  | 7 => makeSymbol .u₂ (← `(Slot.u₂)) "U2"
  | 8 =>
    let y := id "V1"
    let _ ← freezeDense (tag++"V1T") (← `(columns $y)) (columns (op .v₁))
  | _ => throwError "unknown sample symbol"

elab "sample_step " index:num number:num : command => do
  let neg := index.getNat == 1
  let step := number.getNat
  let tag := if neg then "pi" else "zero"
  let inv := if neg then piInverse else zeroInverse
  let origin := mkIdent (if neg then ``piInverse else ``zeroInverse)
  let flag ← if neg then `(true) else `(false)
  let id := fun (s : String) => mkIdent (Name.mkSimple (tag++s))
  let op := denseSymbol (rowTable 1) neg
  let mult (name left right : String) (a b : Dense) := do
    let _ ← productCertificate (tag++name) (id left) (id right) a b
  match step with
  | 1 => mult "AB" "K" "B" (op .k) inv
  | 2 =>
    mult "BA" "B" "K" inv (op .k)
    let den := if neg then 80 else 192
    let inverse := id "_inverse"
    let facts := #[mkIdent ``coefficients_1,id "K_eq",id "B_eq",id "AB_product",id "BA_product"]
    let proof ← rewriteWith facts (← `(by constructor <;> with_unfolding_all rfl))
    elabCommand (← `(theorem $inverse :
      product (denseSymbol (rowTable 1) $flag Slot.k) $origin = diag ($(quote den)*D) ∧
      product $origin (denseSymbol (rowTable 1) $flag Slot.k) = diag ($(quote den)*D) := $proof))
    elabCommand (← `(#print axioms $inverse))
  | 3 => mult "L" "B" "K1" inv (op .k₁)
  | 4 => mult "D" "B" "K2" inv (op .k₂)
  | 5 => mult "P" "B" "V0" inv (op .v₀)
  | 6 => mult "Y" "B" "V1" inv (op .v₁)
  | 7 => mult "Z" "B" "V2" inv (op .v₂)
  | 8 => mult "YT" "B" "V1T" inv (columns (op .v₁))
  | 9 => let x := product inv (op .v₀); mult "PP" "P" "P" x x
  | 10 => let x := product inv (op .k₁); mult "LL" "L" "L" x x
  | 11 => mult "PL" "P" "L" (product inv (op .v₀)) (product inv (op .k₁))
  | _ => throwError "unknown sample product"

elab "sum_sample " index:num totals:term : command => do
  let neg := index.getNat == 1
  let tag := if neg then "pi" else "zero"
  let origin := mkIdent (if neg then ``piInverse else ``zeroInverse)
  let flag ← if neg then `(true) else `(false)
  let labels := #["B_eq","K1_eq","K2_eq","V0_eq","V1_eq","V2_eq","U2_eq","V1T_eq",
    "L_product","D_product","P_product","Y_product","Z_product","YT_product",
    "PP_product","LL_product","PL_product"]
  let facts := #[mkIdent ``coefficients_1] ++ labels.map fun x => mkIdent (Name.mkSimple (tag++x))
  let proof ← rewriteWith facts (← `(by with_unfolding_all rfl))
  let name := mkIdent (Name.mkSimple (tag++"_sample"))
  elabCommand (← `(theorem $name : sampleMoments $flag $origin = $totals := by
    dsimp only [sampleMoments]; exact $proof))
  elabCommand (← `(#print axioms $name))

sample_symbol 0 0
sample_symbol 0 1
sample_symbol 0 2
sample_symbol 0 3
sample_symbol 0 4
sample_symbol 0 5
sample_symbol 0 6
sample_symbol 0 7
sample_symbol 0 8
sample_step 0 1
sample_step 0 2
sample_step 0 3
sample_step 0 4
sample_step 0 5
sample_step 0 6
sample_step 0 7
sample_step 0 8
sample_step 0 9
sample_step 0 10
sample_step 0 11

/- Freeze the six contractions separately, then rewrite the complete formula
with the checked symbol and product identities. -/
open Lean Elab Tactic in
elab "assemble_sample " index:num : tactic => do
  let tag := if index.getNat == 1 then "pi" else "zero"
  let labels := #["B_eq","K1_eq","K2_eq","V0_eq","V1_eq","V2_eq","U2_eq","V1T_eq",
    "L_product","D_product","P_product","Y_product","Z_product","YT_product",
    "PP_product","LL_product","PL_product","tr0","tr1","tr2","tr3","tr4","tr5"]
  let names := #[mkIdent ``coefficients_1] ++ labels.map fun s => mkIdent (Name.mkSimple (tag++s))
  for i in [0:names.size] do
    let localName := mkIdent (Name.mkSimple s!"step{i}")
    let n := names[i]!
    evalTactic (← `(tactic| have $localName := $n))
  evalTactic (← `(tactic| simp only [sampleMoments, *] <;> rfl))

elab "sample_trace " index:num slot:num val:term : command => do
  let tag := if index.getNat == 1 then "pi" else "zero"
  let labels := #[("B","U2"),("Z","P"),("Y","YT"),("Y","PL"),("D","PP"),("LL","PP")]
  let (a,b) := labels[slot.getNat]!
  let id := fun (s : String) => mkIdent (Name.mkSimple (tag++s))
  let fact := id s!"tr{slot.getNat}"
  elabCommand (← `(theorem $fact : trProd $(id a) $(id b) = $val := by with_unfolding_all rfl))
  elabCommand (← `(#print axioms $fact))
sample_trace 0 0 (-2773843968)
sample_trace 0 1 (11799986706579456)
sample_trace 0 2 (14854568521236480)
sample_trace 0 3 (-53596591004848175972352)
sample_trace 0 4 (-158608137031253898559488)
sample_trace 0 5 (1981384625669269530630835666944)
theorem zero_sample : sampleMoments false zeroInverse = [-2773843968, 23599973413158912, -14854568521236480, 107193182009696351944704, 158608137031253898559488, -1981384625669269530630835666944] := by assemble_sample 0
#print axioms zero_sample
theorem zero_charged : chargedFrom (192*(D:ℚ)) (sampleMoments false zeroInverse) = -497429/18432 := by
  rw [zero_sample]
  norm_num [chargedFrom,D,List.sum_cons]
#print axioms zero_charged

sample_symbol 1 0
sample_symbol 1 1
sample_symbol 1 2
sample_symbol 1 3
sample_symbol 1 4
sample_symbol 1 5
sample_symbol 1 6
sample_symbol 1 7
sample_symbol 1 8
sample_step 1 1
sample_step 1 2
sample_step 1 3
sample_step 1 4
sample_step 1 5
sample_step 1 6
sample_step 1 7
sample_step 1 8
sample_step 1 9
sample_step 1 10
sample_step 1 11
sample_trace 1 0 (-411365376)
sample_trace 1 1 (1398454773350400)
sample_trace 1 2 (305199436529664)
sample_trace 1 3 (-459557223571767951360)
sample_trace 1 4 (-4566428096726732636160)
sample_trace 1 5 (29070146812075667770834944000)
theorem pi_sample : sampleMoments true piInverse = [-411365376, 2796909546700800, -305199436529664, 919114447143535902720, 4566428096726732636160, -29070146812075667770834944000] := by assemble_sample 1
#print axioms pi_sample
theorem pi_charged : chargedFrom (80*(D:ℚ)) (sampleMoments true piInverse) = 176387/153600 := by
  rw [pi_sample]
  norm_num [chargedFrom,D,List.sum_cons]
#print axioms pi_charged


#print axioms pack_scale
#print axioms pack_axpy
#print axioms pack_zeros
#print axioms pack_combo
#print axioms cap_nonneg
#print axioms mag_nonneg
#print axioms maxSize_nonneg
#print axioms cap_zero_row
#print axioms cap_scaled
#print axioms cap_axpy
#print axioms combo_cap
#print axioms axpy_size
#print axioms combo_size
#print axioms code_injective
#print axioms checked_product
#print axioms coord_scale
#print axioms coord_axpy
#print axioms coord_zeros
#print axioms combo_entry
#print axioms free_count

end FL2b.Laurent

/- Include the auxiliary theorems generated by Lean for definitions and
structures. The preceding print commands also give a receipt at each stage. -/
open Lean Elab Command in
elab "print_fl2b_theorems" : command => do
  let env ← getEnv
  let mut names : Array Name := #[]
  for (name,info) in env.constants.map₂ do
    if (`FL2b).isPrefixOf name then
      if let .thmInfo _ := info then names := names.push name
  names := names.qsort Name.quickLt
  logInfo m!"Kernel declarations in FL2b: {names.size} theorems"
  for name in names do
    elabCommand (← `(#print axioms $(mkIdent name)))

print_fl2b_theorems

namespace FL2b.Laurent

/-- Build a compact matrix proposal for the following local kernel checks. -/
def candidateMatrixTerm := denseLit

/-- Build and prove a packed integer product for the following local checks. -/
def checkedProductCommand := productCertificate

end FL2b.Laurent

set_option Elab.async false
set_option maxHeartbeats 6000000
set_option maxRecDepth 100000

namespace FL2b.Corner

open FL2b.Laurent FL2b.Dyadic

/-- Integer row matrices with exactly 49 coordinates, read as real or purely
imaginary dyadic matrices. Entries include their scale factor. -/
def atRow : Dense → Nat → List ℤ
  | [],_ => []
  | v::_,0 => v
  | _::xs,n+1 => atRow xs n

def entryOf (a : Dense) (i j : Fin 49) := coord (atRow a i.val) j.val

def liftMat (im : Bool) (a : Dense) : Mat := fun i j =>
  if im then ⟨0,entryOf a i j⟩ else ⟨entryOf a i j,0⟩

def square (a : Dense) : Prop := a.length = 49 ∧ width a = true

theorem row_size_of {a : Dense} {j : Nat} (hw : width a = true) (hj : j < a.length) :
    (atRow a j).length = 49 := by
  induction a generalizing j with
  | nil => simp at hj
  | cons x xs ih =>
    simp only [width,List.all_cons,Bool.and_eq_true,beq_iff_eq] at hw
    cases j with
    | zero => exact hw.1
    | succ j => exact ih hw.2 (by simpa using hj)

theorem row_of_map {f : List ℤ → List ℤ} (a : Dense) (i : Nat) (hi : i < a.length) :
    atRow (a.map f) i = f (atRow a i) := by
  induction a generalizing i with
  | nil => simp at hi
  | cons x xs ih => cases i with
    | zero => rfl
    | succ i => exact ih i (by simpa using hi)

theorem coord_of_map (a : Dense) (f : List ℤ → ℤ) (i : Nat) (hi : i < a.length) :
    coord (a.map f) i = f (atRow a i) := by
  induction a generalizing i with
  | nil => simp at hi
  | cons x xs ih => cases i with
    | zero => rfl
    | succ i => exact ih i (by simpa using hi)

theorem finite_dot (n : Nat) (r s : List ℤ) (hr : r.length = n) (hs : s.length = n) :
    dotInt r s = ∑ k : Fin n, coord r k.val * coord s k.val := by
  induction n generalizing r s with
  | zero => cases r <;> cases s <;> simp_all [dotInt]
  | succ n ih =>
    cases r with
    | nil => simp at hr
    | cons x xs =>
      cases s with
      | nil => simp at hs
      | cons y ys =>
        simp only [List.length_cons,Nat.succ.injEq] at hr hs
        rw [Fin.sum_univ_succ,dotInt,ih xs ys hr hs]
        rfl

theorem product_entry {a b : Dense} (ha : square a) (hb : square b) (i j : Fin 49) :
    entryOf (product a b) i j = ∑ k : Fin 49, entryOf a i k * entryOf b k j := by
  have hi : i.val < a.length := by rw [ha.1]; exact i.isLt
  unfold entryOf product
  rw [row_of_map _ _ hi,combo_entry,finite_dot 49 _ _ (row_size_of ha.2 hi) (by simpa using hb.1)]
  apply Finset.sum_congr rfl; intro k _
  rw [coord_of_map _ _ _ (by rw [hb.1]; exact k.isLt)]

def mapInt (f : ℤ → ℤ) (a : Dense) := a.map (List.map f)

theorem coord_map_int (f : ℤ → ℤ) (v : List ℤ) (j : Nat) (hj : j < v.length) :
    coord (v.map f) j = f (coord v j) := by
  induction v generalizing j with
  | nil => simp at hj
  | cons x xs ih => cases j with
    | zero => rfl
    | succ j => exact ih j (by simpa using hj)

theorem entry_map_int {a : Dense} (ha : square a) (f : ℤ → ℤ) (i j : Fin 49) :
    entryOf (mapInt f a) i j = f (entryOf a i j) := by
  have hi : i.val < a.length := by rw [ha.1]; exact i.isLt
  unfold entryOf mapInt
  rw [row_of_map _ _ hi,coord_map_int f _ _ (by rw [row_size_of ha.2 hi]; exact j.isLt)]

def roundedInt (negative : Bool) (x : ℤ) := nearest (if negative then -x else x) scale

theorem nearest_zero : nearest 0 scale = 0 := by rfl

def pureEntry (im : Bool) (x : ℤ) : Gaussian := if im then ⟨0,x⟩ else ⟨x,0⟩

theorem unit_dot {ι : Type*} [Fintype ι] (a b : ι → ℤ) (ia ib : Bool) :
    (Gaussian.mk (∑ k, ((pureEntry ia (a k)).times (pureEntry ib (b k))).re)
      (∑ k, ((pureEntry ia (a k)).times (pureEntry ib (b k))).im)) =
      pureEntry (ia ^^ ib) (if ia && ib then -(∑ k, a k*b k) else ∑ k, a k*b k) := by
  cases ia <;> cases ib <;> simp [pureEntry,Gaussian.times]

theorem round_unit (im : Bool) (x : ℤ) :
    rounded nearest (pureEntry im x) scale = pureEntry im (nearest x scale) := by
  cases im <;> simp [pureEntry,rounded,nearest_zero]

/-- A certified integer product followed by component rounding gives the
functional Gaussian product used in the full charged witness test. -/
theorem lift_product {a b c e : Dense} (ha : square a) (hb : square b) (hc : square c)
    (ia ib : Bool) (hprod : product a b = c)
    (hr : mapInt (roundedInt (ia && ib)) c = e) :
    prod nearest (liftMat ia a) (liftMat ib b) = liftMat (ia ^^ ib) e := by
  funext i j
  have h := product_entry ha hb i j
  rw [hprod] at h
  have d := unit_dot (fun k => entryOf a i k) (fun k => entryOf b k j) ia ib
  change productAt (liftMat ia a) (liftMat ib b) i j =
    pureEntry (ia ^^ ib) (if ia && ib then -(∑ k, entryOf a i k * entryOf b k j)
      else ∑ k, entryOf a i k * entryOf b k j) at d
  change rounded nearest _ scale = pureEntry (ia ^^ ib) (entryOf e i j)
  rw [d,round_unit,← h,← hr,entry_map_int hc]
  rfl

def reTable (m : Mat) : Dense := List.ofFn fun i => List.ofFn fun j => (m i j).re
def imTable (m : Mat) : Dense := List.ofFn fun i => List.ofFn fun j => (m i j).im

theorem ofFn_inj' {α : Type*} {n : Nat} {f g : Fin n → α} (h : List.ofFn f = List.ofFn g) : f=g := by
  funext i
  have he := congrArg (fun l => l[i.val]?) h
  apply Option.some.inj
  simpa [List.getElem?_ofFn,i.isLt] using he

theorem same_tables {a b : Mat} (re : reTable a = reTable b) (im : imTable a = imTable b) : a=b := by
  funext i j
  have r := congrFun (ofFn_inj' (congrFun (ofFn_inj' re) i)) j
  have s := congrFun (ofFn_inj' (congrFun (ofFn_inj' im) i)) j
  cases h : a i j with | mk x y =>
    cases h' : b i j with | mk u v =>
      rw [h,h'] at r s
      exact congrArg₂ Gaussian.mk r s


#print axioms row_size_of
#print axioms row_of_map
#print axioms coord_of_map
#print axioms finite_dot
#print axioms product_entry
#print axioms coord_map_int
#print axioms entry_map_int
#print axioms nearest_zero
#print axioms unit_dot
#print axioms round_unit
#print axioms lift_product
#print axioms ofFn_inj'
#print axioms same_tables

end FL2b.Corner

namespace FL2b.Corner

open FL2b.Dyadic FL2b.Laurent
open Lean Elab Command

/- Local inverse candidates for the stated stiffness and momentum.
The supplied dyadic inverse is a candidate. Each accepted test is in integers. -/

def corner0B : Dense := decodeMatrix 2302102470656 [
  156152049217090926604606029754401680314202867577893233316312790823619768337874553623130355453974929102855602818226337857384409550978808053796815421977582733559347690270818200717748305876802040122469621830047396194042223448732708039041636755843145530670306745570891828205618922701996274994991488052477953937651960246887730239940089334754729430889614463762236265022661177171949683781001608168902386603298231222628742862989179263146187314320160271723000294725105306541024233473852495842797994316577315429686291998531417889481667863570022050732778711866379577842638946657865429171151650269129899710398461701228125024321273856,
  156152049217090926604606028801571103811236028387603725049817755747874038891328717218697494037546087381429572990905368011228144853467580231077063013447269894093293175097336162641691913546324424810847847294665523950872259968640217379296059320562078790194688661375280262140474276618000556921048210506394176202994450609022795158916964554888574410203488694664364259017540970243029083418837110017152658894714314303338283776262324231705628848698905469581332621730258483606920729814860755053335695902748087699359805772844991027734322240752787161053413594989333161074099684662277685352076103566929103347389397258515079558745554944,
  156152049217090926604606033272545347401874704301836625238867779190516483785969866130551306304346682528533163097862911678278870934689004373598792035857541539457700093313432339655838387142377846906398615569518010041552512037012134213129492962269137716072292177083982322284863437946549209879051715460492366798166729215957432856525604668015893764050880041001495097372067437681539346434668631904351517590505416140831051798312300926206646649864324059373553435023086012990654781618322367155886729068448363193312118007489731227386426935185679709526866499835532227761447961648467548487388286319449601512957271022617055975010467840,
  156152049217090926604606030707232256816532943977079349277245982193253848359080700701459169375713092645222893977544721839503460519121849770153133934501872609954840201261039126324163912341351378151291437790259824360261413346312150739809906248133799923327313402794261397218364162998893132327798240913772069057242167390874180278292416534075612177388834151696794862902691625762816538116160342501671992317694171657406579957832188485708871092103626398445611710992045457936679337340442919151014134707194028097436776909471363749685800826471202110219560861471299283512384121676010075103430738225615121646560984022713536649434060118,
  156152049217090926604606034885027861483230804970539243228640292425044924253959120350912768772603595091198176362343280371003678167074199979538045778943985229174480453785816563795521156525119334492346230831428525672757039748410365556333737223519144711535784114531355014653327587859508588687554783800475514011163648620556913240875634656084986301282976159576112412915854922951166725819467429702567310397035166228007244232927125931743775796735266373812991749526050886405648696796361512958171275918282496740013274952539698232849475588201659306048997499703669280101419518952971393234266303450271580142885774989595128103068587350,
  156152049217087973797804103194119176067968213897307839229377457322570253028359692456032192798180567190883089105996633089825077699488476254794094517078625398764156732257610722572154283755810422978822699496646154886835624133579219477366838590564280922931536979113653330115899842909710851257473008484887929010326063705543289764242609225611977975412547985352616066463534506398522485738022654308822087892081412412099706073550848603261013318592443067328421104566492274770552737244893621161835920556641776007509503173255441011296892472294912973895740989254890984955163083820498085687528522492679693885383506548571352784183492608,
  156152049217087973797804103120824516334977207375139318882760773203783411800320150372911988235011357982535980197824026715684297256837205544485046981961801573338156586535706275295360217135789093648063664565631923334852948156417802324712775539139489511108279490366604041294559214621772049897286657772439014825469257662694574935035046445716134622820961736552649831510928122758927244031084487003350793389271988118542888719611835181622531789597506825538657181434256130555933011339491026677076935901779892299802837815989262586715492136350128268424861233968475663832128733138037072588851917156862012066771143117356500558253391871,
  156152049217107124859062287369263976768577693023285080061957240820655304646435924356954020621013760300335075869092657215147332669141753664898512349329016938704484939868463241934650621884017473030739278186283532886881996851032993972769319846024841666309784743613183707158776357867430677013973266200346859356672881720151207182978971461621515090941365182492327661654514430364693955158031134850434736045169477490466199226123313305116531067271128190829451547398801702524143557697932124268750635617282102485788925653397150101370124887803697011315097434148231403774921919921595624131377411504354785941483892323588650068338540544,
  156152049217093879411407956314684184559800758467375930056548033725533068142539605749741376257245244108872794614057955892801489409810707664040217248136961139494398966630934861088671571878757669886246914447037046836399575866191261877715510437094982734010431921906860118708310666737741571236802583766447155716005448749593688948948065892908101854292634946183602201018649497840108254329581045449818245233476684477940164090236485786126246100579434246922207550321074889704182097019485036560510403317785620733902871380207338876183778912993809659470321180176560059901255635272956155824006684726760865697610596539140077034310817112,
  156152049217088142529621359432398321943197011414617762058533890119275036037767210829312045437869464692512784430824146449257369255660103724062940412085493754258431018139768286151296448610139824101632289167187998356289851407753925044893222049423782727517902916879594445100608032858187467128563384585713798639590498081387753883251198423165866197233116883683140240655834797763957225517332802186523094053219256817644829819003517195984677363452449801047268935085198852038833431674895601945061041877860930168331206868940913665095816659723239832944432404319771184542228427842152244906676892025955582132055325303455668750763687936,
  156152049217112861740848883152129943419066182261826586372334659687215152806494401807163141585046471312738393576213621320954747216357261794073768122402094702000982441978482632514256340401927277289625009337631693009450471958548061824489172810965185326585165731657761611196846122984237531309109475860740852602743268528051492233479645173259039444708275122759826304791209164187163066364528278891665594780861578545828702187661079748898730204317179320533000634743699614600876215671262604557884669401487950739397320575120092455853993083143820671613991934366900647106293800404104957708586315820531222129090143411408325543992841558,
  156152049217088142529621359212514342749994654642485043260541382744514934271916467266401576479032565921927836519409705272930634193323132686575077523794457064773363127687433778082093406465389330510922693514820635205147575466569689477587002565428839278948837952805943385531070330323571412534969185037461327718853447910992630260550678761294706592215639324819819075492964391572019517316478789787346491545602786372839695062518254233517775327390132274384023291718650360173557497900176273396974522074303908626859913943434630407007879465606261456329686001416261446983230965153904504205898762368541039789941896488604241924234149889,
  156152049217093879411407960858953087882467337182233243868422382921701468485236110345513147553315956645897470329924163631024411823192745341126642380565275967015494385249998233476911889897843328836626985628998409612770049570357220569228303232209760711004494026316524103597945167753957048300151851635381077596635498140286397185906410975728227234749770333768031236202723504137571256004460377456116302217184918377276226717785481579613998496819908232720333785943086892779768856847328623199043312763358480554432462873105559220347034569571302312582481423486402330037108271163934355541723989584015020840410425172349737718781400408,
  156152049217112861740848883811781880998004651647565972357813720015019632413853563303618358563232235235589649109899709969656234877358328811880569284470984115089197783223487398866041686811723509453701470539654526021616658239246234522291639361023272734947735193618375007426319800947503287727229398884474713703428243212564253788465592179257161184519433018571817052206318568831661860585198063963328341253629669287901997636230442586880771487211420684598921341118300487713098717389704612225828122427563012604001359325754993844372403436937419268894171422851743111600771338856104442326688150711088210384411975877242830201101309270,
  156152049217093710679590700296289017877837994001308787272395591431409378273320847757735635239031448265457666639694075547645734370492237241147755069703734488358242311580736583794639276477828347877536950510942079009149577611201464105863907517466557713588051451529463739343098086634070134814831495231094531726574603877636113170685220088269987875611919291328578364946079440422270634829451660054624473800056586051064034778514855442341696656077674067851305742095824079297273632490950348068322791534270222701495575596004543754587708037169681582311601930142486786326883813124285026972195285975548962002421206614570339613439688703,
  156152049217093710679590705133736560123450445775841012412920183569720917029361054836271104394187266670848755709011595603563905918398242860704981202942912094651936476222046348334258016046190663838648500139325487172698268124156890115107907874900273879861546881229120568555195184077954083538610459957796608553405923280170711733398483353313028628855273580791433278624939525380207466961328902636986264770423031987207128942132688532035146481147521034834537099874901017757669033723818929521143748367207904520661012745226660476079622993493036188829609632249674697137606805269106119723546016732802413799209664811680255429471895552,
  156152049217117248768097449038204849632264543661717885063048892340337935698979084722252783761083757364855553643162662782586482209664516145611952437603632225235092820861882461452095332586055378545294980110126461574571382018576709609912838994535497027683366496032074286087498236438571984985200910821535832022544241789997480504916807012834655463116380773584314925088261366459351888004968710860885139681575582166588904581548787281413540960830374939934393902389749066203238483121424108216627094510600624629148662756198783689892745825639600519051656713435350939061542344632747206322921950047864851549292852353790822953751937024,
  143722035349044130911708543201551601214271406512554438840407694256064714303321511295823685277638964531549245719864913162813705063105550745697822327318264188279474225539102993394303653221253483759489720940744379192687101985934835595699124714108821394173480047301762615155156102893059323234102822374283275078191694405815866887543056425252284100617685512984871696888692170900621819666722452007496516106847762733611483534779702464760281377456305979866113334324180065808797981339869798662827226748024383162946044661218124878955337469632839003186944320549742129647895552762110804125713160512523745749567046998218178114430697472,
  143722035349044130911708543494730240137312793990894779146485713776196181066743338794642252199459286005710047152819530443429094734053924428386986351677192101768301279158528857940923618685461247365604334200254621017210366234496717990640192220677453483344549305540059633095047084085146170130902241278005681256825626310456717324427370245427986920062326994383949088932788601481454843975795501107227082591863993771482956072965746570641703200544903491237210554637579773330212630333288339400657361267143878196073732414804615611122315466552172641612279132664035723221959797660940411039101938006170857542485251891206561975320444927,
  143722035349045733863972438838917808787242167572254244750010365181208001365996710436263809380223050453159163279408327441487675446077202953860588036150167785779550812204867018640238390444526836393775061703937175075927259504094220292822491727144963830502219708194433902957564072607570898789722033230462412479327007114357491392103929647893826909516400783297620822695849150166469182245064756759254456284120457814508141242648560606285732983087751582507588881053856996014699682652326320445009388383552571578365340093915504507149719913109671022570184588665719233326109895190787879398885992380329581260376363648667566802351423487,
  230732132425237558967275036563796519306861536120431562204032252725803082769386061831001730699446357421330820286472114881287214793098924325512787030275040178350359581883172569873997602874024578632097755730114760254654490065433629622906257730190197941862346220106178689855726625087727996899296194229276897589741313524495089770449008592485267644170828108805763416244407147712961471002723006556223234963919363361471766139804354697781980865660503108339168474108193013348305192573719928878961651071754695004791677383971589352096181876575587092965646894717781177171519954396654207902446178393695644128539435548946180365063553024,
  168582063085137722297503516307251759413497565852129330445517796792038606867577786909949883777786846768206638000189675819812862046193633173136489437897322349979081473349442590266522202413314609105579893002938822530548098013835645759383224313551613283531346511368240953719005998146331030473751645855016294217225543955141515287612859437010970981381862083279003582950557907405789401595280795069850827196301029984275728606858916249615893313230083467119584642744467109932354603955085584228755463213923066403174473084131872384800232823361848109807538910716274316718012367209533458744751291580386687526756207642553825152143283544,
  149937042283102751525008795984053442200818843918373072808340068988547031423870062367454202527465265252738368285947169772711798396933471034729068845695044591420690314679723844915420325947667158016057235894571784318601140887852478277593581310460308751087297108490093128625483475421418817596931259184732819078028760404237721603203881897018450057945827586170187850569367768871239578730003670181291773649976723676523783600421187908996613085264371442461076994058317188230377529988075333006338892366615911991984347212534011210707897781541892964084770195916235296056507566926720929640074034919032056933905471692681305255812530176,
  149937042283100811109110386257646428792890370874279617636432193176620998116542682567616398601099023708371121246641159238193001145224799400196217053983942370395669907167496211576000186377911420340350120140540016493010095257500553261166971643993616281394323957812069269368967735994708751806100199272080164800201518556044073705236055158838475718948809258515455621416753382205717478812054881462407206646023961103390050863356341529799926641429350546422051914823682038196165125328137367148071277165073433386134656843439236029125434900372774032305323277754183883089083230496315527069249027655301464574245562834584210989314473984,
  255592160161263488894351673805911885929978298104998689354298212822156095379704208886127075126554776637976327326298573911686084811423617411000702195576497673105254323256493251648896617499772598086698785703477429749386386672249031660755295057156436827605586915154919222681325777061085124821015064958005763345871054291343680724453941621740052501928007045315852685971292088699531969067034549389755337028382927625581413444197728919445734008218117829469361803064502608916796992296027579171598847544928331137356348879060415725608002701281265000975009038394580070450143925846013759649394799303342735762047472606145901962127037780,
  149937042283102751525008795397696164354783826171025101498637755903662824236228549700694979551584262399919475073466637643345149036725637630119318427987005772342907127028079724366484436290337104818317957258341852989077342122614013262182275411035420490020428560353234337343544422596191195212749179920050542134256998498325093767822043327364870617965917256992335863015763611212881410178259788081263952109555454571902051999343511678129109491990796534861217210013508838911218516221229185354521016822854879617454131079492606489344754549072164666208663610613138049080292569696582060661669834276864356656238877421192686848142475266,
  168582063085137722297503520485047364080131750566478478563559195456264133139302802209399789231034659892733887168236042028135184528690405072058041251992947121873575664917576647821104673335551525129361634927105333312350368376680718063442921397567790660375069975182614931022232719761753792761852362327246541118276569097544347091227631873664999224051004354969469131085190895199675992637634466818781441171865216710762262802545632697697492562543925531465513460697749540356855169245697871145496632217768603073318460724996819269563644229589781237329800339474733251740452608177406443245735620114072425238746771075502533793969165656,
  149937042283100811109110385524699831484025315898555462981946385152647518376023394502486844080135976986860016714730532631110434967459143432254980690940099528916993516556345942822524980351963599802650992070317940025778460719223116243880014714932753296668083378871552591417416944322997605628968797634213028919307623582234243063841185237126952543969763191755902416385417422410975142501440342052403125263792322511483736954264108491918858928674130087573363242967307572778561929991377606071656473262443823527957985595728242551023549196280058362173924496378673467682418114596524385858910138411462227824318170269582140828427485184,
  255592160161263488894351674025795865122957787900245172094498548932552673258860132149416856970296359603352269156459585175484344941516197890461960774419991111185838480227003526509360738027615157800410134841807236199596872886179466225351610155693496969011442160489286948533087285845943267195718158976023177347808107065726787875607115250545528292217407446456685255599463938141592805721847621483856721356378320366856320655156027476493051421613124735792450627598586867728722120082547604250282811233252247518042112125672793405020323640473829891949646133833712391717580633556145947890688124322950792650292253365003544928359634260,
  162367056151079101684203264111107196273048822472768729034299218272261488309008765323442232166479751787466028085637143177231219527089732297603514165511185780788698312240090637510248246652880573570141686767420861225219810955157140321268634671863489564805033816930643147680478768537264145777788128282398771018428231007764860049309577753429349606698346097092291484898692141661091432530849805447200353377217798363548124979080353378272969703264637025283465786811316491679075892068028011699577880071867388301231140417299425625010307103549501866807569932918583403267080192315091704622378612764369588617770262916284970757101977598,
  162367056151079101684203268582081439865828613272085701663114004700448921643258203298128947304591466110623171853888572280109476777124875550038852769333361257489677179682090789570134138708663329924223553411941701210386978644058336898582407362051786241022063816500696304655935435178377359984846827536987673606368405778242937228916279383040727064220052036328642449641040316311701154065650341434920671440046988799069522048822375512957716251165726871573840885131258791943419777001969020603471360779358207969851877675212913887654743039242155574398328292346187963527768274232203985400796194777697809465310731436670668676366598144,
  143722035349038984591282340587929658579101027424579786468563529015322261373497429209123857665063749714191331992290979994225072493849498278676652719640571331928444333207569228281488013739660439009686603304563040349488654612323964220690685598378420773217434930890554914732917193753931840116239692863903589190775693013472439592329035933961837679054379693038558021168649869393056962478607192167864688220777898060544800818927699667617764126176786374447922128194912100535462954128094254115811920602202748900147766399034534774242922013091163097260777362516864031802994187047953292427666427825905314933216893797648383417419563007,
  268022174029308850366802507986520130939755564680934944454597869843607625585435496874762963598840645870783910510116705767547386792575581692595114560558357995841393041283566587587712565873226406479530890250526028853787666221202172853656275344523605267045848942285021775203851182643502830769530724440323943974710079290627760906616019523626747108189815397471429892819887443755693343105627905261704104158102009786003039980993476865014142101198140955309357138589756434681500600149139401366739781766099151173212363012560497473392167735827932254920572045593183394186712252917546696650073911362668590374949278970930151685883953152,
  149937042283098111400034338411093844071676200894683697819015691910502486879304903060852722456934632724335982126923956827168537958811127478972965318482262277560085195006807010553498571804754270519321950676314778251619650174448371838125403491460716382427296147133426690905932364794569120550858998555165380735405198739292220480434703634706276928474225242167444381858302419002844908731054700892839126269262570895590642969344244486553931945846717102742230254432484064218132370634748612170279297813101289611294673119971292860575971420708444435057153874802166760725374267163340040756981157478050890137670763101136614656514719745,
  149937042283098111400034337971325885685876412001966243308094928714961493087375931397962251475013666295398858877331363535849104205393991631770644214472224337141992795764394489179465094805066308842620105316981637627405102955310338129845974710092217584152911031976976397451456267653823243772570940779832779632984358228296973252029059546623449962306246796605388460305851411827025071274384834882263793666535957880676706772383638549329749089917875111311413321838902852861015238227570270580601320218728302769554798674813278020866026993787036250188407200380527115053339101853002707505386152472417481087368359745463107787046256641,
  168582063085157042090578943674226273866798037586199908626685320470384229429765118884557533801564541189020887386045600481218784549099614435036198197076766190437302928776564402145940761176218912254104841365837166961158728119156499376665944104775126593405571635249998579490005358231173039948448983420914850987801164934640421720155781571699254571468149151086190001582534708530642617333550372268127343285539562798382126679560735855861030214233168386591471568751238934047221006727311667635100172639329532875534094840183281871145035501209605168495497946867276841556859202767737736325704985627433539327530190251010395103198270807,
  255592160161264501285255189906840779458376724695335700520941640288942022293058927389707206904051149087458449964367283846670124158980521447435328706751233360269434213128643205771988394209681161892384838346470132154507014040756524550327563546541559067974327085913206871701965097679118220950673894766521447023307249111657285148126624095734559319407402017532409802431255322761759198019324712387126960489077353126709100787991265306602789134537928585925521836605539394025230006205758407503872633805889689186021287415535409521509963088987425396257991935517640643080613352243124946302703913998049563905471986612496377125348398420,
  162367056151083741809177721097709516556156447749110132713921282265421825665932411963284489261129381463049521032179823993407830605004242448750576727025118613318515946164956334772459633193545468114552089208581846479458877891928085188381608742036808825023179836319751515881821746687920359246002167568882388779309227992568852943986838451291772184042888583905126671515570729440145312136435396855758334670081313799540295765502608407062783786161634290037038481730437243378347832096483489336918744772728158150610076664668111222990598415674638900280099125548387019117236982269663739263777816729537551206058757825448951914979917823,
  143722035349039659518551340327683294609023560346121861005519683231136185730376378401185751562588084928868979754904205003915760369811331711764564729026724238763367882867951345473414495464144496129774111038012831310496422329314120556418445119644957294071175834074670911237841935870436798258472772223381216888416498800032207525477324141057834372006020765718179754309452404625494033836325517780962431655117408069594855823430181004719599313497396924239137438131424636153965076267774169324224487469792623096639421339391616020962657082650951171859268665292270352663849451891946532811013642325224316722917674976811873642177626111,
  162367056151104327090882543572521482988297118184595871293264880355974633185335867025959984179250148006382244875600864665563196021651939156604430303984570898181798789380879891814484678472158446673574710568007860295907198154236988621568212335708953429870067733242920025733795746542120300647553822463695458997648359545256428825282887619836485764147913370639988984470000742013735257626726433973982365631894051235780204822543793223661442149467792086786522420433005406663336079186440658568688679309841290218039416202498870260089501564415101291876981609147169751905446307461677423780469997943577272220451441445215767034448576512,
  268022174029311887539513055629654873946012375066206529733927143894752981766353216191073292244252625829812860608944589465317794594580425198208534142658432696985844758216752297219534596266820516922957624850532207468124889726299516819731680398138244372153193376176117491265159427781452083680029913228132667831987057743146064636657571972156657572001488268561105566929805662825633546038068483601030609825142021787950088961338412812487829205115693803353925043556789997638833969494379175934174770860221436935705877057882891416859065599065091200598026879794875177103748124886314248228397152478663727969210787129140681736571584512,
  143722035349039659518551340547567273801804061769148457152894548730254510517410139670648151261807081499716144701477403973677337054837024564537234724996284766057392002575054697747640451873957403698937832165222618507261160427964291339849004809494063074640992840745091160293815290072746694670957249870267827473932800237251289197766927584689479174507789871971876167327437625491287138529156040775170178697742538654852397479434398903774852291184438634310594286042721361582786072353185474734167566756511859222381897753552463098057975190613704419993193862456966979657753771087381760953745430907889520544704536826778856310263775230,
  162367056151083741809177726374925017187696040974580629818251356955884211242496369064586600229669076419753613029457700282301110011813420777751505592024645231288042563029432537180711140170105796580745430616167241744897220233259565439123859140233477464513917618278003961467705809206845660547176673626689577396539753226499789537845120643935003643823043096907998692065775059018060065903616725736040819945466522566622220568352597040642920448766884590535229847743454954543269438856647437797340427975094050013379978635371552458884603839485277847895405061233384470957354499385356816015935964376146026664334506826503322147496132607,
  162367056151104327090882544525352059490141662955566487942910375161890503102202402524117136609557754998828519565129592063355361219303443026648969099113874879367828339300152661337232782875616815542414927421820430894066090500114787518899671075483600599824476231760260880137644408413126555205854391927161882941640054751337298889491216119890154857488348582920598794459184845280077651079438468841331325676130136818933098876242937556878930791669242125470517706038884108987808121872420885590842384118609547340618149929414949031586772067236589396288204726675597346701983475688657499779296751859900395125592136119486413690221101056,
  268022174029311887539513056289306811524950844451945977954528152243965406325503566783570214525325291615894941038595836980139884383514643325095416013376407017261441365807645857756960306573083608893438477414270276199371935510193733412718707914007289083849120929063678705129023983504731724771698802818768538448855114764417465416211549963246276947418709199741285445658516436275153769076813929021827715084869869194470550872915805137973529911560487733588802460751812800826678846594394523046076129997544897776738493023889862018049400472160437973461671466635065782944664272143240207567878456332485079356743422881669216426411425792,
  168582063085142193690660718961236086826155939432865495874065391701311784776503208990216345781533338462928597335724760522798634418010717380962876009070179929402644818086896215043981059704920132484773337311077090861420357135343307848024394767406472306627408772276536890601512581621617815325334892406595733530364729293618023538656059062032387532182136937396945235744016189414611173331865824284613785121778589485853853609537973182311270204185478954171514097885581220439104151483698885516933259474148207606675618356270804403795303695789118982468836141819360332116322698052669515634925589303520910236999774712712088672827430230,
  168582063085142193690660724751514205573604976443480024730167963601636964118453486673453658912864558962782907255632431542527399359666903836690612284271522538122860279996321919509928204534166301326715678459712659739096156880573751866620794893298554446785589134576229422028199072126716852713956428472051502941512942940615397341225167391048794516407326654560978816115499809562842639334136266038154419209171679686608032001225173271312816196394031870023465521354884557177477136352289507730496480240196007635962048579181433821228370938382352486957649616357233117874836738635801170618289305251923415542216646711559249860014462293,
  168582063085169865708690153482898370377916300103196222054769365381791112766055940867131705995103012519389789161626855592271847766280277397385920814959087123285510840518501412689686054020813368766543748652542843081864356454180925889840043675492868398873417095454066848942432578629785738967844810539300467013792137240232681710695239420853251095295817728490164140441142813897340614233457589115543206980085803412368447491786833807194158322549948462333041570064578346861684150846823193612238500346923487695592252919826083061846193569219962165572664999628214131818269365815900166421172726930518035438622061491521185074543678807,
  292882201765339842248396726173047923591205496882341684357948849739790597455285967395988119780450542848968995980269660456566719960341157612309528550883027258301693535225730451437591865005806940993504011959136160260058506281332782658823884710775469085739278253329456930369900066987862809776337975258009519623560857136762492945343853021330756731627101552757178992653582846117772202134886267200014328074828364800954447649236593487353230704870029748364774508878754756747336134533417585683523549730998674521271087036295011579929273249147953264672459950555658910497998910106665359979558479138887348562290540210191587228492584276]

def corner2B : Dense := decodeMatrix 1752346656768 [
  243680616312997917246888781850301848033876902286635674084177094834013759097035480583719312165550969607022964937959888197945969026360439877468169081967804428841671913795408141132463988100261863566035163240828358962104690705132443168996942193560997822794819709465548330110164317858357816321514185344261871096154361515544520724999174332269531434931842074736591850542076479708254052994031622544715615964584561274159973600787996237936133888693356706563537900101455483593101327337990543517640045392236434066225816394850103950573392694100354214611951496251513727425022017827730116853291065332985101377028639767258845937664,
  243680616312997917246888778478959455699692948166215021715160336091400073289934298375345910510074154309930184592734418155739821255304035915619924803167756188448086684088081710143217456967558762052606785030691754582346231834004606250361133974999532144470650040810578754525436024232980815209481815066874646246074329974114184023851997301951995302677516523786997934217254127694160408249670258763499997546705128945353419367878279882800913430756746469004514108036731360569639411644632566627626037803385434166773248108728266630812705245592167351083998645975069155014196638368462219507269337953384947561483636009329231921152,
  243680616312997917246888788074318572343754324579666300685114055877414969057328553084652791017419860741084049763467158601564162952851017284107428216334436549509101501422564896248694336994816672061155919345232319858939750120031375381169809580144628064121672047509151027241189843839755171054968041612282336567784311083611216450565040102094066685421536315817057055670437540235089368685974408905597620197901910505020673134758403357771782068427174373445725587809967139784194354391787320532274863277558949641134102918249452965568359672003416350224374249327970266971622138758414678410533731705205282485038924108792655249408,
  243680616312997917246888785221644240366876917011601952293937858279041542465986144570316845740117413222037964423751974122835321513258306497530202047450241097356976299112759801514824549748525560856164938576246177248929085239505443213357693985297700209192585244895881313429745487913895006629573870831198750518671907417058914040004022468104193932412741934650302455816569050557504114122097240783711907220329137365853365870948458117625231549566160211899163475419504114289251660599791678547662618305236349231276342486565763727153142170669825473598481129510634799427146131000895953874859969840082935934199341392272909751638,
  243680616312997917246888793779667236293365351831707918269892619647548401783002128215998251502029451676269634032806981984238084461427668329887208516727957171794230963281004239998172312852623095232266337929902326659169209508012624010648551773392767663700627450880879725640861792555225968040770489794687306440470154494815253999945269412565749441237956596232151837353306346130645816733288286253384064596449863941327158121558871212080556046111023804006588780387867584486779619406454633177450050511504581919797202412174122079564238683726813292520154032364275086088716531240487471754376612774024495620262500509733006693718,
  243680616312989964492275266466510100079027872992929560971655132557271308163727647035029697007301754672782830537978545587704903442614704456165986453108222421764382023654929024210386324691909427104020660402810376091921434453497661775788831435323149669273456128290763625852839973038938862868708762329830873543401977292241646859027191343335297849893778227935751844082377171944752650264463208647666391892971952937286045751895249419024991374133774352504874369138534604205060332180921495445735008082581900477381901381095700652658900664236020410226588999269458519748678812394323755843516658670062451227040532558932833468416,
  243680616312989964492275266207176069892531001221875063667174801406527262413487243438939480332877344422562970664841352628453656345499518326392959942494255748271236351500134263204664919280148627009971931702480857349737662341966928459524178077512673900228969541197170657099150317505742291127760863061835184805331792033436711130341362382596037975591901826240909837726096158708309833239214085854691271579399243958447291995900476625440969041302715885144480455267020372118143268823449586961392108835932935350617422388828503676964671814503017383328602283762239107777491153140585541140347099949313662694864393144840625324031,
  243680616313019730516685819363241286809493648440799688737985460131991431980416821620154135917426682971038537150483252646384859720630232233672323130941464741499841383943247039147392643192271868571910959953693253828899294961796357241181459833734867967587660373891894343301752104364991114493980726855616216595203515308473896600929582379249530073215668183251475460657789590587318316069172922127913490653450061465946385600154748233636915021886293063674038628732847632491742768931539397892037517400664040217714006504864546216734588664787487107904920658069387648376205925226623988326763385032128825848765922112614248218624,
  243680616313005870001502297234093595987541992184890643397265213928107545668777125185517428772895054127281746051419146237062338742344873527747399348522810283354041150177358203210783509436864638292192516363190142114119401874180974480815437036081445694237783564033119653021956033509279469890599985171528843641530489262076483436810923997225494028146562960132474054807445961010923634786267363570130559747974928931179327403462765023541074838033107613301527427038934262703271928276643866689104195225438459681940329379500547273508140869313716893719811573754178078949407971491586253064132493759281414792598107966960041284952,
  243680616312990418935396046509718985891699134637788928024714814136682704374421460799044626666124443213043173391599588037421362517595402002793485779905567603090115938379819400001417141165574252950060232948980719441146985471087240999107323397975503693056435900130655849180095949191883271482494840586066027973042387382129991818944631236491521800376451927622593662911107682788261255653306221061330846582899109381640731948828618026911442092791911628636744429120370805319633024980137630296804455705630686737492506460948576392702200573905927322189908991464570492533457782638174009540435235506956904847949996524692173750272,
  243680616313035181582792066197605444207778315913429663687002482464560662267074271435004816691478097951947286409097303356729074367602343005894299759640263308777460633823462513193780967243821288836205867249091678620104913649408048241000519463048020146474477177590795335765644997909977907374350252760499715154137183699857612586524023748096905149271880862515791367440429773200442937953517695040078883984382715889966598270457768084649311606552834092769602603702510568614027344812019023468562099387676985383663215019503713744560696638698862142231322998487552076474877017889729669714152617586780588724192520404028892730710,
  243680616312990418935396045731716895351928509880138329900204236197798915215356193167634433638491707391248181377323665008602188066145737362796023852438326611921679421069465254047805028119624964571778088651555679257443749520996074279555552505016934912643647796963653130163321133155415038757455255620889674571463170218107908333734730155120800224542753904528545182402430214419735930354455726121355538637640985651725293888769924708908304724302790934355002166779619100033774070094614097790146645536119339207308881772970637822121276845962606970684432064954229123421243742477400194555215260156853059160730822488390671269889,
  243680616313005870001502307088786742815399378623516734313363179113799379388754227015728200725996756282848241768033044704997141624974590233223558827825225579555472096110547039362584203010402201253118760196998803119816694359758367084598364649056754153990061171744883703274068212186923958524302987013530431214949455740424756832961035140268080793689586541677214986952532394589268836952804869775414788697404387480382572031515064240507758262097202391810355691862883667916007604935427030864361989436563059257478564631294416813135283869578984369468031090575692305048856172120864116258918597432354880442148664276606839510360,
  243680616313035181582792068531611715823982349273316148662353842928128191802342529219024488667527294928086168182573752814857355559588815056602189025026732235400241294455011791621104945984457269261707397038668359957964605699992468469594319122056012746881537654666420464892090371606451987159482600832723285337494543981123897330806164663297930507651598071628310512716445456091573741117957142415104618392487939735154722523918733144409891248364740490581890386257317238572373612946038505745238234413901832941390744673148233130284828137173551847705997753508686812867613550577906803492719201435767636962294559178287880688982,
  243680616313005415558381517968886800714937340146543852828619033054507795188394043970914477339729479121300243295870704610246363298824423406517793503990313236315831334043524657792023589994810523898898940168787788105132052550544998638973628431809370252301502457116409388385205159032949251441999753536216521036919221991554313023700482604368421014878978116976580395921236271974507366644259156904066638947770899681130023717558071200123374978875160738033939611666720605453735093667878291256922252256652369415372511775179040432369770853325839105505752707967345206837122525304489739354609270965210532971090210559515844149247,
  243680616313005415558381528860916068257518814008209427740161637695582486390338746103290571306043221394134494628869867810309146101411263616214603758051703685230182152009577100749561842957570731056112583769273025486523037792483033397724936053694469794349622470415350619232288370160766644922564319110542448077342919902058884672800304948210531349694882143436396636550551772719298393627884194814551027695168304072145063395794317736822275972702327485126540156256309180748723099719426209634995800952688257647375872438192292556212848538055930379497529379930008443495611666151605879786531643422768017645828345298437663621120,
  243680616313046997103932118588421856898770432679747853788720958736330132180877940622936979724042050264555888315843982620280988232513237116070865827512530291768431133656540049318952623314972346745017436713899929548618309359494334714807776282307490370422838335722566896887602225801422154616348095893991122484933976124364361556983875925575744600756705828773833189069871627339345073503922742958534723821485938267234501641131676003532539120405954954657651151292404038303413552642150625078602851580110480345835861148846884403155228668937672759603891523643443572454928135315253015445417735553542845500007255227562886955008,
  218197676044933590816580821009578866849029057093072383571256076937565098392024737757734687581325836557072641232420439787402980428787622242477937294473292530159493773043899607640688509398810762002983553629390358129568420726249905442195277616058483644172453770727123190430886776232893630384987073153896035079186515116937601810141103795327370093066541522634616424084823085528952458924780203561391228448172365183166543327572954312728859575501190304504386004099114822803591836951744267747773923131254398541739373452298008807914784238784094510542538671396652532144285515077640322416761214636543199950393710451674400686080,
  218197676044933590816580822046914987564197121789406386946077506999690582105104341401975296864672362069287569029633355288097340209344475322110606744992174213284257499524415248949087282291332720044258055075563039390208439018631185290330565429436402809667167516651842644120542820566290782754135937710950285786902045756310746771503155128263050250777637963872950964857235567303800842387646455258198537439440228713320441919510002468223054725394966434412224964049910569740087391493425837320456939373873406409309887569869708866173578085001052036817160784274933612353169933396492927301504685613824601515251581451835216494591,
  218197676044937908026228138319146447575830713576776811822573541032180663007786364348458175938275108900139093397502336322353293615166014598918028211991658384183231894824854873050993765498095379589849464691497991028202997826905265016232169509298658202478800732955696893331067468478098432900618882325388060956039741437991689672926535579121712356276033482190578684921084926744612915515443028510627572718279312989207193990649056254184987478211529105430531235012973139122852468564035206663069810064831274673920019064878978471925689139927118840497173621338572166148392723860688504931695580881917331614938271030064078389247,
  320129437117053881936899983399714892167036271801930013063808798579440066798683598744939870922330460074746086240343042409430841955677059907973157060191854540853648208486291247761172256157788790189701309286540102479833466331629210200247307692335059410351418574229848863166438648542509740497879859542189236128259712977795318806935190911897154151633514198923361993019578038785388200197208868458421045571286885050303166596467271715242348271416130945168261667433990045965948504974769405099833657644567165607187352713422498568294330974291820994523051749010582226408658724845441975617701501718714776414557878331833667551232,
  269163556581062243677196742691024829217540808084747820797664269547813755440480034462812438198870972242991935356977252037364261756171955741435448507157740174958929400788387619780481324729963303393229623136610160076472415601428730814408990855774591589709403143339589470390507658374816546169813599400709899665149600978877732054782873479496623336493343649220882704727084812092687016397779075532061027587365610322345837587211763930831044685741879802413098713216375415663057997876482550848921785777604803237332195367525518922490965586453597119446928001536399005427215409867000348142224464846733796757324808786931241801048,
  230939146179038805763398869994212745156664662034731918032871229761445469125766085884608287715757643983021556293291860429440654127825306903017354749505558984309937952249472192897955975102170967662850965534538608226157428086501723612308914928178566877362779747139869689332709278445885195052206570772635048534027077839201940973212439864720782897092059722686751132075861038523407415294868939957963946597684705699093928139434880385933268622298694244489483771949281321333263995404418654517718572531748537302780340530996515354500433280536424646022335339167441075039490722564696361225367781007995640730814073892708804460544,
  230939146179033579667509986892878728843847021283008235076229684226324691893578199766018783299983640112824049583625812643464146007871486968581138775050374691185129717683394768162856057427288203467172722597260866062553829693840427286813857756494659996749067646509359882764301219766884735360419902759146298719639622173783893973314786938456190550153162792017866164435380914245762998376025210929465565586571362701579832340932577582221320321729090169664107297692977001955056452151674823673365869659394039184884275026858311210427731213248531125056985233720052199004034412812230660745316250111501159676289331168544548716544,
  371095317653043929645680536228620774063578614944682220897343872329187532940606913746480139386378544153235039585383487430601226403768512390486999975414304325961652415658521823520776153624280721359917112233263999956831754011545727739182985788101688454545874837479504209136632574288723742114571294495921052918835293437695050508999597653302310938437768778741460125417296051366949351961089849900874175025829806868008762213768922910693142939424039599258036644836638452757545158056374766980945592233800152157304344427729485477324744416025267911952290139622841843144951050339056181237942645904233365246076788846206500820308,
  230939146179038805763398867919540503726550521278711139302722430140006925983138700930979928080978890178164496579012328502357467755373650572770595357879946375709697218412594382340383987104106878739772536361310184232101589158889657581201375575194311097013450220832005720562385151487801553537683525150117360755699793535158583221670142395072128951487945064298207941333627925826901579886553028799838324505818685231252394274208139086785190097579697441363725743098956254271465257177437077385666193650360688055497190833446286766668041967101458832109997696737129567525488620864726038906016881264288985251512102602123562188802,
  269163556581062243677196751249047825143733258055988641394282625635573297773721458327576753724206979861396703494304631489456313272346849015112639809861662262260140546450062658115302722881583935067713730470344703403002570083863772926210727829067053685721443615920610672420411443981676751754144047026353424247168151927533694742697897661554476727530003151427790300187356677483491596780757280424899300941676066266254255214806915089819371146026737465309886302131458601573159704634345474773267966202940093336094080622506400796362229682692526198930453575881072183870804457137310643058815054246577153983443950273467971360088,
  230939146179033579667509984299538427051838568817249300429735022878234580590309404436651155992805159852231658244134567529109193867106264777314725741536142446046850852296589927339466653465698868525760357948430909707265807430030915010684509389288789529653113549505022758531189131479386331335521422206073849962541376866732902939223417294989064296264330451695254872474314115815626869050221842395642735041565587266638174493783539525769127842453063875099564041882011815256025374957974687848839663606805579473079306735321039286404283544774885019721400606850774338903008979621750426163356090489590661688853130407908613292032,
  371095317653043929645680537006622864602313292731311175903238331685945598113968381712346927456978255911763907628843953865762868431937400566010648277381856105345059269874600072958404478558232338602751123112524319273554920884473146215956631642430666705438617085474787697375636894642863988528649765262863189075398276668141836426729968057869642441515160779915193021669718277214508589624124160986826619289507773748799560550247123496795526291189956549877167794700054831204497650487837018296544176991815489992047576768199793502612016330711178558085218525419896373248278569762561431520603309023468449141386649249667895088468,
  256422086446957028730378695781063192340315328747971043426100839112299784420611536207568982897242296334383928094182041116491083609596510196543221998548693472527813536700395529499444631010328609730904492459033283130474212912651415337327805362917433679043551698476544943825936424879038268048247259166727487530893547298995248843022656167206696791894055976927718355118774766614402044343383310611589750304105003486024751000065411436360826568491556411373749079968665932100132924014222378824306281859348476515212873377829589014463239559550110140972663331134996914036166600824745419330529812585400081389634111772991137251326,
  256422086446957028730378705376422308992553286611266437732005222070819721638994121017726910256410020624156111727177595418289854491181358715990734788451712304010360138139924307853023009020974016343321851183715136701512595177068555289594954542799503951304644675603572844287636029031485706469779492367230079004842533822752100346551438416097392939485166031100394118390682385415686474973449734144065916960176590146405956698335073492445788757661446774198067689625612529264570915018148149142127009584475578662599389603783378699691398378770417461857283136015507703371453240969714744685057417909347971438131590916096351272960,
  218197676044919730301397297583761025133256062864651182866794120231971071059864197826205894959703530501583748178767921722614098681516380884071702987563096643222313799048917623068151431014102880985592635714188674835691985864289825614089192681422165564879852992250324236478176527135045492188073348237720397065347880653424376375125612118337561701783759942506728519408946333302008264008297107674605928423695150713252833021930135489182334237075531555430686746786336733622264831384596924445181735084702747884525251244888149504474989568298382644140357953839700020256234009094652512159441012258318805904070611204418345893887,
  396578257921104393309461926348895167146802041658490380903390032735905809176839629864197743860467660331817846935153220012339135867368180732830342337511900031595717058065925037689857698850503460725350956004337620003349914490495901274359278733421085150827145852791587134851751046554844593287897922543173844659496456436721502484182363250858166056145378955037138217759468924777334927486863078502292930700710062911337848426038992161391215596637426041032086920366159519237913530163319891012121519148181507060630080871970372246240223115659108559883664711047567301729021533241843208909027931792715176851156134575946680238080,
  230939146179026308577577627829196710085271670636313765022696842713666252570586015156204698267466651101490287683637972460386904298462997760688711424992936252163740072458581244235048403107947198458967998017220907093296255007712820578840166154809544382124757011984410196098403616611114721881513506258039361914295193224687355957669033131736480649863111941395691445796284661672121131878174686604280079785150076760768053587379025215193306818900474793617419924638064693527823493250567961359673386836853784695290797420027511728637187508513120464111137137940497606900690579896998649310072553177384498900689399362209858977793,
  230939146179026308577577626273192529008542277185212479430964976455569367354221794455859494340212632617635644224496144916666374736430540396757832730893171554641770330478687975459389384357091188755610515585114159350450283969425271836970321134312048515765221092788065418698111287029745353483336404469322943278110447532394799217247061252205128951043657907415280226821446893591405861757231201311649867769220699294801725367044783156117477134115279208838803896497325840100275947959840529491198469993630051745898465842256737183761318680223925803142971750530897162127830089356095291490043446273570566284863646394136959909889,
  269163556581092464144728041917540978396454449778000156239218640702200723829033272131509417857650498214788130945330543274520686888312065393868712723610610109075288914096663403954233275846417012580976437818118053912131164120231300270090717919014623616403394357204284565850385495052865717948993832653552206273687900276680139227103476319203305521326914834092622085461156124833145197169940855986390777675923711660632318695645749102882551079525666805987267559202668628641092384521776593865785927753191941753653978829907035036587090559484879758115310676107089757957518334090334072601069107836144392155563814560400661632343,
  371095317653046656304405165917738203910530708213952849409847257253913693879423279467970124860064176461783797326353100764036412885303530117941352066732054342756049954625540616918774576980667527873501735339373163320728040531119364664472797651380325856877511097820857123915304896474557256555565217692897020230970774752198115683917048019725067223405874044375488192173328235675964635086888012551408350969502688693256142711734176304737998200492973363723014106628817100550034412007817354012597146852594049959755538998899429510278439701114063632500593704046765716756879778101561672386381294278437062947790923351575808529748,
  256422086446969525916199935871406985981594179390368417706126426538640457833164221982344212710754535411058136989556397158461647066507163008654364416705611760709019900436146378461666079178729137583090861889136638102463878859034969031175499782158808010124724167989915437678997264234320381172694359727238211043810783342722996271801976674611687138079929549139063833564756011613552935775444673801390722101929443894710002015183243505081026890062877982859389317684385191564977045978795198609738856599443290278341844243404061360609786474982655405605391521077752092342938652220331882530271811673487759511688017343596875218943,
  218197676044921548073880353441757083816944696466635655379672077401981961779937157445517598479941799511987818940710084980512202332326964322076249162749309952917659927719321379346973796515268680443760272534335943602928278734017929240896201093272140148511918545768971527653866368849419807867556151190735799459327940754700248106858218664534505532242523491290134221437053820907724389290386332243652859765435001415136906792916231313984748049572165852598544356202044380854764723058180671186002196152985848633933644761747546360126788694731107095141870620362613994930008594618801763627677138135782840319733341869915978596351,
  256422086447003154707137022144486414928188182329320640568015190339264925056763911656049604803900491175308864961139238536598601022528031262502752409084576623512442154275787716542781719121562272146687286311494267542969109687185327231776280631091245916883434151257648109148941729448677445922570343418804674264970413381000531656208902045405596858548469739798870748273385817414587418612981506106576553866716691927527658271763193559097156656956914027840103180892564320264495057417355303685345343006097472841851191054268990559150046417130671196332216957694196985807501067883627958225908771018473642651007139629268167819264,
  396578257921112573285635813082241185071454288106415401423216809295225944872928866376325218907385150900133896419923531214050968873385746079366569992703443572684772364025393850920093805176348852825413339899619729113689737560864607047569045352658975385912771819381981401568652000956755740687088550151418111668604174427497797783460494728238695077360898968069205423436546420690886313412891739263608403749079303892867044336749046866038164404192727712580147484143360646539662736373942238312754198570653126697107675855132901480803173009313713931289042961099585455563423981723303025504787779036028462325582551715576922767360,
  218197676044921548073880354219759174354754421600566549606503113699753702077231916133570676491139487060574141778756325899461718025049182467242594628140961142773380524248899870028719525470608627762832966998153330367727772796528440110901819432212815652819264307724003750257066046601219473470587495836261061744943660999411430851570270550404099602441857446832074324908852976327924699776145297604832486473148344267438579655588548218707292108019303030483934703401224291332903714289779560340232355635981167308182354050116375013446817282466217570546033809996296005855793886481651097685924175716889846290131420450113024163838,
  256422086446969525916199948319440434601497016400862465289028895038410268270362043588212715038860460655004567440667373147709242688840628710877743105073881427945247731411342333638786046834896725373288712210788347202360196999718025205283786613095694014913231737364685138605108826355984634152984813774080971224145876875088222434516316672940963535870652521613806669141413482872966959715059247405089895361372856218758842519979770378514114658003299660570536787527440117069146098477461070621010712083416562361233400044229993658993506402724714984379322485057401542934102081934466788843941143075837493094243214607764890320895,
  256422086447003154707137025515828807258931312581708403539626971890072263405227696644203531431361540202512250212336133970329125874848860043917279768130063121932482884526867492964632867466857974724406919454745300216330149505477518750462530034675712437664155082378419175383269512418816524338367758440573508433486850356784450354882448619341871651831274738578579016710035050335201455975470076889597116320529242853888738697450589864526293653312532486048944748566172002653003516860786254782213001278914427077274605664377488048498849329385771633949369439722600309074576429710163116904023926182889079793179307371016025538560,
  396578257921112573285635815416247456687658321466302266440900187510084291993329981466264809103982795499414600511945432019534331900572758325673968609813392744057497860634904127601040034388686827037335648231087234680218598792510467963442592984379951752170910748018213769752105380912834435388183320122805518444162425311891572340292737900899123824542488423983392249780472890512094175644230456376712807069184239152324271112000546074080517004784220877719062815615840346810721889876442930130666668028566110700104220711645031790737667627157305026551225903801169548114267893027255631253573848735770984754610321514410037739520,
  269163556581074286419897209480844521712703398123839589842126001086408721469009250840981804883130454876941979062031399307549451699942143872881838666306195713247388466019407980934055282005896656047232376292880727918979404694473078361972681435075778320391200156757008904101947251693635158765252397188482332267509461098691146017318540794965094374596336391590397099616054329123418011197268188548700547340376783786972761479693898407087208405545833187520239538066355133048977993240152863557815878726691365561285443231441320306384911075859909954842203193774947829770615206220375214912845952379281864000317215727549806892374,
  269163556581074286419897223744216181585991004131787262745570036508988886009532271421653899366446122873787190864800844634945146265157686939033032449426712615651282295102422268704715685311415486744432175856121300099958731366562059528635220209184909518887812739098473928499541251997205115309003975699057548754645484423852819765669033150523790286911692730283356241521425829778457091486801112729871843969927321573353484060884228062397091029527877458140712300785310372009746476636732665514386856644373210654414066808998800531708263983538483657889827145285056645970932104357218598858448794012789916936714417087076101346645,
  269163556581127001821906701243739687970685075510671469112030585263283587171137193038768628960509422973130717502145932270905805349968216779588053209898685753133891589340492609153965727919191944608106603012380319835894658787657130439701644989057318360053227637178034685219025000351302537648938721297630774607636454821686675433135972364953983691558810074097768062353388304916773601508644791365720399949075887282724244403382278000873510208570711500114757397752809380825962447452688902786610880573376786251892883313980269326455233931366685656507749142889242504112834461843073201293193512610864173825407630974618109826391,
  447544138457108074311865629179392379357350115814030958744074076554410211313018318289618785451034873230828832029871531708359236484931260229353127225951078784559745288746720537809029702563934407654120448797995265642479782836197125544048489505013606521491884700826653249004612343401981189331049839531824736596424979329774654277751682009672218127070715498710523448378215704476330580055245676354333414786800249239231051341933952957811991278895791690731032579054309529834676734186812558345610898536226848037778677864820247238420187376959733290577882514794356467477616202446898091589139631370445209942179610359726054135124]

def witness : Nat → Dense
  | 0 => corner0B
  | 2 => corner2B
  | _ => []

private def caseParameters (idx : Nat) :=
  let a := 1+idx/2
  let side := if a == 1 then 104 else 84
  let j := if idx%2 == 0 then 0 else side/2
  (a,side,j)

private def inSlots := #[Slot.k,Slot.k₁,Slot.k₂,Slot.v₀,Slot.v₁,Slot.v₂,Slot.u₂,Slot.v₁]
private def inNames := #["K","K1","K2","V0","V1","V2","U2","V1T"]
private def imaginary := #[false,true,false,true,false,true,false,false]
/- At these two momenta each phase is a sign. This short calculation supplies
candidate entries. The symbol theorems test them against the full Gaussian definition. -/
private def slotInts (idx t : Nat) : Dense :=
  let table := if idx/2 == 0 then table1 else table2
  let bare := denseSymbol table (idx%2 == 1) inSlots[t]!
  let cells := mapInt (fun z => nearest (scale*z) Laurent.D) bare
  if t == 7 then (List.range 49).map (fun j => cells.map (fun row => coord row j)) else cells

private def cornerId (idx : Nat) (s : String) := mkIdent (Name.mkSimple s!"corner{idx}{s}")

elab "corner_symbol " idx:num k:num : command => do
  let i := idx.getNat
  let t := k.getNat
  let (a,n,j) := caseParameters i
  let co := mkIdent (if a == 1 then ``Scalar.co104 else ``Scalar.co84)
  let table := mkIdent (Name.str `FL2b.Laurent s!"table{a}")
  let slots ← #[← `(Slot.k),← `(Slot.k₁),← `(Slot.k₂),← `(Slot.v₀),← `(Slot.v₁),
               ← `(Slot.v₂),← `(Slot.u₂),← `(Slot.v₁)].mapM pure
  let slot := slots[t]!
  let x ← `(roundedFrom nearest $table $(quote n) $co $(quote j) $(quote j) $(quote j) $(quote j) $slot)
  let x ← if t == 7 then `(adj $x) else pure x
  let name := cornerId i inNames[t]!
  let fact := cornerId i (inNames[t]!++"_symbol")
  let im ← if imaginary[t]! then `(true) else `(false)
  elabCommand (← `(def $name : Dense := $(← candidateMatrixTerm (slotInts i t))))
  elabCommand (← `(theorem $fact : $x = liftMat $im $name := by
    apply same_tables <;> with_unfolding_all rfl))
  elabCommand (← `(#print axioms $fact))

private def resultNames := #["BK","L","D","P","Y","Z","YT","PP","LL","PL"]
private def firstSlot := #[0,1,2,3,4,5,7]

private def reducedProduct (ia ib : Bool) (a b : Dense) :=
  mapInt (roundedInt (ia && ib)) (product a b)

elab "corner_product " idx:num k:num : command => do
  let i := idx.getNat
  let t := k.getNat
  let b := witness i
  let p := fun (s : Nat) => reducedProduct false imaginary[s]! b (slotInts i s)
  let (left,right,ia,ib,lv,rv) := if t < 7 then
      let s := firstSlot[t]!
      ("B",inNames[s]!,false,imaginary[s]!,b,slotInts i s)
    else if t == 7 then ("P","P",true,true,p 3,p 3)
    else if t == 8 then ("L","L",true,true,p 1,p 1)
    else ("P","L",true,true,p 3,p 1)
  let an := cornerId i left
  let bn := cornerId i right
  let label := resultNames[t]!
  let tag := s!"corner{i}{label}Raw"
  let (raw,vals,fact) ← checkedProductCommand tag an bn lv rv
  let name := cornerId i label
  let eq := cornerId i (label++"_rounded")
  let bool (x : Bool) := if x then `(true) else `(false)
  let x ← bool ia
  let y ← bool ib
  let z ← bool (ia ^^ ib)
  elabCommand (← `(def $name : Dense := $(← candidateMatrixTerm (mapInt (roundedInt (ia && ib)) vals))))
  elabCommand (← `(theorem $eq : prod nearest (liftMat $x $an) (liftMat $y $bn) = liftMat $z $name :=
    lift_product (a := $an) (b := $bn) (c := $raw)
      ⟨by rfl,by rfl⟩ ⟨by rfl,by rfl⟩ ⟨by rfl,by rfl⟩ $x $y $fact (by with_unfolding_all rfl)))
  elabCommand (← `(#print axioms $eq))

elab "corner_trace " idx:num k:num v:term : command => do
  let i := idx.getNat
  let t := k.getNat
  let data := #[("B","U2",false,false),("Z","P",true,true),("Y","YT",false,false),
                ("Y","PL",false,false),("D","PP",false,false),("LL","PP",false,false)]
  let (a,b,ia,ib) := data[t]!
  let x ← if ia then `(true) else `(false)
  let y ← if ib then `(true) else `(false)
  let fact := cornerId i s!"_tr{t}"
  elabCommand (← `(theorem $fact : realTrace (liftMat $x $(cornerId i a)) (liftMat $y $(cornerId i b)) = $v :=
    by with_unfolding_all rfl))
  elabCommand (← `(#print axioms $fact))

theorem pass_local {rd : Round} {b : Mat} {a : Slot → Mat}
    (herm : b = adj b) (h : ∀ k < 8, measurement rd b a k ≤ caps permitted k) : passes rd b a := by
  exact ⟨herm,h 0 (by omega),fun t => (below_rows _ t).trans (h 1 (by omega)),
    fun t => (below_rows _ t).trans (h 2 (by omega)),
    fun _ ht => (below_among _ ht).trans (h 3 (by omega)),
    h 4 (by omega),h 5 (by omega),h 6 (by omega),h 7 (by omega)⟩

corner_symbol 0 0
corner_product 0 0
theorem corner0_hermitian : (liftMat false corner0B) = adj (liftMat false corner0B) := by
  apply same_tables <;> with_unfolding_all rfl
#print axioms corner0_hermitian
theorem corner0_metric0 : measurement nearest (liftMat false corner0B) (roundedSymbol nearest 1 104 Scalar.co104 0 0 0 0) 0 = 567545547473813993238531756 := by
  change frobSq (liftMat false corner0B) = _
  with_unfolding_all rfl
#print axioms corner0_metric0
theorem corner0_metric1 : measurement nearest (liftMat false corner0B) (roundedSymbol nearest 1 104 Scalar.co104 0 0 0 0) 1 = 19585050869759 := by
  change rowPeak (liftMat false corner0B) = _
  with_unfolding_all rfl
#print axioms corner0_metric1

def minusIdentity (a : Mat) : Mat := fun i j =>
  ⟨(a i j).re - (if i=j then scale else 0),(a i j).im⟩

theorem residual_of_product {b k u v : Mat} (hk : k=u) (hp : prod nearest b u=v) :
    residual nearest b k = minusIdentity v := by
  subst k
  exact congrArg minusIdentity hp

def corner0E : Dense := decodeMatrix 5 [
  533594785816796893212120436319810545177191540851045,
  535045466753099513816628260721748079648267690788086,
  533594785816796893212120436319810545177191540851045,
  531852523031681410401622205874206818776526373219066,
  636297471863991986917535900636275699971593238741604,
  508813723969454007500701005925944559081364210308466,
  628132104849535132260816761082403886691374545728605,
  533594785816796893212120436319810545177191540851045,
  558521638587866084601330239895648945967183637819666,
  508082668490312350969434798989617442316760255952545,
  551227656008397160379213972534727458195052043421544,
  525583897076923810279316404789317146661690236108645,
  560710384167870968075420154700088606624070816346905,
  551227656008397160379213972534727458195052043421544,
  541605674556669976144924467850303943692692845593445,
  559106903143281435454806073650003648037622825749545,
  533594785816796893212120436319810545177191540851045,
  242781630691366297587194506945910274257232203040406,
  328562822381646230686526277634364122604704909184285,
  313996126985530371740300700894693409831589217314603,
  533594785816796893212120436319810545177191540851045,
  824553731865953794514836738875683230791315645087726,
  663318936469158627343113271053316921866857274040225,
  814205073770128097390574911275317061378633616317443,
  155246130259973351253376069882870246117952426766484,
  754650005173396187523592399496548146315650448570125,
  823836914059064923482146681098622001945008492314425,
  815648546290979415069893192229824302791618198493183,
  155246130259973351253376069882870246117952426766484,
  312539566460197598900648473143072944038732633131965,
  403870635164435159081127601586304168487525807661865,
  59098155320586945188052906234766681347511912386963,
  533594785816796893212120436319810545177191540851045,
  795252598107590664847172064548166254620016402242565,
  814218162212271788925334128673173237992531955853223,
  717928690092261637429901295203934900598319172502545,
  155246130259973351253376069882870246117952426766484,
  271936973526003121577068808091454835734366679459525,
  522462910175307726740634746457184062915230386580843,
  252984497863465689033665961364304028975749465384647,
  533594785816796893212120436319810545177191540851045,
  418009143564621183722663407467196369077089528775814,
  252971409421321997498906743966447852361851125848867,
  251541025342614371354347680409796787562764883208907,
  533594785816796893212120436319810545177191540851045,
  648888846220159740498759894417220381024047782801276,
  629944055073670069179292940619982406601396710956744,
  605896166013636137343211283285526378070887504287285,
  155246130259973351253376069882870246117952426766484]
theorem corner0_residual_cells : minusIdentity (liftMat false corner0BK) = liftMat false corner0E := by
  apply same_tables <;> with_unfolding_all rfl
#print axioms corner0_residual_cells
theorem corner0_residual_eq : residual nearest (liftMat false corner0B) ((roundedSymbol nearest 1 104 Scalar.co104 0 0 0 0) Slot.k) = liftMat false corner0E := by
  have hk : (roundedSymbol nearest 1 104 Scalar.co104 0 0 0 0) Slot.k = liftMat false corner0K :=
    (congrArg (fun t => roundedFrom nearest t 104 Scalar.co104 0 0 0 0 Slot.k) Laurent.coefficients_1).trans corner0K_symbol
  exact (residual_of_product hk corner0BK_rounded).trans corner0_residual_cells
#print axioms corner0_residual_eq
theorem corner0_residual_peak : rowPeak (liftMat false corner0E) = 116 := by with_unfolding_all rfl
#print axioms corner0_residual_peak

theorem kinetic_reading (b : Mat) (a : Slot → Mat) (v : Mat) (z : ℤ)
    (he : residual nearest b (a Slot.k) = v) (hp : rowPeak v = z) :
    measurement nearest b a 2 = z := (congrArg rowPeak he).trans hp

theorem inverse_readings (b : Mat) (a : Slot → Mat) (x y z : ℤ)
    (hh : b=adj b) (hx : measurement nearest b a 0=x)
    (hy : measurement nearest b a 1=y) (hz : measurement nearest b a 2=z)
    (cx : x ≤ caps permitted 0) (cy : y ≤ caps permitted 1) (cz : z ≤ caps permitted 2) :
    b=adj b ∧ measurement nearest b a 0 ≤ caps permitted 0 ∧
    measurement nearest b a 1 ≤ caps permitted 1 ∧ measurement nearest b a 2 ≤ caps permitted 2 :=
  ⟨hh,hx.le.trans cx,hy.le.trans cy,hz.le.trans cz⟩

theorem corner0_metric2 : measurement nearest (liftMat false corner0B) (roundedSymbol nearest 1 104 Scalar.co104 0 0 0 0) 2 = 116 := by
  exact kinetic_reading (liftMat false corner0B) (roundedSymbol nearest 1 104 Scalar.co104 0 0 0 0) (liftMat false corner0E) 116 corner0_residual_eq corner0_residual_peak
#print axioms corner0_metric2

theorem below_of_gap (a b : ℤ) (n : ℕ) (h : b-a=(n:ℤ)) : a ≤ b := by
  have hz : (0:ℤ) ≤ n := Int.natCast_nonneg n
  omega

theorem corner0_inverse_caps : 567545547473813993238531756 ≤ caps permitted 0 ∧ 19585050869759 ≤ caps permitted 1 ∧ 116 ≤ caps permitted 2 :=
  ⟨below_of_gap 567545547473813993238531756 (caps permitted 0) 670394491811566281660592468 (by with_unfolding_all rfl),
   below_of_gap 19585050869759 (caps permitted 1) 50783693307905 (by with_unfolding_all rfl),
   below_of_gap 116 (caps permitted 2) 396 (by with_unfolding_all rfl)⟩
#print axioms corner0_inverse_caps
theorem corner0_inverse_tests : (liftMat false corner0B) = adj (liftMat false corner0B) ∧
    measurement nearest (liftMat false corner0B) (roundedSymbol nearest 1 104 Scalar.co104 0 0 0 0) 0 ≤ caps permitted 0 ∧
    measurement nearest (liftMat false corner0B) (roundedSymbol nearest 1 104 Scalar.co104 0 0 0 0) 1 ≤ caps permitted 1 ∧
    measurement nearest (liftMat false corner0B) (roundedSymbol nearest 1 104 Scalar.co104 0 0 0 0) 2 ≤ caps permitted 2 :=
  inverse_readings (liftMat false corner0B) (roundedSymbol nearest 1 104 Scalar.co104 0 0 0 0) 567545547473813993238531756 19585050869759 116 corner0_hermitian corner0_metric0 corner0_metric1 corner0_metric2
    corner0_inverse_caps.1 corner0_inverse_caps.2.1 corner0_inverse_caps.2.2
#print axioms corner0_inverse_tests

corner_symbol 2 0
corner_product 2 0
theorem corner2_hermitian : (liftMat false corner2B) = adj (liftMat false corner2B) := by
  apply same_tables <;> with_unfolding_all rfl
#print axioms corner2_hermitian
theorem corner2_metric0 : measurement nearest (liftMat false corner2B) (roundedSymbol nearest 2 84 Scalar.co84 0 0 0 0) 0 = 251008470371380655630290604 := by
  change frobSq (liftMat false corner2B) = _
  with_unfolding_all rfl
#print axioms corner2_metric0
theorem corner2_metric1 : measurement nearest (liftMat false corner2B) (roundedSymbol nearest 2 84 Scalar.co84 0 0 0 0) 1 = 15187004358655 := by
  change rowPeak (liftMat false corner2B) = _
  with_unfolding_all rfl
#print axioms corner2_metric1
def corner2E : Dense := decodeMatrix 5 [
  533594785816796893212120436319810545177191540851045,
  535045466753099513816628260721748079648267690788086,
  533594785816796893212120436319810545177191540851045,
  531852523031681410401622205874206818776526373219066,
  636297471863991986917535900636275699971593238741604,
  508813723969454007500701005925944559081364210308466,
  628132104849535132260816761082403886691374545728605,
  533594785816796893212120436319810545177191540851045,
  558521638587866084601330239895648945967183637819666,
  508082668490312350969434798989617442316760255952545,
  551227656008397160379213972534727458195052043421544,
  525583897076923810279316404789317146661690236108645,
  560710384167870968075420154700088606624070816346905,
  551227656008397160379213972534727458195052043421544,
  541605674556669976144924467850303943692692845593445,
  559106903143281435454806073650003648037622825749545,
  533594785816796893212120436319810545177191540851045,
  242781630691366297587194506945910274257232203040406,
  328562822381646230686526277634364122604704909184285,
  313996126985530371740300700894693409831589217314603,
  533594785816796893212120436319810545177191540851045,
  824553731865953794514836738875683230791315645087726,
  663318936469158627343113271053316921866857274040225,
  814205073770128097390574911275317061378633616317443,
  155246130259973351253376069882870246117952426766484,
  754650005173396187523592399496548146315650448570125,
  823836914059064923482146681098622001945008492314425,
  815648546290979415069893192229824302791618198493183,
  155246130259973351253376069882870246117952426766484,
  312539566460197598900648473143072944038732633131965,
  403870635164435159081127601586304168487525807661865,
  59098155320586945188052906234766681347511912386963,
  533594785816796893212120436319810545177191540851045,
  795252598107590664847172064548166254620016402242565,
  814218162212271788925334128673173237992531955853223,
  717928690092261637429901295203934900598319172502545,
  155246130259973351253376069882870246117952426766484,
  271936973526003121577068808091454835734366679459525,
  522462910175307726740634746457184062915230386580843,
  252984497863465689033665961364304028975749465384647,
  533594785816796893212120436319810545177191540851045,
  418009143564621183722663407467196369077089528775814,
  252971409421321997498906743966447852361851125848867,
  251541025342614371354347680409796787562764883208907,
  533594785816796893212120436319810545177191540851045,
  648888846220159740498759894417220381024047782801276,
  629944055073670069179292940619982406601396710956744,
  605896166013636137343211283285526378070887504287285,
  155246130259973351253376069882870246117952426766484]
theorem corner2_residual_cells : minusIdentity (liftMat false corner2BK) = liftMat false corner2E := by
  apply same_tables <;> with_unfolding_all rfl
#print axioms corner2_residual_cells
theorem corner2_residual_eq : residual nearest (liftMat false corner2B) ((roundedSymbol nearest 2 84 Scalar.co84 0 0 0 0) Slot.k) = liftMat false corner2E := by
  have hk : (roundedSymbol nearest 2 84 Scalar.co84 0 0 0 0) Slot.k = liftMat false corner2K :=
    (congrArg (fun t => roundedFrom nearest t 84 Scalar.co84 0 0 0 0 Slot.k) Laurent.coefficients_2).trans corner2K_symbol
  exact (residual_of_product hk corner2BK_rounded).trans corner2_residual_cells
#print axioms corner2_residual_eq
theorem corner2_residual_peak : rowPeak (liftMat false corner2E) = 116 := by with_unfolding_all rfl
#print axioms corner2_residual_peak
theorem corner2_metric2 : measurement nearest (liftMat false corner2B) (roundedSymbol nearest 2 84 Scalar.co84 0 0 0 0) 2 = 116 := by
  exact kinetic_reading (liftMat false corner2B) (roundedSymbol nearest 2 84 Scalar.co84 0 0 0 0) (liftMat false corner2E) 116 corner2_residual_eq corner2_residual_peak
#print axioms corner2_metric2
theorem corner2_inverse_caps : 251008470371380655630290604 ≤ caps permitted 0 ∧ 15187004358655 ≤ caps permitted 1 ∧ 116 ≤ caps permitted 2 :=
  ⟨below_of_gap 251008470371380655630290604 (caps permitted 0) 986931568913999619268833620 (by with_unfolding_all rfl),
   below_of_gap 15187004358655 (caps permitted 1) 55181739819009 (by with_unfolding_all rfl),
   below_of_gap 116 (caps permitted 2) 396 (by with_unfolding_all rfl)⟩
#print axioms corner2_inverse_caps
theorem corner2_inverse_tests : (liftMat false corner2B) = adj (liftMat false corner2B) ∧
    measurement nearest (liftMat false corner2B) (roundedSymbol nearest 2 84 Scalar.co84 0 0 0 0) 0 ≤ caps permitted 0 ∧
    measurement nearest (liftMat false corner2B) (roundedSymbol nearest 2 84 Scalar.co84 0 0 0 0) 1 ≤ caps permitted 1 ∧
    measurement nearest (liftMat false corner2B) (roundedSymbol nearest 2 84 Scalar.co84 0 0 0 0) 2 ≤ caps permitted 2 :=
  inverse_readings (liftMat false corner2B) (roundedSymbol nearest 2 84 Scalar.co84 0 0 0 0) 251008470371380655630290604 15187004358655 116 corner2_hermitian corner2_metric0 corner2_metric1 corner2_metric2
    corner2_inverse_caps.1 corner2_inverse_caps.2.1 corner2_inverse_caps.2.2
#print axioms corner2_inverse_tests

corner_symbol 0 1
corner_symbol 0 2
corner_symbol 0 3
corner_symbol 0 4
corner_symbol 0 5
corner_symbol 0 6
corner_symbol 0 7
corner_product 0 1
corner_product 0 2
corner_product 0 3
corner_product 0 4
corner_product 0 5
corner_product 0 6
corner_product 0 7
corner_product 0 8
corner_product 0 9
corner_trace 0 0 (-236890693417102186653009692)
corner_trace 0 1 (-71189150021901863205470209)
corner_trace 0 2 (89617398160193396733844606)
corner_trace 0 3 (22842086677634959160639488)
corner_trace 0 4 (67596478543206210254464070)
corner_trace 0 5 (59653195765253020409689080)


theorem product_input (b u v w : Mat) (hi : u=v) (hp : prod nearest b v=w) :
    prod nearest b u=w := (congrArg (prod nearest b) hi).trans hp

theorem first_from (b : Mat) (a : Slot → Mat) (w : Products)
    (hl : prod nearest b (a .k₁)=w.l) (hd : prod nearest b (a .k₂)=w.d)
    (hp : prod nearest b (a .v₀)=w.p) (hy : prod nearest b (a .v₁)=w.y)
    (hz : prod nearest b (a .v₂)=w.z) (hr : prod nearest b (adj (a .v₁))=w.ret) :
    firstProducts nearest b a=w := by
  cases w
  unfold firstProducts
  rw [hl,hd,hp,hy,hz,hr]

def productReading (w : Products) (k : Nat) : ℤ :=
  match k with
  | 3 => among frobSq [w.l,w.d,w.p,w.y,w.z,w.ret]
  | 4 => realTrace w.l w.l
  | 5 => realTrace w.d w.d
  | 6 => realTrace w.p w.p
  | _ => realTrace w.y w.ret

theorem reading_from (b : Mat) (a : Slot → Mat) (w : Products) (k : Nat) (v : ℤ)
    (hw : firstProducts nearest b a=w) (hk : 3 ≤ k ∧ k < 8) (hr : productReading w k=v) :
    measurement nearest b a k=v := by
  have e : k=3 ∨ k=4 ∨ k=5 ∨ k=6 ∨ k=7 := by omega
  rcases e with h|h|h|h|h <;> subst k <;> simpa only [measurement,hw,productReading] using hr

theorem six_frobenius (w : Products) (a b c d e f : ℤ)
    (ha : frobSq w.l=a) (hb : frobSq w.d=b) (hc : frobSq w.p=c)
    (hd : frobSq w.y=d) (he : frobSq w.z=e) (hf : frobSq w.ret=f) :
    productReading w 3 = max a (max b (max c (max d (max e (max f 0))))) := by
  simp only [productReading,among,ha,hb,hc,hd,he,hf]

theorem slots_from (b : Mat) (a : Slot → Mat) (w : Products) (u pp ll pl : Mat)
    (t0 t1 t2 t3 t4 t5 : ℤ) (hw : firstProducts nearest b a=w) (hu : a .u₂=u)
    (hp : prod nearest w.p w.p=pp) (hl : prod nearest w.l w.l=ll)
    (hm : prod nearest w.p w.l=pl) (h0 : realTrace b u=t0)
    (h1 : realTrace w.z w.p=t1) (h2 : realTrace w.y w.ret=t2)
    (h3 : realTrace w.y pl=t3) (h4 : realTrace w.d pp=t4) (h5 : realTrace ll pp=t5) :
    slotValues nearest b a=[t0,-2*t1,-t2,2*t3,t4,-t5] := by
  simp only [slotValues,hw,hu,hp,hl,hm,h0,h1,h2,h3,h4,h5]


def corner0Work : Products := ⟨(liftMat true corner0L),(liftMat false corner0D),(liftMat true corner0P),(liftMat false corner0Y),(liftMat true corner0Z),(liftMat false corner0YT)⟩
theorem corner0_operators : (roundedSymbol nearest 1 104 Scalar.co104 0 0 0 0) = (roundedFrom nearest Laurent.table1 104 Scalar.co104 0 0 0 0) :=
  congrArg (fun t => roundedFrom nearest t 104 Scalar.co104 0 0 0 0) Laurent.coefficients_1
theorem corner0_first : firstProducts nearest (liftMat false corner0B) (roundedSymbol nearest 1 104 Scalar.co104 0 0 0 0) = corner0Work :=
  first_from (liftMat false corner0B) (roundedSymbol nearest 1 104 Scalar.co104 0 0 0 0) corner0Work
    (product_input (liftMat false corner0B) ((roundedSymbol nearest 1 104 Scalar.co104 0 0 0 0) Slot.k₁) (liftMat true corner0K1) (liftMat true corner0L) ((congrFun corner0_operators Slot.k₁).trans corner0K1_symbol) corner0L_rounded)
    (product_input (liftMat false corner0B) ((roundedSymbol nearest 1 104 Scalar.co104 0 0 0 0) Slot.k₂) (liftMat false corner0K2) (liftMat false corner0D) ((congrFun corner0_operators Slot.k₂).trans corner0K2_symbol) corner0D_rounded)
    (product_input (liftMat false corner0B) ((roundedSymbol nearest 1 104 Scalar.co104 0 0 0 0) Slot.v₀) (liftMat true corner0V0) (liftMat true corner0P) ((congrFun corner0_operators Slot.v₀).trans corner0V0_symbol) corner0P_rounded)
    (product_input (liftMat false corner0B) ((roundedSymbol nearest 1 104 Scalar.co104 0 0 0 0) Slot.v₁) (liftMat false corner0V1) (liftMat false corner0Y) ((congrFun corner0_operators Slot.v₁).trans corner0V1_symbol) corner0Y_rounded)
    (product_input (liftMat false corner0B) ((roundedSymbol nearest 1 104 Scalar.co104 0 0 0 0) Slot.v₂) (liftMat true corner0V2) (liftMat true corner0Z) ((congrFun corner0_operators Slot.v₂).trans corner0V2_symbol) corner0Z_rounded)
    (product_input (liftMat false corner0B) (adj ((roundedSymbol nearest 1 104 Scalar.co104 0 0 0 0) Slot.v₁)) (liftMat false corner0V1T) (liftMat false corner0YT) ((congrArg adj (congrFun corner0_operators Slot.v₁)).trans corner0V1T_symbol) corner0YT_rounded)
#print axioms corner0_first
theorem corner0_slots : slotValues nearest (liftMat false corner0B) (roundedSymbol nearest 1 104 Scalar.co104 0 0 0 0) = [-236890693417102186653009692, 142378300043803726410940418, -89617398160193396733844606, 45684173355269918321278976, 67596478543206210254464070, -59653195765253020409689080] :=
  (slots_from (liftMat false corner0B) (roundedSymbol nearest 1 104 Scalar.co104 0 0 0 0) corner0Work (liftMat false corner0U2) (liftMat false corner0PP) (liftMat false corner0LL) (liftMat false corner0PL)
    (-236890693417102186653009692) (-71189150021901863205470209) 89617398160193396733844606 22842086677634959160639488 67596478543206210254464070 59653195765253020409689080 corner0_first
    ((congrFun corner0_operators Slot.u₂).trans corner0U2_symbol) corner0PP_rounded corner0LL_rounded corner0PL_rounded
    corner0_tr0 corner0_tr1 corner0_tr2 corner0_tr3 corner0_tr4 corner0_tr5).trans (by with_unfolding_all rfl)
#print axioms corner0_slots
theorem corner0_frob0 : frobSq (liftMat true corner0L) = 800064378942591426353372529 := by with_unfolding_all rfl
#print axioms corner0_frob0
theorem corner0_frob1 : frobSq (liftMat false corner0D) = 200016094735685211350572404 := by with_unfolding_all rfl
#print axioms corner0_frob1
theorem corner0_frob2 : frobSq (liftMat true corner0P) = 833188106868147545804694748 := by with_unfolding_all rfl
#print axioms corner0_frob2
theorem corner0_frob3 : frobSq (liftMat false corner0Y) = 309633502011832428051446137 := by with_unfolding_all rfl
#print axioms corner0_frob3
theorem corner0_frob4 : frobSq (liftMat true corner0Z) = 1854389519501771443326830537 := by with_unfolding_all rfl
#print axioms corner0_frob4
theorem corner0_frob5 : frobSq (liftMat false corner0YT) = 236969924232557897945798090 := by with_unfolding_all rfl
#print axioms corner0_frob5
theorem corner0_reading3 : productReading corner0Work 3 = 1854389519501771443326830537 :=
  (six_frobenius corner0Work 800064378942591426353372529 200016094735685211350572404 833188106868147545804694748 309633502011832428051446137 1854389519501771443326830537 236969924232557897945798090
    corner0_frob0 corner0_frob1 corner0_frob2 corner0_frob3 corner0_frob4 corner0_frob5).trans (by with_unfolding_all rfl)
#print axioms corner0_reading3
theorem corner0_metric3 : measurement nearest (liftMat false corner0B) (roundedSymbol nearest 1 104 Scalar.co104 0 0 0 0) 3 = 1854389519501771443326830537 :=
  reading_from (liftMat false corner0B) (roundedSymbol nearest 1 104 Scalar.co104 0 0 0 0) corner0Work 3 1854389519501771443326830537 corner0_first (by omega) corner0_reading3
#print axioms corner0_metric3
theorem corner0_reading4 : productReading corner0Work 4 = 35764055496909690007541106 :=
  show realTrace (liftMat true corner0L) (liftMat true corner0L) = 35764055496909690007541106 from (by with_unfolding_all rfl)
#print axioms corner0_reading4
theorem corner0_metric4 : measurement nearest (liftMat false corner0B) (roundedSymbol nearest 1 104 Scalar.co104 0 0 0 0) 4 = 35764055496909690007541106 :=
  reading_from (liftMat false corner0B) (roundedSymbol nearest 1 104 Scalar.co104 0 0 0 0) corner0Work 4 35764055496909690007541106 corner0_first (by omega) corner0_reading4
#print axioms corner0_metric4
theorem corner0_reading5 : productReading corner0Work 5 = 103851397800669597299492711 :=
  show realTrace (liftMat false corner0D) (liftMat false corner0D) = 103851397800669597299492711 from (by with_unfolding_all rfl)
#print axioms corner0_reading5
theorem corner0_metric5 : measurement nearest (liftMat false corner0B) (roundedSymbol nearest 1 104 Scalar.co104 0 0 0 0) 5 = 103851397800669597299492711 :=
  reading_from (liftMat false corner0B) (roundedSymbol nearest 1 104 Scalar.co104 0 0 0 0) corner0Work 5 103851397800669597299492711 corner0_first (by omega) corner0_reading5
#print axioms corner0_metric5
theorem corner0_reading6 : productReading corner0Work 6 = 48961495694422534893425912 :=
  show realTrace (liftMat true corner0P) (liftMat true corner0P) = 48961495694422534893425912 from (by with_unfolding_all rfl)
#print axioms corner0_reading6
theorem corner0_metric6 : measurement nearest (liftMat false corner0B) (roundedSymbol nearest 1 104 Scalar.co104 0 0 0 0) 6 = 48961495694422534893425912 :=
  reading_from (liftMat false corner0B) (roundedSymbol nearest 1 104 Scalar.co104 0 0 0 0) corner0Work 6 48961495694422534893425912 corner0_first (by omega) corner0_reading6
#print axioms corner0_metric6
theorem corner0_reading7 : productReading corner0Work 7 = 89617398160193396733844606 :=
  corner0_tr2
#print axioms corner0_reading7
theorem corner0_metric7 : measurement nearest (liftMat false corner0B) (roundedSymbol nearest 1 104 Scalar.co104 0 0 0 0) 7 = 89617398160193396733844606 :=
  reading_from (liftMat false corner0B) (roundedSymbol nearest 1 104 Scalar.co104 0 0 0 0) corner0Work 7 89617398160193396733844606 corner0_first (by omega) corner0_reading7
#print axioms corner0_metric7
theorem corner0_passes : passes nearest (liftMat false corner0B) (roundedSymbol nearest 1 104 Scalar.co104 0 0 0 0) := by
  apply pass_local corner0_hermitian
  intro k hk
  have h : k=0 ∨ k=1 ∨ k=2 ∨ k=3 ∨ k=4 ∨ k=5 ∨ k=6 ∨ k=7 := by omega
  rcases h with h|h|h|h|h|h|h|h <;> subst k
  · exact corner0_metric0.le.trans (below_of_gap 567545547473813993238531756 (caps permitted 0) 670394491811566281660592468 (by with_unfolding_all rfl))
  · exact corner0_metric1.le.trans (below_of_gap 19585050869759 (caps permitted 1) 50783693307905 (by with_unfolding_all rfl))
  · exact corner0_metric2.le.trans (below_of_gap 116 (caps permitted 2) 396 (by with_unfolding_all rfl))
  · exact corner0_metric3.le.trans (below_of_gap 1854389519501771443326830537 (caps permitted 3) 3097370637639749656269666359 (by with_unfolding_all rfl))
  · exact corner0_metric4.le.trans (below_of_gap 35764055496909690007541106 (caps permitted 4) 23473309664207139553061518 (by with_unfolding_all rfl))
  · exact corner0_metric5.le.trans (below_of_gap 103851397800669597299492711 (caps permitted 5) 42428626372700532839954585 (by with_unfolding_all rfl))
  · exact corner0_metric6.le.trans (below_of_gap 48961495694422534893425912 (caps permitted 6) 28409756760913732287769352 (by with_unfolding_all rfl))
  · exact corner0_metric7.le.trans (below_of_gap 89617398160193396733844606 (caps permitted 7) 31275183801269520736772994 (by with_unfolding_all rfl))
#print axioms corner0_passes

corner_symbol 2 1
corner_symbol 2 2
corner_symbol 2 3
corner_symbol 2 4
corner_symbol 2 5
corner_symbol 2 6
corner_symbol 2 7
corner_product 2 1
corner_product 2 2
corner_product 2 3
corner_product 2 4
corner_product 2 5
corner_product 2 6
corner_product 2 7
corner_product 2 8
corner_product 2 9
corner_trace 2 0 (-101088026347064706756364060)
corner_trace 2 1 (-32956870976558154351902726)
corner_trace 2 2 (36600963779176067647347838)
corner_trace 2 3 (8360162796841880707399683)
corner_trace 2 4 (27198207404401990333337240)
corner_trace 2 5 (24266929586987479138246117)


def corner2Work : Products := ⟨(liftMat true corner2L),(liftMat false corner2D),(liftMat true corner2P),(liftMat false corner2Y),(liftMat true corner2Z),(liftMat false corner2YT)⟩
theorem corner2_operators : (roundedSymbol nearest 2 84 Scalar.co84 0 0 0 0) = (roundedFrom nearest Laurent.table2 84 Scalar.co84 0 0 0 0) :=
  congrArg (fun t => roundedFrom nearest t 84 Scalar.co84 0 0 0 0) Laurent.coefficients_2
theorem corner2_first : firstProducts nearest (liftMat false corner2B) (roundedSymbol nearest 2 84 Scalar.co84 0 0 0 0) = corner2Work :=
  first_from (liftMat false corner2B) (roundedSymbol nearest 2 84 Scalar.co84 0 0 0 0) corner2Work
    (product_input (liftMat false corner2B) ((roundedSymbol nearest 2 84 Scalar.co84 0 0 0 0) Slot.k₁) (liftMat true corner2K1) (liftMat true corner2L) ((congrFun corner2_operators Slot.k₁).trans corner2K1_symbol) corner2L_rounded)
    (product_input (liftMat false corner2B) ((roundedSymbol nearest 2 84 Scalar.co84 0 0 0 0) Slot.k₂) (liftMat false corner2K2) (liftMat false corner2D) ((congrFun corner2_operators Slot.k₂).trans corner2K2_symbol) corner2D_rounded)
    (product_input (liftMat false corner2B) ((roundedSymbol nearest 2 84 Scalar.co84 0 0 0 0) Slot.v₀) (liftMat true corner2V0) (liftMat true corner2P) ((congrFun corner2_operators Slot.v₀).trans corner2V0_symbol) corner2P_rounded)
    (product_input (liftMat false corner2B) ((roundedSymbol nearest 2 84 Scalar.co84 0 0 0 0) Slot.v₁) (liftMat false corner2V1) (liftMat false corner2Y) ((congrFun corner2_operators Slot.v₁).trans corner2V1_symbol) corner2Y_rounded)
    (product_input (liftMat false corner2B) ((roundedSymbol nearest 2 84 Scalar.co84 0 0 0 0) Slot.v₂) (liftMat true corner2V2) (liftMat true corner2Z) ((congrFun corner2_operators Slot.v₂).trans corner2V2_symbol) corner2Z_rounded)
    (product_input (liftMat false corner2B) (adj ((roundedSymbol nearest 2 84 Scalar.co84 0 0 0 0) Slot.v₁)) (liftMat false corner2V1T) (liftMat false corner2YT) ((congrArg adj (congrFun corner2_operators Slot.v₁)).trans corner2V1T_symbol) corner2YT_rounded)
#print axioms corner2_first
theorem corner2_slots : slotValues nearest (liftMat false corner2B) (roundedSymbol nearest 2 84 Scalar.co84 0 0 0 0) = [-101088026347064706756364060, 65913741953116308703805452, -36600963779176067647347838, 16720325593683761414799366, 27198207404401990333337240, -24266929586987479138246117] :=
  (slots_from (liftMat false corner2B) (roundedSymbol nearest 2 84 Scalar.co84 0 0 0 0) corner2Work (liftMat false corner2U2) (liftMat false corner2PP) (liftMat false corner2LL) (liftMat false corner2PL)
    (-101088026347064706756364060) (-32956870976558154351902726) 36600963779176067647347838 8360162796841880707399683 27198207404401990333337240 24266929586987479138246117 corner2_first
    ((congrFun corner2_operators Slot.u₂).trans corner2U2_symbol) corner2PP_rounded corner2LL_rounded corner2PL_rounded
    corner2_tr0 corner2_tr1 corner2_tr2 corner2_tr3 corner2_tr4 corner2_tr5).trans (by with_unfolding_all rfl)
#print axioms corner2_slots
theorem corner2_frob0 : frobSq (liftMat true corner2L) = 350343974045954870920813937 := by with_unfolding_all rfl
#print axioms corner2_frob0
theorem corner2_frob1 : frobSq (liftMat false corner2D) = 87585993511511503963364724 := by with_unfolding_all rfl
#print axioms corner2_frob1
theorem corner2_frob2 : frobSq (liftMat true corner2P) = 395959935440869488588285148 := by with_unfolding_all rfl
#print axioms corner2_frob2
theorem corner2_frob3 : frobSq (liftMat false corner2Y) = 133596272507751068492249465 := by with_unfolding_all rfl
#print axioms corner2_frob3
theorem corner2_frob4 : frobSq (liftMat true corner2Z) = 399135269603295106398822654 := by with_unfolding_all rfl
#print axioms corner2_frob4
theorem corner2_frob5 : frobSq (liftMat false corner2YT) = 101721348163171808781358538 := by with_unfolding_all rfl
#print axioms corner2_frob5
theorem corner2_reading3 : productReading corner2Work 3 = 399135269603295106398822654 :=
  (six_frobenius corner2Work 350343974045954870920813937 87585993511511503963364724 395959935440869488588285148 133596272507751068492249465 399135269603295106398822654 101721348163171808781358538
    corner2_frob0 corner2_frob1 corner2_frob2 corner2_frob3 corner2_frob4 corner2_frob5).trans (by with_unfolding_all rfl)
#print axioms corner2_reading3
theorem corner2_metric3 : measurement nearest (liftMat false corner2B) (roundedSymbol nearest 2 84 Scalar.co84 0 0 0 0) 3 = 399135269603295106398822654 :=
  reading_from (liftMat false corner2B) (roundedSymbol nearest 2 84 Scalar.co84 0 0 0 0) corner2Work 3 399135269603295106398822654 corner2_first (by omega) corner2_reading3
#print axioms corner2_metric3
theorem corner2_reading4 : productReading corner2Work 4 = 24883723120402216690996594 :=
  show realTrace (liftMat true corner2L) (liftMat true corner2L) = 24883723120402216690996594 from (by with_unfolding_all rfl)
#print axioms corner2_reading4
theorem corner2_metric4 : measurement nearest (liftMat false corner2B) (roundedSymbol nearest 2 84 Scalar.co84 0 0 0 0) 4 = 24883723120402216690996594 :=
  reading_from (liftMat false corner2B) (roundedSymbol nearest 2 84 Scalar.co84 0 0 0 0) corner2Work 4 24883723120402216690996594 corner2_first (by omega) corner2_reading4
#print axioms corner2_metric4
theorem corner2_reading5 : productReading corner2Work 5 = 45067379821902206365452135 :=
  show realTrace (liftMat false corner2D) (liftMat false corner2D) = 45067379821902206365452135 from (by with_unfolding_all rfl)
#print axioms corner2_reading5
theorem corner2_metric5 : measurement nearest (liftMat false corner2B) (roundedSymbol nearest 2 84 Scalar.co84 0 0 0 0) 5 = 45067379821902206365452135 :=
  reading_from (liftMat false corner2B) (roundedSymbol nearest 2 84 Scalar.co84 0 0 0 0) corner2Work 5 45067379821902206365452135 corner2_first (by omega) corner2_reading5
#print axioms corner2_metric5
theorem corner2_reading6 : productReading corner2Work 6 = 34454385859033790657418488 :=
  show realTrace (liftMat true corner2P) (liftMat true corner2P) = 34454385859033790657418488 from (by with_unfolding_all rfl)
#print axioms corner2_reading6
theorem corner2_metric6 : measurement nearest (liftMat false corner2B) (roundedSymbol nearest 2 84 Scalar.co84 0 0 0 0) 6 = 34454385859033790657418488 :=
  reading_from (liftMat false corner2B) (roundedSymbol nearest 2 84 Scalar.co84 0 0 0 0) corner2Work 6 34454385859033790657418488 corner2_first (by omega) corner2_reading6
#print axioms corner2_metric6
theorem corner2_reading7 : productReading corner2Work 7 = 36600963779176067647347838 :=
  corner2_tr2
#print axioms corner2_reading7
theorem corner2_metric7 : measurement nearest (liftMat false corner2B) (roundedSymbol nearest 2 84 Scalar.co84 0 0 0 0) 7 = 36600963779176067647347838 :=
  reading_from (liftMat false corner2B) (roundedSymbol nearest 2 84 Scalar.co84 0 0 0 0) corner2Work 7 36600963779176067647347838 corner2_first (by omega) corner2_reading7
#print axioms corner2_metric7
theorem corner2_passes : passes nearest (liftMat false corner2B) (roundedSymbol nearest 2 84 Scalar.co84 0 0 0 0) := by
  apply pass_local corner2_hermitian
  intro k hk
  have h : k=0 ∨ k=1 ∨ k=2 ∨ k=3 ∨ k=4 ∨ k=5 ∨ k=6 ∨ k=7 := by omega
  rcases h with h|h|h|h|h|h|h|h <;> subst k
  · exact corner2_metric0.le.trans (below_of_gap 251008470371380655630290604 (caps permitted 0) 986931568913999619268833620 (by with_unfolding_all rfl))
  · exact corner2_metric1.le.trans (below_of_gap 15187004358655 (caps permitted 1) 55181739819009 (by with_unfolding_all rfl))
  · exact corner2_metric2.le.trans (below_of_gap 116 (caps permitted 2) 396 (by with_unfolding_all rfl))
  · exact corner2_metric3.le.trans (below_of_gap 399135269603295106398822654 (caps permitted 3) 4552624887538225993197674242 (by with_unfolding_all rfl))
  · exact corner2_metric4.le.trans (below_of_gap 24883723120402216690996594 (caps permitted 4) 34353642040714612869606030 (by with_unfolding_all rfl))
  · exact corner2_metric5.le.trans (below_of_gap 45067379821902206365452135 (caps permitted 5) 101212644351467923773995161 (by with_unfolding_all rfl))
  · exact corner2_metric6.le.trans (below_of_gap 34454385859033790657418488 (caps permitted 6) 42916866596302476523776776 (by with_unfolding_all rfl))
  · exact corner2_metric7.le.trans (below_of_gap 36600963779176067647347838 (caps permitted 7) 84291618182286849823269762 (by with_unfolding_all rfl))
#print axioms corner2_passes

#print axioms pass_local
end FL2b.Corner

/- Include the auxiliary theorems generated by Lean for definitions and
structures. The preceding print commands also give a receipt at each stage. -/
open Lean Elab Command in
elab "print_complete_fl2b_theorems" : command => do
  let env ← getEnv
  let mut names : Array Name := #[]
  for (name,info) in env.constants do
    if (`FL2b).isPrefixOf name then
      if let .thmInfo _ := info then names := names.push name
  names := names.qsort Name.quickLt
  logInfo m!"Kernel declarations in FL2b: {names.size} theorems"
  for name in names do
    elabCommand (← `(#print axioms $(mkIdent name)))

print_complete_fl2b_theorems
