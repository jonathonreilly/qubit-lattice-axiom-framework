import Mathlib.MeasureTheory.Integral.Bochner.Set
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

/-!
# Signed samples of the curl of the stress tensor

We use the logarithm x of the physical radius, so r = exp x.
The input measure is the positive transverse two-point measure.
The contraction identifying ray with the Euclidean measurement is
a separate calculation. GaplessCost records the required detector
and growth estimates explicitly.
-/

noncomputable section
open MeasureTheory Real Finset
namespace CurlRay

/-- The radial shell coefficients K, L, M stand for the integrals of
s h, s² g, s³ f, respectively. The differentiated transverse pair is
the moment times the radius. -/
theorem contraction (K L M C B dK dL : ℝ)
    (spatial : C = K + L) (temporal : 2 * B = 4*K + 3*L + M)
    (first : dK = 6*K + L) (second : dL = 4*L + M) (k : ℝ) :
    k^2 * C - B = (1+k^2) * C - (dK + dL)/2 := by
  linarith only [spatial, temporal, first, second]

structure Spectrum (α : Type*) [MeasurableSpace α] where
  μ : Measure α
  E : α → ℝ
  positive : ∀ z, 0 ≤ E z
  finite : ∀ t : ℝ, 0 < t → Integrable (fun z => exp (-t * E z)) μ
  first : ∀ t : ℝ, 0 < t → Integrable (fun z => E z * exp (-t * E z)) μ

variable {α : Type*} [MeasurableSpace α] (S : Spectrum α)

def heat (x : ℝ) : ℝ := ∫ z, exp (-exp x * S.E z) ∂S.μ
def moment (x : ℝ) : ℝ := ∫ z, S.E z * exp (-exp x * S.E z) ∂S.μ
def ray (x k : ℝ) : ℝ := (1+k^2) * heat S x - exp x * moment S x / 2

theorem nonneg (x : ℝ) : 0 ≤ heat S x :=
  integral_nonneg fun _ => (exp_pos _).le

theorem decreasing : Antitone (heat S) := by
  intro x y h
  exact integral_mono (S.finite _ (exp_pos _)) (S.finite _ (exp_pos _)) fun z =>
    exp_monotone (mul_le_mul_of_nonneg_right (neg_le_neg (exp_monotone h)) (S.positive z))

/-- A supporting line of exp at a, integrated on a general measure. -/
theorem support (x y a : ℝ) :
    exp a * ((exp y - exp x) * moment S y + (1-a) * heat S y) ≤ heat S x := by
  let h := fun z => exp (-exp y * S.E z)
  let m := fun z => S.E z * h z
  have hi : Integrable h S.μ := S.finite _ (exp_pos y)
  have mi : Integrable m S.μ := S.first _ (exp_pos y)
  have p (z : α) : exp a * ((exp y - exp x) * m z + (1-a) * h z) ≤
      exp (-exp x * S.E z) := by
    have b := Real.add_one_le_exp ((exp y - exp x) * S.E z - a)
    calc
      _ = exp a * h z * (((exp y - exp x) * S.E z - a) + 1) := by unfold m; ring
      _ ≤ exp a * h z * exp ((exp y - exp x) * S.E z - a) :=
        mul_le_mul_of_nonneg_left b (mul_nonneg (exp_pos _).le (exp_pos _).le)
      _ = _ := by
        unfold h
        rw [← exp_add, ← exp_add]
        congr 1
        ring
  have bound := integral_mono (((mi.const_mul (exp y-exp x)).add
    (hi.const_mul (1-a))).const_mul (exp a)) (S.finite _ (exp_pos x)) p
  simp only [Pi.add_apply] at bound
  rw [integral_const_mul, integral_add (mi.const_mul _) (hi.const_mul _),
    integral_const_mul, integral_const_mul] at bound
  exact bound

def gain (x y k : ℝ) : ℝ := 2 * (1+k^2) * (1-exp (x-y))

