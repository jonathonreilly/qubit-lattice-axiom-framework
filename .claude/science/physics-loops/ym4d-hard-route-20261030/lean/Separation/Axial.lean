import Mathlib

/-! An alternating sample of a separated pair on a circle of length 2N.
The diagonal comparison is only needed from separation one onwards.
The time and both transverse coordinates can be spectators. -/

open Finset Filter Topology
namespace Separation

noncomputable def delta (f : ℕ → ℝ) (k : ℕ) := f k - f (k+1)

noncomputable def axial (f : ℕ → ℝ) (n : ℕ) :=
  ∑ i ∈ range n, (-1:ℝ)^i * delta f i

theorem advance (f : ℕ → ℝ) (k : ℕ) :
    axial f (k+1) = axial f k + (-1:ℝ)^k * delta f k := by
  rw [axial, sum_range_succ]
  rfl

theorem frequency (f : ℕ → ℝ) (n : ℕ) :
    axial f n = f 0 + 2 * (∑ i ∈ range n, (-1:ℝ)^(i+1) * f (i+1)) -
      (-1:ℝ)^n * f n := by
  induction n with
  | zero => simp [axial]
  | succ n ih =>
    rw [advance, ih, sum_range_succ, pow_succ, delta]
    ring

/-- Consequences of the two spatial reflection tests on V ± C.
The last slope uses the reflection through the antipodal site. -/
structure Mirrors (V C : ℕ → ℝ) (n : ℕ) : Prop where
  endValue : 0 ≤ V n
  last : ∀ i, 1 ≤ i → i+1 = n → |delta C i| ≤ delta V i
  adjacent : ∀ i, 1 ≤ i → i+1 < n →
    |delta C i - delta C (i+1)| ≤ delta V i - delta V (i+1)

variable {V C : ℕ → ℝ} {n : ℕ}

theorem Mirrors.slope (h : Mirrors V C n) (i : ℕ) (hi : 1 ≤ i) (hin : i < n) :
    |delta C i| ≤ delta V i := by
  by_cases e : i+1 = n
  · exact h.last _ hi e
  · have a := h.adjacent i hi (by omega)
    have b := h.slope (i+1) (by omega) (by omega)
    linarith [abs_sub_abs_le_abs_sub (delta C i) (delta C (i+1))]
termination_by n-i

theorem Mirrors.tailAux (h : Mirrors V C n) (i : ℕ) (hi : 1 ≤ i) (hin : i < n) :
    |2 * (axial C n - axial C i) - (-1:ℝ)^i * delta C i| ≤ delta V i := by
  by_cases e : i+1 = n
  · rw [← e, advance C i, show ∀ a b : ℝ, 2 * (a + b - a) - b = b by intros; ring,
      abs_mul, abs_pow, abs_neg, abs_one, one_pow, one_mul]
    exact h.last _ hi e
  · have a := h.adjacent i hi (by omega)
    have b := h.tailAux (i+1) (by omega) (by omega)
    rw [show 2 * (axial C n - axial C i) - (-1:ℝ)^i * delta C i =
      (2 * (axial C n - axial C (i+1)) - (-1:ℝ)^(i+1) * delta C (i+1)) +
      (-1:ℝ)^i * (delta C i - delta C (i+1)) by rw [advance C i, pow_succ]; ring]
    refine (abs_add_le _ _).trans ?_
    rw [abs_mul, abs_pow, abs_neg, abs_one, one_pow, one_mul]
    linarith
termination_by n-i

theorem Mirrors.cost (h : Mirrors V C n) (i : ℕ) (hi : 1 ≤ i) (hin : i < n) :
    i * delta V i ≤ V 1 := by
  have pay (k : ℕ) (hk : 1 ≤ k) (hkn : k < n) : k * delta V k ≤ V 1 - V (k+1) := by
    induction k, hk using Nat.le_induction with
    | base => simp [delta]
    | succ k hk ih =>
      have a := (abs_nonneg _).trans (h.adjacent k hk hkn)
      have p := mul_nonneg (Nat.cast_nonneg (α := ℝ) k) a
      have q := ih (by omega)
      rw [Nat.cast_succ]
      unfold delta at *
      linarith
  have dec : AntitoneOn V (Set.Icc 1 n) := by
    intro j hj k hk hjk
    have hj1 : 1 ≤ j := hj.1
    have hkn : k ≤ n := hk.2
    clear hk
    induction k, hjk using Nat.le_induction with
    | base => exact le_rfl
    | succ k hjk ih =>
      have a := (abs_nonneg _).trans (h.slope k (by omega) (by omega))
      exact (sub_nonneg.mp a).trans (ih (by omega))
  have vb := h.endValue.trans (dec (show i+1 ∈ Set.Icc 1 n from ⟨by omega,hin⟩)
    (show n ∈ Set.Icc 1 n from ⟨by omega,le_rfl⟩) hin)
  linarith [pay i hi hin]

