import Axial

/-! Euler acceleration on a finite periodic interval. Only even
differences of reflected squares are used in the comparison. -/

open Finset Filter Topology
namespace Separation
noncomputable section

def alternating (f : ℕ → ℝ) (k : ℕ) := ∑ i ∈ range k, (-1:ℝ)^i * f i
def line (f : ℕ → ℝ) (n : ℕ) := alternating f (2*n+1)

def Sym (n : ℕ) (f : ℕ → ℝ) : Prop :=
  ∀ i j : ℕ, i+j = 2*n → f i = f j

theorem eulerStep (f : ℕ → ℝ) (k : ℕ) :
    2*alternating f (k+1) = f 0 + (-1:ℝ)^k * f k + alternating (delta f) k := by
  induction k with
  | zero => simp [alternating]; ring
  | succ k ih =>
    unfold alternating at *
    rw [sum_range_succ _ (k+1), sum_range_succ (fun i => (-1:ℝ)^i * delta f i) k,
      delta, pow_succ]
    linarith

theorem doubleStep {n : ℕ} {f : ℕ → ℝ} (h : Sym (n+1) f) :
    line f (n+1) = f 0 + delta f 0 / 2 + line (delta (delta f)) n / 4 := by
  have h₀ := h 0 (2*n+2) (by omega)
  have h₁ := h 1 (2*n+1) (by omega)
  have a := eulerStep f (2*n+2)
  have b := eulerStep (delta f) (2*n+1)
  have e : (-1:ℝ)^(2*n) = 1 := by rw [pow_mul]; norm_num
  rw [pow_add, e, ← h₀] at a
  rw [pow_add, e, show delta f (2*n+1) = -(delta f 0) by
    unfold delta; rw [← h₁, ← h₀]; ring] at b
  unfold line
  rw [show 2*(n+1) = 2*n+2 by omega]
  linarith

def iter : ℕ → (ℕ → ℝ) → (ℕ → ℝ)
  | 0, f => f
  | k+1, f => iter k (delta (delta f))

/-- V is the equal-time reflected pair. C may have either sign.
Distance in the original pair is i+1. -/
structure Polar (n : ℕ) (V C : ℕ → ℝ) : Prop where
  evenV : Sym n V
  evenC : Sym n C
  test : ∀ j i : ℕ, 2*j+i ≤ 2*n → |iter j C i| ≤ iter j V i

variable {n : ℕ} {V C : ℕ → ℝ}

theorem Sym.next {f : ℕ → ℝ} (h : Sym (n+1) f) :
    Sym n (delta (delta f)) := by
  intro i j e
  unfold delta
  linarith [h i (j+1+1) (by omega), h (i+1) (j+1) (by omega), h (i+1+1) j (by omega)]

theorem Polar.next (h : Polar (n+1) V C) :
    Polar n (delta (delta V)) (delta (delta C)) := by
  refine ⟨h.evenV.next, h.evenC.next, fun j i e => ?_⟩
  exact h.test (j+1) i (by omega)

theorem Polar.dec (h : Polar (n+1) V C) (i : ℕ) (hi : i ≤ n) :
    |delta C i| ≤ delta V i := by
  have h2 (j : ℕ) (hj : j ≤ 2*n) : |delta C j - delta C (j+1)| ≤
      delta V j - delta V (j+1) := h.test 1 j (by omega)
  by_cases eq : i = n
  · subst i
    have a := h2 n (by omega)
    simp only [delta, abs_le] at a ⊢
    constructor <;> linarith [h.evenC n (n+1+1) (by omega), h.evenV n (n+1+1) (by omega)]
  · have a := h2 i (by omega)
    have b := h.dec (i+1) (by omega)
    linarith [abs_sub_abs_le_abs_sub (delta C i) (delta C (i+1))]
termination_by n-i

theorem Polar.zero (h : Polar n V C) : |C 0| ≤ V 0 := h.test 0 0 (by omega)

theorem Polar.second (h : Polar (n+1) V C) :
    delta (delta V) 0 ≤ 2 * delta V 0 := by
  have e : V 2 ≤ V 0 := by
    by_cases hn : n = 0
    · exact (h.evenV 2 0 (by omega)).le
    have a := (abs_nonneg _).trans (h.dec 0 (by omega))
    have b := (abs_nonneg _).trans (h.dec 1 (by omega))
    unfold delta at a b
    linarith
  unfold delta
  linarith

theorem Polar.bound (h : Polar n V C) : |line C n| ≤ 2*V 0 := by
  induction n generalizing V C with
  | zero =>
    have a := h.zero
    simp [line, alternating]
    linarith [abs_nonneg (C 0)]
  | succ n ih =>
    have a := h.zero
    have b := h.dec 0 (by omega)
    have c := ih h.next
    have e : |C 1| ≤ V 1 := h.test 0 1 (by omega)
    have v1 : 0 ≤ V 1 := (abs_nonneg _).trans e
    rw [doubleStep h.evenC]
    have d : |line (delta (delta C)) n| ≤ 2 * delta V 0 := by
      cases n with
      | zero =>
        simpa [line, alternating] using h.next.zero.trans h.second
      | succ n =>
        have q := (abs_nonneg _).trans (h.dec 1 (by omega))
        exact c.trans (mul_le_mul_of_nonneg_left (sub_le_self _ q) (by norm_num))
    rw [abs_le] at a b d ⊢
    have v : delta V 0 ≤ V 0 := sub_le_self _ v1
    constructor <;> linarith