theorem step (x y k : ℝ) (hxy : x ≤ y) (sign : ray S y k ≤ 0) :
    exp (gain x y k) * heat S y ≤ heat S x := by
  have a : 0 ≤ 1 - exp (x-y) := sub_nonneg.mpr (exp_le_one_iff.mpr (sub_nonpos.mpr hxy))
  have b : 2 * (1+k^2) * heat S y ≤ exp y * moment S y := by
    unfold ray at sign
    linarith only [sign]
  refine le_trans ?_ (support S x y (gain x y k))
  apply mul_le_mul_of_nonneg_left _ (exp_pos _).le
  have e : exp (x-y) * exp y = exp x := by rw [← exp_add, sub_add_cancel]
  unfold gain
  linear_combination (1-exp (x-y)) * b - moment S y * e

/-- A failed sign gives zero credit. The time from each preceding
sample is taken only once. -/
def credit (x y k : ℝ) : ℝ :=
  if ray S y k ≤ 0 then gain x y k else 0

def total (x k : ℕ → ℝ) (n : ℕ) : ℝ :=
  ∑ j ∈ range n, credit S (x j) (x (j+1)) (k j)

theorem accumulate (x k : ℕ → ℝ) (ordered : Monotone x) (n : ℕ) :
    exp (total S x k n) * heat S (x n) ≤ heat S (x 0) := by
  induction n with
  | zero => simp [total]
  | succ n ih =>
    have r : exp (credit S (x n) (x (n+1)) (k n)) * heat S (x (n+1)) ≤ heat S (x n) := by
      unfold credit
      split
      · exact step S _ _ _ (ordered (Nat.le_succ n)) (by assumption)
      · simpa using decreasing S (ordered (Nat.le_succ n))
    unfold total at *
    rw [sum_range_succ, exp_add, mul_assoc]
    exact le_trans (mul_le_mul_of_nonneg_left r (exp_pos _).le) ih

/-- A gapless rotation detector with all sufficiently large exponents.
The high-energy estimate is in logarithmic radius coordinates.
For x ≥ 0 it says C(exp x) ≤ exp(A-8x). -/
structure GaplessCost : Prop where
  bounds : ∃ A : ℝ, ∃ L₀ : ℕ, ∀ L : ℕ, L₀ ≤ L →
    (∀ x : ℝ, exp (L*x) * heat S x ≤ exp (A + (L-8) * max 0 x)) ∧
    (∃ a : ℝ, ∀ X : ℝ, ∃ x : ℝ,
      exp (-a) ≤ exp (10*X - L * max 0 (X-x)) * heat S x)

/-- These bounds are sufficient for the sign tests. The lower
constant may depend on the power loss. -/
def PowerBounds : Prop :=
  ∀ δ : ℝ, 0 < δ → ∃ A B : ℝ, ∀ y : ℝ, 0 ≤ y →
      exp (-B - (10+δ)*y) ≤ heat S y ∧ heat S y ≤ exp (A-8*y)

/-- The detector forces a lower bound with arbitrarily small power loss.
The same A works for the upper bound in every direction. -/
theorem two_sided (h : GaplessCost S) : PowerBounds S := by
  intro δ hδ
  obtain ⟨A, L₀, bounds⟩ := h.bounds
  obtain ⟨L, hL⟩ := exists_nat_ge (max (↑L₀ : ℝ) (10 + 20/δ))
  obtain ⟨h₀, hd⟩ := max_le_iff.mp hL
  obtain ⟨upper, a, detector⟩ := bounds L (by exact_mod_cast h₀)
  have L10 : 10 < (L : ℝ) := lt_of_lt_of_le (lt_add_of_pos_right _ (by positivity) : (10 : ℝ) < 10 + 20/δ) hd
  have p : (L : ℝ) - 10 > 0 := by linarith
  have slope : 20 ≤ ((L : ℝ)-10) * δ := by
    apply (div_le_iff₀ hδ).mp
    linarith only [hd]
  let b := (A+a+1) / ((L : ℝ)-10)
  have hb : ((L : ℝ)-10) * b = A+a+1 := by
    exact mul_div_cancel₀ _ p.ne'
  refine ⟨A, a+10*b, fun y hy => ⟨?_, ?_⟩⟩
  · let X := (1+δ/10)*y + b
    obtain ⟨x, hx⟩ := detector X
    have key : y ≤ x := by
      by_contra! bad
      have hm : max 0 x ≤ y := max_le hy bad.le
      have high := (upper x).trans (exp_monotone (add_le_add_right
        (mul_le_mul_of_nonneg_left hm (show (0:ℝ) ≤ L-8 by linarith)) A))
      have h1 : exp (-a) ≤ exp (10*X-L*X) * (exp (L*x) * heat S x) := by
        rw [← mul_assoc, ← exp_add]
        refine le_trans hx (mul_le_mul_of_nonneg_right (exp_monotone ?_) (nonneg S x))
        have hmax := le_max_right 0 (X-x)
        linear_combination (L : ℝ) * hmax
      have h2 := h1.trans (mul_le_mul_of_nonneg_left high (exp_pos _).le)
      rw [← exp_add, exp_le_exp] at h2
      unfold X at h2
      have h3 := mul_le_mul_of_nonneg_right slope hy
      linarith only [h2, h3, hb]
    have imp : exp (-a) ≤ exp (10*X) * heat S y := by
      calc
        _ ≤ _ := hx
        _ ≤ exp (10*X) * heat S x :=
          mul_le_mul_of_nonneg_right (exp_monotone
            (sub_le_self _ (mul_nonneg (by positivity) (le_max_left _ _)))) (nonneg S x)
        _ ≤ _ := mul_le_mul_of_nonneg_left (decreasing S key) (exp_pos _).le
    apply le_of_mul_le_mul_left _ (exp_pos (10*X))
    rw [← exp_add]
    rw [show 10*X + (-(a+10*b) - (10+δ)*y) = -a by unfold X; ring]
    exact imp
  · apply le_of_mul_le_mul_left _ (exp_pos (L*y))
    rw [← exp_add]
    have up := upper y
    rw [max_eq_right hy] at up
    rw [show (L:ℝ)*y + (A-8*y) = A + (L-8)*y by ring]
    exact up

