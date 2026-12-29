import Mathlib

/-!
On an equal-sided torus, use *one* real L² space. f is the prediction
from the opposite walls, b uses the opposite walls shifted back by d.
The projection of each onto the shared exterior is g. N is the sequence
of reflected squares. All hypotheses concern finite windows.
-/

namespace TorusRedraw
open Finset
open scoped RealInnerProductSpace

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

def drop (N : ℕ → ℝ) (i : ℕ) : ℝ := N i - N (i+1)

def cost (f g : ℕ → E) (i : ℕ) : ℝ :=
  ‖(f i - f (i+2)) - (g i - g (i+2))‖ ^ 2

def window (f g : ℕ → E) (k m : ℕ) : ℝ :=
  ∑ j ∈ range m, cost f g (k+j)

-- These are ordinary L² inner products. Orthogonality is needed only
-- against retained predictions at the two ages in each difference.
structure Cuts (f b g : ℕ → E) (N : ℕ → ℝ) (d endAge : ℕ) : Prop where
  near : ∀ i ≤ endAge, ‖f i‖^2 = N i
  shifted : ∀ i ≤ endAge, ‖b i‖^2 = N (i+d)
  reflect : ∀ i, i+2 ≤ endAge → ⟪f i, f (i+2)⟫ = N (i+1)
  shiftReflect : ∀ i, i+2 ≤ endAge → ⟪b i, b (i+2)⟫ = N (i+d+1)
  retain : ∀ i ≤ endAge, ∀ j ≤ endAge, ⟪f i - g i, g j⟫ = 0
  shiftRetain : ∀ i ≤ endAge, ∀ j ≤ endAge, ⟪b i - g i, g j⟫ = 0

private theorem splitCost {f g : ℕ → E} {i l : ℕ}
    (h : ∀ a ≤ l, ∀ c ≤ l, ⟪f a - g a, g c⟫ = 0)
    (hi : i+2 ≤ l) :
    cost f g i + ‖g i - g (i+2)‖^2 = ‖f i - f (i+2)‖^2 := by
  have hp : ⟪(f i - f (i+2)) - (g i - g (i+2)), g i - g (i+2)⟫ = 0 := by
    rw [show f i - f (i+2) - (g i - g (i+2)) =
          (f i - g i) - (f (i+2) - g (i+2)) by abel,
        inner_sub_left, inner_sub_right, inner_sub_right,
        h i (by omega) i (by omega), h i (by omega) _ hi,
        h _ hi i (by omega), h _ hi _ hi]
    ring
  unfold cost
  have he := norm_add_sq_real ((f i - f (i+2)) - (g i - g (i+2))) (g i - g (i+2))
  rw [sub_add_cancel, hp] at he
  linarith

variable {f b g : ℕ → E} {N : ℕ → ℝ} {d k m l : ℕ}

theorem Cuts.step (h : Cuts f b g N d l) (i : ℕ) (hi : i+2 ≤ l) :
    cost f g i + ‖g i - g (i+2)‖^2 = drop N i - drop N (i+1) ∧
    cost b g i + ‖g i - g (i+2)‖^2 = drop N (i+d) - drop N (i+d+1) := by
  constructor
  · rw [splitCost h.retain hi, norm_sub_sq_real, h.near i (by omega),
      h.near _ hi, h.reflect i hi]
    unfold drop
    ring
  · rw [splitCost h.shiftRetain hi, norm_sub_sq_real, h.shifted i (by omega),
      h.shifted _ hi, h.shiftReflect i hi, show i+2+d = i+d+1+1 by omega]
    unfold drop
    ring

/-- Both inequalities have observable slack, even before taking limits. -/
theorem Cuts.account (h : Cuts f b g N d l) (fits : k+m+1 ≤ l) :
    let retained := ∑ j ∈ range m, ‖g (k+j) - g (k+j+2)‖^2
    window f g k m + retained = drop N k - drop N (k+m) ∧
    window b g k m + retained = drop N (k+d) - drop N (k+m+d) := by
  dsimp only
  induction m with
  | zero => simp [window]
  | succ m ih =>
    obtain ⟨ha,hb⟩ := ih (by omega)
    obtain ⟨hu,hv⟩ := h.step (k+m) (by omega)
    unfold window at *
    rw [sum_range_succ, sum_range_succ, sum_range_succ,
        show k+m.succ = k+m+1 by omega,
        show k+m+1+d = k+m+d+1 by omega]
    constructor <;> linarith