theorem Mirrors.tail (h : Mirrors V C n) (i : ℕ) (hi : 1 ≤ i) (hin : i < n) :
    (i:ℝ) * |axial C n - axial C i| ≤ V 1 := by
  have b := h.tailAux i hi hin
  have a := h.slope i hi hin
  have c := abs_add_le (2 * (axial C n - axial C i) - (-1:ℝ)^i * delta C i)
    ((-1:ℝ)^i * delta C i)
  rw [sub_add_cancel, abs_mul, abs_of_pos (by norm_num : (0:ℝ) < 2),
    abs_mul, abs_pow, abs_neg, abs_one, one_pow, one_mul] at c
  exact (mul_le_mul_of_nonneg_left (by linarith : |axial C n - axial C i| ≤ delta V i)
    (Nat.cast_nonneg i)).trans (h.cost i hi hin)

#print axioms frequency
#print axioms Mirrors.tail
/-- At the middle of each pair of samples, reflect the difference of
two adjacent translates of the sum and of the difference of the probes. -/
def Squares (f : ℕ → ℝ) (n : ℕ) : Prop :=
  (∀ i, 1 ≤ i → i < n → 0 ≤ f i - 2*f (i+1) + f (i+2)) ∧
  (∀ i, 1 ≤ i → i+1 = n → f (i+2) = f i)

theorem fromSquares (hn : 0 ≤ V n)
    (hp : Squares (fun i => V i + C i) n) (hm : Squares (fun i => V i - C i) n) :
    Mirrors V C n := by
  refine ⟨hn, ?_, ?_⟩
  · intro i hi e
    have a := hp.1 i hi (by omega)
    have b := hm.1 i hi (by omega)
    have c := hp.2 i hi e
    have d := hm.2 i hi e
    simp only [delta, abs_le]
    constructor <;> linarith
  · intro i hi hin
    have a := hp.1 i hi (by omega)
    have b := hm.1 i hi (by omega)
    simp only [delta, abs_le]
    constructor <;> linarith

theorem fixedLimit {F : ℕ → ℕ → ℝ} {f : ℕ → ℝ}
    (h : ∀ i, Tendsto (fun j => F j i) atTop (𝓝 (f i))) (k : ℕ) :
    Tendsto (fun j => axial (F j) k) atTop (𝓝 (axial f k)) := by
  exact tendsto_finsetSum _ fun i _ => ((h i).sub (h (i+1))).const_mul _

/-- Only fixed-displacement convergence and a bound at displacement one
are used. In particular we need no uniform estimate on the rate of
convergence of the individual entries as the regulator is removed. -/
theorem movingLimit {F W : ℕ → ℕ → ℝ} {f : ℕ → ℝ} {N : ℕ → ℕ} {B L : ℝ}
    (size : Tendsto N atTop atTop)
    (hp : ∀ᶠ j in atTop, Mirrors (W j) (F j) (N j) ∧ W j 1 ≤ B)
    (h : ∀ i, Tendsto (fun j => F j i) atTop (𝓝 (f i)))
    (hl : Tendsto (axial f) atTop (𝓝 L)) :
    Tendsto (fun j => axial (F j) (N j)) atTop (𝓝 L) := by
  refine Metric.tendsto_nhds.mpr fun ε he => ?_
  have ep : 0 < ε/3 := by positivity
  obtain ⟨a,ha⟩ := exists_nat_gt (B / (ε/3))
  obtain ⟨k,hk,hka,hkl⟩ := ((eventually_ge_atTop 1).and
    ((eventually_ge_atTop a).and (Metric.tendsto_nhds.mp hl (ε/3) ep))).exists
  have kp : (0:ℝ) < k := by exact_mod_cast (show 0 < k by omega)
  have pay : B < (k:ℝ)*(ε/3) :=
    (div_lt_iff₀ ep).mp (ha.trans_le (by exact_mod_cast hka))
  filter_upwards [hp, size.eventually (eventually_gt_atTop k),
    Metric.tendsto_nhds.mp (fixedLimit h k) (ε/3) ep] with j hj hn hf
  have e := lt_of_le_of_lt ((hj.1.tail k hk hn).trans hj.2) pay
  have d := lt_of_mul_lt_mul_left e kp.le
  rw [Real.dist_eq] at hkl hf ⊢
  rw [abs_lt] at hf hkl d ⊢
  constructor <;> linarith

/-- The covariance of independent unit variance coordinates with the
alternating Fourier direction projected out. Length is 2N with N > 0. -/
noncomputable def hole (N i : ℕ) : ℝ :=
  (if i = 0 then 1 else 0) - (-1:ℝ)^i / (2 * N)