/-- In a gapless phase this bound is uniform over finite lists,
including the directions and the starting and ending radii. -/
theorem obstruction (h : PowerBounds S) (δ : ℝ) (hδ : 0 < δ) :
    ∃ D : ℝ, ∀ x k : ℕ → ℝ, Monotone x → 0 ≤ x 0 → ∀ n : ℕ,
      total S x k n ≤ D + (10+δ)*x n - 8*x 0 := by
  obtain ⟨A, B, bounds⟩ := h δ hδ
  refine ⟨A+B, fun x k ord h0 n => ?_⟩
  have low := (bounds (x n) (h0.trans (ord (Nat.zero_le n)))).1
  have high := (bounds (x 0) h0).2
  have e := (mul_le_mul_of_nonneg_left low (exp_pos (total S x k n)).le).trans
    ((accumulate S x k ord n).trans high)
  rw [← exp_add, exp_le_exp] at e
  linarith only [e]

/-- Even isolated signed measurements have a slope constraint.
The excess δ can be arbitrarily small. -/
theorem isolated (h : PowerBounds S) (δ : ℝ) (hδ : 0 < δ) :
    ∃ b D : ℝ, ∀ y k : ℝ, b ≤ y → ray S y k ≤ 0 →
      k^2 ≤ (1+δ)*y + D := by
  obtain ⟨A, B, bounds⟩ := h δ hδ
  let b := log ((2+2*δ)/δ)
  have hb : 0 ≤ b := log_nonneg ((le_div_iff₀ hδ).mpr (by linarith))
  let q := (2+δ)/(1+δ)
  have hq : 0 < q := by unfold q; positivity
  refine ⟨b, (A+B+8*b)/q, fun y k hy sign => ?_⟩
  have lo := (bounds y (hb.trans hy)).1
  have hi := (bounds (y-b) (sub_nonneg.mpr hy)).2
  have e := (mul_le_mul_of_nonneg_left lo (exp_pos (gain (y-b) y k)).le).trans
    ((step S _ _ _ (sub_le_self _ hb) sign).trans hi)
  rw [← exp_add, exp_le_exp] at e
  have eq : gain (y-b) y k = q * (1+k^2) := by
    unfold gain
    rw [show y-b-y = -b by ring, exp_neg, show exp b = (2+2*δ)/δ from exp_log (by positivity)]
    unfold q
    field_simp
    ring
  rw [eq] at e
  have id : q * (1+δ) = 2+δ := div_mul_cancel₀ _ (by positivity)
  apply le_of_mul_le_mul_left _ hq
  rw [mul_add, ← mul_assoc, id, mul_div_cancel₀ _ hq.ne']
  linarith only [hq, e]

def successes (n : ℕ) : ℕ :=
  ((range n).filter fun j : ℕ => ray S (((j:ℝ)+1) * log 2) 3 ≤ 0).card

/-- Count successes at radii 2, 4, ..., 2^n. -/
theorem dyadic (h : PowerBounds S) (δ : ℝ) (hδ : 0 < δ) :
    ∃ D : ℝ, ∀ n : ℕ,
      10 * (successes S n : ℝ) ≤ D + (10+δ) * (n * log 2) := by
  let x := fun j : ℕ => (j:ℝ) * log 2
  have ord : Monotone x := by
    intro i j hij
    exact mul_le_mul_of_nonneg_right (by exact_mod_cast hij : (i:ℝ) ≤ j)
      (log_nonneg (by norm_num : (1:ℝ) ≤ 2))
  have z : x 0 = 0 := by simp [x]
  obtain ⟨D, bound⟩ := obstruction S h δ hδ
  refine ⟨D, fun n => ?_⟩
  have e := bound x (fun _ => 3) ord z.ge n
  have g (j : ℕ) : gain (x j) (x (j+1)) 3 = 10 := by
    unfold gain
    rw [show x j - x (j+1) = -log 2 by unfold x; push_cast; ring, exp_neg,
      exp_log (by norm_num : (0:ℝ) < 2)]
    norm_num
  have co : total S x (fun _ => 3) n = 10 * successes S n := by
    unfold total credit successes
    simp_rw [g]
    simp only [x, Nat.cast_add, Nat.cast_one]
    rw [← sum_filter, sum_const, nsmul_eq_mul, mul_comm]
  rw [co, z, mul_zero, sub_zero] at e
  exact e

/-- A sparse sign test that contradicts the detector and growth bounds.
The physical implication still requires the implementing rotation charges. -/
theorem sparse_test (δ : ℝ) (hδ : 0 < δ)
    (hits : ∀ D b : ℝ, ∃ y k : ℝ,
      b ≤ y ∧ (1+δ)*y + D < k^2 ∧ ray S y k ≤ 0) : ¬ PowerBounds S := by
  intro h
  obtain ⟨b, D, lim⟩ := isolated S h δ hδ
  obtain ⟨y, k, hy, hk, sign⟩ := hits D b
  exact (not_lt.mpr (lim y k hy sign)) hk

/-- On every spin-two shell d C - (23/4) C is nonnegative.
Here d = -r ∂ᵣ, q is squared spatial momentum, s is squared mass.
The integration by parts for d C is external. -/
theorem shell (s q : ℝ) (hs : 0 ≤ s) :
    let K := s*q^2/15
    let L := s^2*q/3
    let M := s^3
    23/4 * (K+L) ≤ 6*K + 5*L + M := by
  dsimp only
  have h := mul_nonneg hs (sq_nonneg (2*q - 15*s))
  linarith only [h, show 0 ≤ s^3 by positivity]

/-- An upper bound from a rational power of the linear minorant of exp. -/
private theorem log2_bound : log 2 < (695/1000 : ℝ) := by
  apply (log_lt_iff_lt_exp (by norm_num : (0:ℝ) < 2)).mpr
  have e := pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 695/256000+1)
    (add_one_le_exp (695/256000)) 256
  rw [← exp_nat_mul, show (↑(256:ℕ):ℝ) * (695/256000) = 695/1000 by norm_num] at e
  exact lt_of_lt_of_le (by norm_num) e