theorem Cuts.sandwich (h : Cuts f b g N d l) (fits : k+m+1 ≤ l) :
    drop N k - drop N (k+m) - drop N (k+d) + drop N (k+m+d) ≤ window f g k m ∧
    window f g k m ≤ drop N k - drop N (k+m) := by
  obtain ⟨ha,hb⟩ := h.account fits
  have hw : 0 ≤ window b g k m := sum_nonneg fun _ _ => sq_nonneg _
  have hr : 0 ≤ ∑ j ∈ range m, ‖g (k+j) - g (k+j+2)‖^2 :=
    sum_nonneg fun _ _ => sq_nonneg _
  constructor <;> linarith

#print axioms Cuts.account
#print axioms Cuts.sandwich
-- A single observed window with a small enough tail forces all earlier
-- ratios down. The argument also works with zero endpoint squares.
private theorem backward (N : ℕ → ℝ) (q : ℝ) (hq : 0 ≤ q) (k : ℕ)
    (nonneg : ∀ i ≤ k+1, 0 ≤ N i)
    (lc : ∀ i < k, N (i+1)^2 ≤ N i * N (i+2))
    (last : N (k+1) ≤ q * N k) : N (k+1) ≤ q^(k+1) * N 0 := by
  induction k with
  | zero => simpa using last
  | succ k ih =>
    have prev : N (k+1) ≤ q * N k := by
      by_cases hp : 0 < N (k+1)
      · apply le_of_mul_le_mul_right _ hp
        have bound := (lc k (by omega)).trans
          (mul_le_mul_of_nonneg_left last (nonneg k (by omega)))
        nlinarith only [bound]
      · exact (not_lt.mp hp).trans (mul_nonneg hq (nonneg k (by omega)))
    calc
      _ ≤ q * N (k+1) := last
      _ ≤ q * (q^(k+1) * N 0) := mul_le_mul_of_nonneg_left
          (ih (fun i hi => nonneg i (by omega)) (fun i hi => lc i (by omega)) prev) hq
      _ = _ := by rw [pow_succ q (k+1)]; ring

theorem Cuts.oneAge (h : Cuts f b g N d l) (fits : k+m+1 ≤ l)
    {q : ℝ} (hq : 0 ≤ q)
    (tail : 0 ≤ drop N (k+m)) (paid : (1-q) * N k ≤ window f g k m) :
    N (k+1) ≤ q^(k+1) * N 0 := by
  apply backward N q hq k
  · intro i hi
    rw [← h.near i (by omega)]
    exact sq_nonneg _
  · intro i hi
    rw [← h.reflect i (by omega), ← h.near i (by omega), ← h.near (i+2) (by omega)]
    have hs := abs_real_inner_le_norm (f i) (f (i+2))
    rw [← mul_pow, ← sq_abs]
    exact pow_le_pow_left₀ (abs_nonneg _) hs 2
  · have hu := (h.sandwich fits).2
    unfold drop at tail hu
    linarith

#print axioms Cuts.oneAge

-- The nonnegative tail is automatic in the continuum moment limit.
-- This second estimate doesn't require any spectral lower bound.
theorem drop_bound (N : ℕ → ℝ) (k m : ℕ)
    (last : 0 ≤ N (k+m+1))
    (h : ∀ j < m, drop N (k+j+1) ≤ drop N (k+j)) :
    (m+1 : ℝ) * drop N (k+m) ≤ N k := by
  have aux : (m+1 : ℝ) * drop N (k+m) ≤ N k - N (k+m+1) := by
    clear last
    induction m with
    | zero => simp [drop]
    | succ m ih =>
      have a := ih fun j hj => h j (by omega)
      have b := mul_le_mul_of_nonneg_left (h m (by omega))
        (show (0 : ℝ) ≤ m + 1 by positivity)
      rw [Nat.cast_succ, show k + m.succ = k + m + 1 by omega]
      unfold drop at *
      linarith
  linarith

theorem Cuts.accuracy (h : Cuts f b g N m l) (fits : k+m+1 ≤ l)
    (tail : 0 ≤ drop N (k+m+m)) :
    (m+1 : ℝ) * (drop N k - window f g k m) ≤ 2 * N k := by
  have t := drop_bound N k m (by rw [← h.near _ fits]; positivity) (by
    intro j hj
    have he := (h.step (k+j) (by omega)).1
    have hc : 0 ≤ cost f g (k+j) := sq_nonneg _
    linarith [sq_nonneg ‖g (k+j) - g (k+j+2)‖])
  have a := (h.sandwich fits).1
  have b : drop N k - window f g k m ≤ 2 * drop N (k+m) := by linarith
  have c := mul_le_mul_of_nonneg_left b (show (0 : ℝ) ≤ m + 1 by positivity)
  linarith

#print axioms Cuts.accuracy
end TorusRedraw
