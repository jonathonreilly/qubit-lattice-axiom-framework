import WilsonSliceCurvature

/-!
Recover dyadic readings from the degree-seven sum. Each block is
open on the left. The first three readings cost at most 65793 times
the value at one.
-/
noncomputable section
open Finset
namespace ObliqueWilson.Time.Curvature

theorem weight {a i : ℕ} (p : 4 ≤ a) (x : a < i) : ((a:ℝ)/2)^7 ≤ H i := by
  have b : (4:ℝ) ≤ a := by exact_mod_cast p
  have u : (a:ℝ)+1 ≤ i := by exact_mod_cast x
  have k : 0 ≤ (i:ℝ)-3 := by linarith
  have k2 : 0 ≤ (i:ℝ)-2 := by linarith
  have k1 : 0 ≤ (i:ℝ)-1 := by linarith
  unfold H
  simp only [pow_succ,pow_zero,one_mul]
  gcongr <;> linarith

variable (f : ℕ → ℝ)

def falls (n : ℕ) := 0 ≤ f n ∧ ∀ i j, 1 ≤ i → i ≤ j → j ≤ n → f j ≤ f i

theorem block {a : ℕ} (p : 4 ≤ a) (h : falls f (2*a)) :
    ((2*a:ℕ):ℝ)^8 * f (2*a) ≤ 32768 * (signal f (2*a)-signal f a) := by
  have one (i) (hi : i ∈ Ico (a+1) (2*a+1)) :
      ((a:ℝ)/2)^7 * f (2*a) ≤ H i * f i := by
    obtain ⟨l,r⟩ := mem_Ico.mp hi
    exact mul_le_mul (weight p l) (h.2 i _ (by omega) (by omega) le_rfl)
      h.1 ((by positivity : 0 ≤ ((a:ℝ)/2)^7).trans (weight p l))
  have s := sum_le_sum one
  rw [sum_const,Nat.card_Ico,show 2*a+1-(a+1)=a by omega,nsmul_eq_mul,
    sum_Ico_eq_sub _ (by omega)] at s
  rw [signal,signal,sum_Ico_eq_sub _ (by omega : 5 ≤ 2*a+1),
    sum_Ico_eq_sub _ (by omega : 5 ≤ a+1),sub_sub_sub_cancel_right]
  push_cast
  linarith only [s]

def samples (m : ℕ) := ∑ i ∈ range (m+1), 256^i * f (2^i)

theorem comparison {m : ℕ} (a : 2 ≤ m) (h : falls f (2^m)) :
    samples f m ≤ 65793*f 1 + 32768*signal f (2^m) := by
  induction m,a using Nat.le_induction with
  | base =>
    have t := h.2 1 2 (by decide) (by decide) (by decide)
    have r := h.2 1 4 (by decide) (by decide) (by decide)
    norm_num [samples,signal,sum_range_succ]
    linarith only [t,r]
  | succ m hm ih =>
    have p : 4 ≤ 2^m := pow_le_pow_right₀ (by decide : (1:ℕ) ≤ 2) hm
    rw [pow_succ'] at h
    have h' : falls f (2^m) :=
      ⟨h.1.trans (h.2 _ _ (by omega) (by omega) le_rfl),fun i j l r b =>
        h.2 i j l r (by omega)⟩
    have step := block f p h
    rw [← pow_succ',Nat.cast_pow,Nat.cast_ofNat,← pow_mul,mul_comm (m+1),pow_mul,
      show (2:ℝ)^8 = 256 by norm_num] at step
    rw [samples,sum_range_succ,← samples]
    linarith only [ih h',step]

#print axioms weight
#print axioms block
#print axioms comparison
end ObliqueWilson.Time.Curvature