/-- An analytic lower bound on the moment gives credit even on missed
samples. Splitting a doubling into 100 parts avoids any integral
differentiation in this proof. -/
theorem baseline (floor : ∀ y, 23/4 * heat S y ≤ exp y * moment S y)
    (x : ℝ) : exp (57/10 * log 2) * heat S (x+log 2) ≤ heat S x := by
  let u := log 2 / 100
  have hu : 0 ≤ u := div_nonneg (log_nonneg (by norm_num)) (by norm_num)
  have upper : u ≤ 7/1000 := by unfold u; linarith only [log2_bound]
  have cost : 57/10 * u ≤ 23/4 * (1-exp (-u)) := by
    have a : exp (-u)*(1+u) ≤ 1 := by
      rw [add_comm 1 u]
      calc
        _ ≤ exp (-u) * exp u := mul_le_mul_of_nonneg_left (add_one_le_exp _) (exp_pos _).le
        _ = 1 := by rw [← exp_add, neg_add_cancel, exp_zero]
    apply le_of_mul_le_mul_right _ (show 0 < 1+u by positivity)
    linarith only [a, mul_le_mul_of_nonneg_left upper hu, hu]
  have one (y : ℝ) : exp (57/10*u) * heat S (y+u) ≤ heat S y := by
    have eq : exp (-u) * exp (y+u) = exp y := by
      rw [← exp_add, show -u+(y+u) = y by ring]
    refine le_trans ?_ (support S y (y+u) (57/10*u))
    apply mul_le_mul_of_nonneg_left _ (exp_pos _).le
    have a : 0 ≤ 1-exp (-u) := sub_nonneg.mpr (exp_le_one_iff.mpr (by linarith))
    have hc := mul_le_mul_of_nonneg_left cost (nonneg S (y+u))
    have he := mul_le_mul_of_nonneg_left (floor (y+u)) a
    linear_combination hc + he - moment S (y+u) * eq
  have steps (n : ℕ) : exp (57/10*(n*u)) * heat S (x+n*u) ≤ heat S x := by
    induction n with
    | zero => simp
    | succ n ih =>
      rw [Nat.cast_succ, add_mul, one_mul, mul_add, exp_add, ← add_assoc, mul_assoc]
      exact le_trans (mul_le_mul_of_nonneg_left (one _) (exp_pos _).le) ih
  have result := steps 100
  rw [show (↑(100:ℕ):ℝ)*u = log 2 by unfold u; norm_num; ring] at result
  exact result

