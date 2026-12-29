import WilsonWeighted

/-!
A scalar estimate on two alternating sequences. A loss at least
δ in squared response prevents a deterioration with the number
of exchanges. The last term pays for the remaining mean.
-/
noncomputable section
open Finset
namespace ObliqueWilson.Wave.Orbit

theorem exchange_step {δ u : ℝ} (dp : 0 ≤ δ) (du : δ ≤ u) (up : u ≤ 1)
    (s w x : ℝ) (e : x = s ∨ x = w) :
    δ^2 * (u*x^2 + 4*(1-u)*w^2) ≤ 8*u*(w-s)^2 + 4*δ^2*s^2 := by
  have a : x^2 ≤ 2*w^2 + 2*(w-s)^2 := by
    rcases e with e | e <;> rw [e]
    · linarith only [sq_nonneg (2*w-s)]
    · linarith only [sq_nonneg w,sq_nonneg (w-s)]
  have t : 2*δ^2*w*(w-s) ≤ δ^2*u/2*w^2 + 2*u*(w-s)^2 := by
    linarith only [mul_nonneg dp (sq_nonneg (δ*w - 2*(w-s))),
      mul_nonneg (sub_nonneg.mpr du) (sq_nonneg (w-s)),
      mul_nonneg (sub_nonneg.mpr du) (sq_nonneg (δ*w))]
  have p := dp.trans du
  linarith only [t,mul_le_mul_of_nonneg_left a (mul_nonneg (sq_nonneg δ) p),
    mul_nonneg (sub_nonneg.mpr up) (sq_nonneg (δ*(w-s))),sq_nonneg (δ*(w-s))]

def terms (q x : ℕ → ℝ) (n : ℕ) :=
  ∑ i ∈ range n, (1 - q i ^ 2) * x i ^ 2

theorem relay (q x y : ℕ → ℝ) (n : ℕ) {δ : ℝ} (dp : 0 ≤ δ)
    (small : ∀ i ≤ 2*n, δ ≤ 1 - q i ^ 2)
    (first : y 0 = 0)
    (even : ∀ j, x (2*j+1) = q (2*j) * x (2*j))
    (odd : ∀ j, y (2*j+2) = q (2*j+1) * y (2*j+1)) :
    δ^2 * (terms q x (2*n+1) + (q (2*n)*x (2*n))^2) ≤
      8 * terms q (fun i => x i - y i) (2*n+1) := by
  let z := fun i => x i - y i
  have a (j : ℕ) (hj : j ≤ n) :
      δ^2 * (terms q x (2*j) + 4*y (2*j)^2) ≤ 8 * terms q z (2*j) := by
    induction j with
    | zero => simp [terms,first]
    | succ j ih =>
      have b := exchange_step dp (small (2*j) (by omega))
        (sub_le_self _ (sq_nonneg _)) (y (2*j)) (x (2*j)) _ (Or.inr rfl)
      have c := exchange_step dp (small (2*j+1) (by omega))
        (sub_le_self _ (sq_nonneg _)) (x (2*j+1)) (y (2*j+1)) _ (Or.inl rfl)
      rw [even j] at c
      have l := ih (by omega)
      rw [show 2*(j+1) = 2*j+2 by omega,odd j]
      unfold terms at l ⊢
      simp only [sum_range_succ, z] at l ⊢
      rw [even j]
      linarith only [b,c,l]
  have b := exchange_step dp (small (2*n) le_rfl)
    (sub_le_self _ (sq_nonneg _)) (y (2*n)) (x (2*n)) _ (Or.inr rfl)
  have l := a n le_rfl
  unfold terms at l ⊢
  simp only [sum_range_succ,z] at l ⊢
  linarith only [l,b,sq_nonneg (δ*q (2*n)*x (2*n))]

#print axioms relay
end ObliqueWilson.Wave.Orbit
