import WilsonShearSlow

/-! A finite-window obstruction for the geometric test. It concerns
the comparison kernels only. The Wilson law has further structure. -/
noncomputable section
open Finset
namespace ObliqueWilson.Time.Shear.Comparison
open Smear (w)
variable {N t d : ℕ} [NeZero N]

theorem spatial_floor (ht : 2 ≤ t) (slow : 32*t ≤ d) :
    2/9 ≤ (t:ℝ) * sigma N (2*t) ∧
    1/5 ≤ (t:ℝ) * line d (w (N:=N) (2*t)) (w (2*t)) := by
  have a : 2 ≤ (t:ℝ) := by exact_mod_cast ht
  have b : 32*(t:ℝ) ≤ d := by exact_mod_cast slow
  have h := sigma_floor (N:=N) (t:=2*t) (by omega)
  push_cast at h
  have p : 0 ≤ sigma N (2*t) := by unfold sigma; positivity
  have u : 2/9 ≤ (t:ℝ) * sigma N (2*t) := by
    linarith only [h,mul_le_mul_of_nonneg_right a p]
  have c := (filtered_line (N:=N) (d:=d) (t:=2*t) (by omega) (by omega)).1
  have q : (t:ℝ)*(1/(2*d)) ≤ 1/64 := by
    have hd : 0 < (d:ℝ) := by linarith
    field_simp
    linarith only [b]
  exact ⟨u,by linarith only [u,q,mul_le_mul_of_nonneg_left c (Nat.cast_nonneg t)]⟩

theorem lower (ht : 2 ≤ t) (slow : 32*t ≤ d) (fit : 2*t < N) :
    1/216 ≤ (t:ℝ)^3 * (2*d) * read N d (2*t) := by
  have z := spatial_floor (N:=N) ht slow
  have r := time_floor (d:=d) (by omega) slow fit
  rw [scaled t (by omega) fit]
  calc
    (1:ℝ)/216 = (2/9)^2 * (15/32 * (1/5)) := by norm_num
    _ ≤ _ := mul_le_mul (pow_le_pow_left₀ (by norm_num) z.1 _)
      (mul_le_mul r z.2 (by norm_num) (by linarith only [r])) (by norm_num) (sq_nonneg _)

theorem missed (ht : 2 ≤ t) (slow : 32*t ≤ d) (fit : 2*t < N) :
    read N d t < 256 * read N d (2*t) := by
  have h := lower ht slow fit
  have a := upper (d:=d) (N:=N) (t:=t) (by omega) (by omega) fit.le
  have hp : 0 < t := by omega
  have hd : 0 < d := by omega
  apply lt_of_mul_lt_mul_left _ (show 0 ≤ (t:ℝ)^3 * (2*d) by positivity)
  linarith only [a,h]

theorem window (L ratio : ℕ) :
    ∃ N d : ℕ, ∃ _inst : NeZero N, 0 < d ∧ ratio*L < N ∧ 4*L < N ∧ Even N ∧
      ∀ t : ℕ, 2 ≤ t → t ≤ L → read N d t < 256 * read N d (2*t) := by
  let N := 2*((ratio+2)*L+1)
  have hp : 0 < N := by unfold N; positivity
  have hn : 4*L < N ∧ ratio*L < N := by unfold N; rw [add_mul]; omega
  refine ⟨N,32*L+1,⟨hp.ne'⟩,by omega,hn.2,hn.1,even_two_mul _,?_⟩
  intro t ht le
  exact missed ht (by omega) (by omega)

#print axioms spatial_floor
#print axioms lower
#print axioms missed
#print axioms window
end ObliqueWilson.Time.Shear.Comparison