/-- Success at at least half the samples, on arbitrarily long prefixes,
contradicts the gapless bounds. -/
theorem half (h : PowerBounds S)
    (floor : ∀ y, 23/4 * heat S y ≤ exp y * moment S y) :
    ∃ N : ℕ, ∀ n ≥ N, 2 * successes S n < n := by
  let b := 57/10 * log 2
  let x := fun j : ℕ => (j:ℝ) * log 2
  let w := fun j : ℕ => b + if ray S (x (j+1)) 3 ≤ 0 then 10-b else 0
  have one (j : ℕ) : exp (w j) * heat S (x (j+1)) ≤ heat S (x j) := by
    have shift : x (j+1) = x j + log 2 := by simp [x, add_mul]
    unfold w
    split
    next sign =>
      rw [show b+(10-b) = 10 by ring]
      have g : gain (x j) (x (j+1)) 3 = 10 := by
        unfold gain
        rw [shift, show x j - (x j + log 2) = -log 2 by ring, exp_neg,
          exp_log (by norm_num : (0:ℝ) < 2)]
        norm_num
      rw [← g]
      have le : x j ≤ x (j+1) := by
        rw [shift]
        exact le_add_of_nonneg_right (log_nonneg (by norm_num))
      exact step S _ _ _ le sign
    next =>
      rw [add_zero, shift]
      exact baseline S floor _
  have steps (n : ℕ) : exp (∑ j ∈ range n, w j) * heat S (x n) ≤ heat S 0 := by
    induction n with
    | zero => simp [x]
    | succ n ih =>
      rw [sum_range_succ, exp_add, mul_assoc]
      exact le_trans (mul_le_mul_of_nonneg_left (one n) (exp_pos _).le) ih
  obtain ⟨A, B, bounds⟩ := h (1/100) (by norm_num)
  obtain ⟨N, hN⟩ := exists_nat_gt (100*(A+B))
  refine ⟨N, fun n hn => ?_⟩
  have pos : 0 ≤ x n := mul_nonneg (by positivity) (log_nonneg (by norm_num))
  have low := (bounds _ pos).1
  have high := (bounds 0 le_rfl).2
  have e := (mul_le_mul_of_nonneg_left low (exp_pos (∑ j ∈ range n, w j)).le).trans
    ((steps n).trans high)
  rw [← exp_add, exp_le_exp] at e
  have count : ∑ j ∈ range n, w j = n*b + successes S n * (10-b) := by
    unfold w x successes
    simp only [Nat.cast_add, Nat.cast_one]
    rw [sum_add_distrib, sum_const, card_range, nsmul_eq_mul, ← sum_filter, sum_const, nsmul_eq_mul]
  rw [count] at e
  by_contra! fail
  have hits : (n:ℝ) ≤ 2 * successes S n := by exact_mod_cast fail
  have hbig : 100*(A+B) < n := lt_of_lt_of_le hN (by exact_mod_cast hn)
  have bp : 0 ≤ 10-b := by unfold b; linarith only [log2_bound]
  have a := mul_le_mul_of_nonneg_right hits bp
  have z := mul_le_mul_of_nonneg_left log2_bound.le (Nat.cast_nonneg (α := ℝ) n)
  unfold x b at e
  unfold b at a
  linarith only [a, e, hbig, z, Nat.cast_nonneg (α := ℝ) n]