theorem hole_value (N : ℕ) (hN : 0 < N) (k : ℕ) :
    axial (hole N) (k+1) = 1 - ((k:ℝ)+1) / N := by
  have ne : (N:ℝ) ≠ 0 := by positivity
  induction k with
  | zero =>
    rw [advance]
    norm_num [delta, hole, axial]
    field_simp
    ring
  | succ k ih =>
    have e : (-1:ℝ)^(k+1) * (-1:ℝ)^(k+1) = 1 := by
      rw [← mul_pow]; norm_num
    rw [advance _ (k+1), ih, Nat.cast_succ]
    have h₁ : k + 1 ≠ 0 := by omega
    have h₂ : k + 1 + 1 ≠ 0 := by omega
    simp only [delta, hole, if_neg h₁, if_neg h₂, pow_succ _ (k+1)]
    have step : (-1:ℝ)^(k+1) * ((0 - (-1:ℝ)^(k+1)/(2*N)) -
        (0 - (-1:ℝ)^(k+1) * (-1)/(2*N))) = -(1/(N:ℝ)) := by
      rw [show ∀ x : ℝ, x * ((0 - x/(2*N)) - (0 - x * (-1)/(2*N))) =
          -(x*x / N) by intro x; field_simp; ring, e]
    rw [step]
    ring

theorem hole_full (N : ℕ) (hN : 0 < N) : axial (hole N) N = 0 := by
  cases N with
  | zero => omega
  | succ k =>
    rw [hole_value _ hN, Nat.cast_succ, div_self (by positivity), sub_self]

theorem noRate {F W : ℕ → ℕ → ℝ} {f : ℕ → ℝ} {N : ℕ → ℕ} {B : ℝ}
    (size : Tendsto N atTop atTop)
    (hp : ∀ᶠ j in atTop, Mirrors (W j) (F j) (N j) ∧ W j 1 ≤ B)
    (h : ∀ i, Tendsto (fun j => F j i) atTop (𝓝 (f i))) :
    ∃ L : ℝ, Tendsto (axial f) atTop (𝓝 L) ∧
      Tendsto (fun j => axial (F j) (N j)) atTop (𝓝 L) ∧
      ∀ i : ℕ, 1 ≤ i → (i:ℝ) * |L - axial f i| ≤ B := by
  have close (i k : ℕ) (hi : 1 ≤ i) (hik : i ≤ k) :
      (i:ℝ) * |axial f i - axial f k| ≤ 2*B := by
    refine le_of_tendsto (((fixedLimit h i).sub (fixedLimit h k)).abs.const_mul (i:ℝ)) ?_
    filter_upwards [hp, size.eventually (eventually_gt_atTop k)] with j hj hn
    have a := (hj.1.tail i hi (by omega)).trans hj.2
    have b := (hj.1.tail k (by omega) hn).trans hj.2
    have c := (mul_le_mul_of_nonneg_right (show (i:ℝ) ≤ k by exact_mod_cast hik)
      (abs_nonneg (axial (F j) (N j) - axial (F j) k))).trans b
    have d := abs_sub_le (axial (F j) i) (axial (F j) (N j)) (axial (F j) k)
    rw [abs_sub_comm (axial (F j) i) (axial (F j) (N j))] at d
    exact (mul_le_mul_of_nonneg_left d (Nat.cast_nonneg i)).trans (by linarith)
  have cauchy : CauchySeq (axial f) := by
    refine Metric.cauchySeq_iff.mpr fun ε he => ?_
    obtain ⟨a,ha⟩ := exists_nat_gt (2*B/ε)
    have pos (j : ℕ) (hj : a+1 ≤ j) : 2*B < (j:ℝ)*ε :=
      (div_lt_iff₀ he).mp (ha.trans_le (by exact_mod_cast (show a ≤ j by omega)))
    refine ⟨a+1, fun i hi k hk => ?_⟩
    rw [Real.dist_eq]
    rcases le_total i k with hik|hki
    · exact lt_of_mul_lt_mul_left ((close i k (by omega) hik).trans_lt (pos i hi))
        (Nat.cast_nonneg i)
    · rw [abs_sub_comm]
      exact lt_of_mul_lt_mul_left ((close k i (by omega) hki).trans_lt (pos k hk))
        (Nat.cast_nonneg k)
  obtain ⟨L,hl⟩ := cauchySeq_tendsto_of_complete cauchy
  have hm := movingLimit size hp h hl
  refine ⟨L,hl,hm,fun i hi => ?_⟩
  apply le_of_tendsto ((hm.sub (fixedLimit h i)).abs.const_mul (i:ℝ))
  filter_upwards [hp, size.eventually (eventually_gt_atTop i)] with j hj hn
  exact (hj.1.tail i hi hn).trans hj.2

theorem hole_fixed (i : ℕ) :
    Tendsto (fun N => hole N i) atTop (𝓝 (if i = 0 then 1 else 0)) := by
  have den : Tendsto (fun n : ℕ => 2*(n:ℝ)) atTop atTop :=
    tendsto_natCast_atTop_atTop.const_mul_atTop (by norm_num : (0:ℝ) < 2)
  have a := tendsto_const_nhds (x := (-1:ℝ)^i) |>.div_atTop den
  simpa only [hole, sub_zero] using
    (tendsto_const_nhds (x := (if i = 0 then (1:ℝ) else 0))).sub a

#print axioms noRate
#print axioms hole_fixed
#print axioms fromSquares
#print axioms movingLimit
#print axioms hole_full
end Separation
