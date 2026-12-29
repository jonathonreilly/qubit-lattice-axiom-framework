import Mathlib

/-! Propagation along a strip. The four neighbours with unchanged
transverse coordinate are the two long-axis and two time neighbours.
Omitted terms in a comparison correspond to fixed spins. -/

open Finset Real
namespace Collective
noncomputable section

def pinWeight (b i : ℝ) : ℝ := b^2 + i*(b-i)

theorem weightRange {b i : ℝ} (hi : 0 ≤ i) (hib : i ≤ b) :
    b^2 ≤ pinWeight b i ∧ pinWeight b i ≤ 2*b^2 := by
  unfold pinWeight
  constructor
  · nlinarith
  · nlinarith [sq_nonneg (b-2*i)]

theorem weightDrop (b i : ℝ) :
    pinWeight b (i-1) + pinWeight b (i+1) + 4*pinWeight b i =
      6*pinWeight b i - 2 := by unfold pinWeight; ring

/-- Chord control implies a large field for a site update. -/
theorem largeField {X : Type*} [NormedAddCommGroup X] [InnerProductSpace ℝ X]
    {t : X} (ht : ‖t‖ = 1) (v : Fin 6 → X)
    (unit : ∀ i, ‖v i‖ = 1) {ε : ℝ}
    (close : ∀ i, ‖v i - t‖ ≤ ε) :
    6 - 3*ε^2 ≤ ‖∑ i, v i‖ := by
  let u := fun i => inner ℝ (v i) t
  have m : ∀ i, 1-ε^2/2 ≤ u i := by
    intro i
    have e := pow_le_pow_left₀ (norm_nonneg _) (close i) 2
    rw [norm_sub_sq_real, unit, ht] at e
    dsimp [u]
    linarith
  have h : ∑ i, u i ≤ ‖∑ i, v i‖ := by
    dsimp [u]
    rw [← sum_inner]
    simpa [ht] using real_inner_le_norm (∑ i, v i) t
  have s := sum_le_sum (s := (univ : Finset (Fin 6))) (fun i _ => m i)
  rw [sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul] at s
  norm_num at s
  linarith

/-- A large field permits a response coefficient slightly larger than 1/6. -/
theorem slack {b w : ℝ} (hb : 2 ≤ b) (hw : w ≤ 2*b^2) :
    (6*w-2)/(6-1/(2*b^2)) ≤ (1-1/(12*b^2))*w := by
  have h : 0 < 6-1/(2*b^2) := by
    have : 1/(2*b^2) ≤ 1 := (div_le_one (by positivity)).mpr (by nlinarith)
    linarith
  rw [div_le_iff₀ h]
  have h' : w ≤ 2*b^2 := hw
  have h'' : 0 ≤ 24*b^2-1 := by nlinarith
  have z := mul_le_mul_of_nonneg_right h' h''
  field_simp
  nlinarith

/-- Abstract comparison on a finite graph. Depth is the time measured
from the moving end. No condition on the initial coupling there.
A fixed boundary can have zero distance and an empty row. -/
theorem transmit {V : Type*} [Fintype V] (depth : V → ℕ)
    (d w : V → ℝ) (C : V → V → ℝ) {q p : ℝ}
    (hq : 0 ≤ q) (hq' : q < 1) (hp : 0 ≤ p)
    (init : ∀ v, d v ≤ 2*w v) (hw : ∀ v, 1 ≤ w v)
    (pos : ∀ i j, 0 ≤ C i j)
    (nn : ∀ i j, C i j ≠ 0 → depth i ≤ depth j + 1)
    (drift : ∀ i, 0 < depth i → (∑ j, C i j*w j) ≤ q*w i)
    (update : ∀ i, 0 < depth i → d i ≤ (∑ j, C i j*d j) + p) :
    ∀ k : ℕ, ∀ i, k ≤ depth i → d i ≤ (2*q^k+p/(1-q))*w i := by
  have h : 0 < 1-q := by linarith
  intro k
  induction k with
  | zero =>
    intro i _
    have : 0 ≤ w i := by linarith [hw i]
    rw [pow_zero]
    nlinarith [init i, mul_nonneg (div_nonneg hp h.le) this]
  | succ k ih =>
    intro i hi
    let a := 2*q^k+p/(1-q)
    have ha : 0 ≤ a := by unfold a; positivity
    have hrow : (∑ j, C i j*d j) ≤ a * ∑ j, C i j*w j := by
      rw [mul_sum]
      refine sum_le_sum fun j _ => ?_
      by_cases hc : C i j = 0
      · simp [hc]
      · have e := nn i j hc
        exact (mul_le_mul_of_nonneg_left (ih j (by omega)) (pos i j)).trans_eq (by
          dsimp [a]; ring)
    have eq : (2*q^(k+1)+p/(1-q))*w i = a*(q*w i)+p*w i := by
      unfold a
      rw [pow_succ]
      field_simp
      ring
    rw [eq]
    exact (update i (by omega)).trans (add_le_add
      (hrow.trans (mul_le_mul_of_nonneg_left (drift i (by omega)) ha))
      (le_mul_of_one_le_right hp (hw i)))

#print axioms weightRange
#print axioms weightDrop
#print axioms largeField
#print axioms slack
#print axioms transmit
end
end Collective