/-- k pairs of Euler terms, using just entries 0 to 2k−1. -/
def fast : ℕ → (ℕ → ℝ) → ℝ
  | 0, _ => 0
  | k+1, f => f 0 + delta f 0 / 2 + fast k (delta (delta f)) / 4

theorem Polar.rate (h : Polar n V C) (k : ℕ) (hk : k ≤ n) :
    (4:ℝ)^k * |line C n - fast k C| ≤ 2*V 0 := by
  induction k generalizing n V C with
  | zero => simpa [fast] using h.bound
  | succ k ih =>
    cases n with
    | zero => omega
    | succ n =>
      rw [doubleStep h.evenC, fast, add_sub_add_left_eq_sub,
          ← sub_div, abs_div, abs_of_pos (by norm_num : (0:ℝ)<4), pow_succ]
      rw [show ∀ x y : ℝ, x*4*(y/4) = x*y by intros; ring]
      cases n with
      | zero =>
        have h0 : k = 0 := by omega
        subst k
        have b := h.next.zero
        have a : |C 1| ≤ V 1 := h.test 0 1 (by omega)
        have d := h.second
        simpa [fast, line, alternating] using b.trans
          (d.trans (mul_le_mul_of_nonneg_left (sub_le_self _ ((abs_nonneg _).trans a))
            (by norm_num : (0:ℝ) ≤ 2)))
      | succ n =>
        have a := (abs_nonneg _).trans (h.dec 1 (by omega))
        have b : |C 1| ≤ V 1 := h.test 0 1 (by omega)
        have c : delta (delta V) 0 ≤ V 0 := by
          unfold delta at a ⊢
          linarith [(abs_nonneg _).trans b]
        exact (ih h.next (by omega)).trans (by linarith)

def rest (f : ℕ → ℝ) (i : ℕ) := f (i+1)

theorem splitSum (f : ℕ → ℝ) (n : ℕ) (h : Sym n f) :
    line f n = 2 * alternating f n + (-1:ℝ)^n * f n := by
  let w := fun i : ℕ => (-1:ℝ)^i * f i
  have e : (∑ i ∈ range n, w (n+1+i)) = ∑ i ∈ range n, w i := by
    rw [← sum_range_reflect (fun i => w (n+1+i)) n]
    refine sum_congr rfl fun i hi => ?_
    have hi' := mem_range.mp hi
    have he : n + 1 + (n - 1 - i) = i + 2*(n-1-i+1) := by omega
    have hf := h (n + 1 + (n - 1 - i)) i (by omega)
    unfold w
    rw [hf, he, pow_add, pow_mul]
    norm_num
  change (∑ i ∈ range (2*n+1), w i) = 2 * (∑ i ∈ range n, w i) + w n
  rw [show 2*n+1 = n+1+n by omega, sum_range_add, e, sum_range_succ]
  ring

theorem axialLine {f : ℕ → ℝ} (h : Sym n (rest f)) :
    axial f (n+1) = f 0 - line (rest f) n := by
  have a : (∑ i ∈ range n, (-1:ℝ)^(i+1)*f (i+1)) = -alternating (rest f) n := by
    unfold alternating
    rw [← sum_neg_distrib]
    exact sum_congr rfl fun i _ => by rw [pow_succ, rest]; ring
  rw [frequency, sum_range_succ, a, splitSum _ _ h, pow_succ, rest]
  ring

noncomputable def reading (k : ℕ) (f : ℕ → ℝ) := f 0 - fast k (rest f)

theorem accelerated (h : Polar n (rest V) (rest C)) (k : ℕ) (hk : k ≤ n) :
    (4:ℝ)^k * |axial C (n+1) - reading k C| ≤ 2*V 1 := by
  rw [axialLine h.evenC, reading, sub_sub_sub_cancel_left, abs_sub_comm]
  exact h.rate k hk

theorem fastLimit (k : ℕ) {F : ℕ → ℕ → ℝ} {f : ℕ → ℝ}
    (h : ∀ i, Tendsto (fun j => F j i) atTop (𝓝 (f i))) :
    Tendsto (fun j => fast k (F j)) atTop (𝓝 (fast k f)) := by
  induction k generalizing F f with
  | zero => exact tendsto_const_nhds
  | succ k ih =>
    have hh (i : ℕ) := ((h i).sub (h (i+1))).sub ((h (i+1)).sub (h (i+2)))
    exact ((h 0).add (((h 0).sub (h 1)).div_const 2)).add
      ((ih (F := fun j => delta (delta (F j))) (f := delta (delta f)) hh).div_const 4)

#print axioms accelerated
#print axioms fastLimit
#print axioms Polar.rate
end
end Separation