/-- Transfer bounds from a set of phases of positive measure, with
no common detector constant. Only countably many log radii are used
in the mixture assumption. -/
theorem mixture {Ω : Type*} [MeasurableSpace Ω] (ν : Measure Ω)
    [IsProbabilityMeasure ν] (f : ℕ → Ω → ℝ)
    (meas : ∀ j, Measurable (f j)) (int : ∀ j, Integrable (f j) ν)
    (pos : ∀ j i, 0 ≤ f j i) (mean : ∀ j : ℕ, heat S j = ∫ i, f j i ∂ν)
    (E : Set Ω) (mass : ν E ≠ 0)
    (lower : ∀ i ∈ E, ∀ δ : ℝ, 0 < δ →
      ∃ B : ℝ, ∀ j : ℕ, exp (-B - (10+δ)*j) ≤ f j i)
    (upper : ∃ A : ℝ, ∀ y, 0 ≤ y → heat S y ≤ exp (A-8*y)) :
    PowerBounds S := by
  classical
  obtain ⟨A, high⟩ := upper
  intro δ hδ
  let good (n : ℕ) := ⋂ j : ℕ, {i | exp (-(n:ℝ) - (10+δ)*j) ≤ f j i}
  have ms (n : ℕ) : MeasurableSet (good n) :=
    MeasurableSet.iInter fun j => measurableSet_le measurable_const (meas j)
  have cover : E ⊆ ⋃ n : ℕ, good n := by
    intro i hi
    obtain ⟨B, law⟩ := lower i hi δ hδ
    obtain ⟨n, hn⟩ := exists_nat_ge B
    exact Set.mem_iUnion.mpr ⟨n, Set.mem_iInter.mpr fun j =>
      le_trans (exp_monotone (sub_le_sub (neg_le_neg hn) le_rfl)) (law j)⟩
  have some_mass : ∃ n, ν (good n) ≠ 0 := by
    by_contra! none
    exact mass (measure_mono_null cover (measure_iUnion_null none))
  obtain ⟨n, hn⟩ := some_mass
  have hp : 0 < ν.real (good n) := ENNReal.toReal_pos hn (measure_ne_top _ _)
  have grid (j : ℕ) :
      ν.real (good n) * exp (-(n:ℝ) - (10+δ)*j) ≤ heat S j := by
    let c := exp (-(n:ℝ) - (10+δ)*j)
    have bound (i : Ω) : (good n).indicator (fun _ => c) i ≤ f j i := by
      by_cases hi : i ∈ good n
      · rw [Set.indicator_of_mem hi]
        exact Set.mem_iInter.mp hi j
      rw [Set.indicator_of_notMem hi]
      exact pos j i
    have b := integral_mono ((integrable_const c).indicator (ms n)) (int j) bound
    rw [integral_indicator_const _ (ms n), smul_eq_mul] at b
    rw [mean]
    exact b
  refine ⟨A, n+(10+δ)-log (ν.real (good n)), fun y hy => ⟨?_, high y hy⟩⟩
  have up : (↑⌈y⌉₊ : ℝ) < y+1 := Nat.ceil_lt_add_one hy
  refine le_trans ?_ ((grid ⌈y⌉₊).trans (decreasing S (Nat.le_ceil y)))
  rw [← exp_log hp, ← exp_add, log_exp]
  apply exp_monotone
  linarith only [mul_lt_mul_of_pos_left up (show 0 < 10+δ by positivity)]

#print axioms contraction
#print axioms support
#print axioms step
#print axioms accumulate
#print axioms two_sided
#print axioms obstruction
#print axioms isolated
#print axioms dyadic
#print axioms sparse_test
#print axioms shell
#print axioms baseline
#print axioms half
#print axioms mixture

end CurlRay
