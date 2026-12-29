import ChargeWindow

/-!
Backward summation of spatial finite differences. An array is
bounded by its highest differences and its values on a distant band.
-/
noncomputable section
namespace LocalCharge

variable {A : ℕ → ℕ → ℂ} {n : ℕ} {ε B : ℝ}

def Differences (A : ℕ → ℕ → ℂ) : Prop :=
  ∀ r j, A (r+1) j = A r j - A r (j+1)

theorem far (diff : Differences A)
    (endpts : ∀ j, n ≤ j → j ≤ n+n → ‖A 0 j‖ ≤ ε)
    (r j : ℕ) (l : n ≤ j) (u : j+r ≤ n+n) : ‖A r j‖ ≤ 2^r * ε := by
  induction r generalizing j with
  | zero => simpa using endpts j l (by omega)
  | succ r ih =>
    rw [diff,pow_succ']
    apply (norm_sub_le _ _).trans
    linarith only [ih j l (by omega), ih (j+1) (by omega) (by omega)]

theorem backward (diff : Differences A)
    (endpts : ∀ j, n ≤ j → j ≤ n+n → ‖A 0 j‖ ≤ ε)
    (top : ∀ j, j ≤ n → ‖A n j‖ ≤ B)
    (he : 0 ≤ ε) (hb : 0 ≤ B) :
    ‖A 0 0‖ ≤ 4^n * (B + 2^n * ε) := by
  let E := B + 2^n * ε
  have ge : 0 ≤ E := by unfold E; positivity
  have aux (l m : ℕ) (hl : l ≤ n) (hm : m ≤ n) :
      ‖A (n-l) (n-m)‖ ≤ 2^l * 2^m * E := by
    induction l generalizing m with
    | zero =>
      rw [Nat.sub_zero,pow_zero,one_mul]
      exact (top _ (by omega)).trans ((le_add_of_nonneg_right (by positivity : 0 ≤ 2^n*ε)).trans
        (le_mul_of_one_le_left ge (one_le_pow₀ (by norm_num))))
    | succ l ih =>
      induction m with
      | zero =>
        rw [Nat.sub_zero,pow_zero,mul_one]
        have hp : (2:ℝ)^(n-(l+1)) ≤ 2^n := pow_le_pow_right₀ (by norm_num) (by omega)
        apply (far diff endpts _ n le_rfl (by omega)).trans
        exact ((mul_le_mul_of_nonneg_right hp he).trans (le_add_of_nonneg_left hb)).trans
          (le_mul_of_one_le_left ge (one_le_pow₀ (by norm_num)))
      | succ m jh =>
        have e : A (n-(l+1)) (n-(m+1)) =
            A (n-l) (n-(m+1)) + A (n-(l+1)) (n-m) := by
          rw [show n-l = n-(l+1)+1 by omega, diff, show n-(m+1)+1 = n-m by omega]
          abel
        rw [e]
        apply (norm_add_le _ _).trans
        have P := ih (m+1) (by omega) hm
        have Q := jh (by omega)
        rw [pow_succ] at P
        rw [pow_succ] at Q
        rw [pow_succ,pow_succ]
        linarith only [P,Q]
  have h := aux n n le_rfl le_rfl
  simpa only [Nat.sub_self,← mul_pow,show (2:ℝ)*2 = 4 by norm_num] using h

#print axioms backward
end LocalCharge
