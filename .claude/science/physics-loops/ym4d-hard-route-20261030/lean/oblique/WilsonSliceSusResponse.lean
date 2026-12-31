import WilsonSliceSusDecay

/-!
Control every affine plane trial by the same susceptibility.
The uncentered offset affects only the denominator of the trial.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Columns
open Fold Wave Response
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)
open Curvature
variable {B : ℕ} (per : N = 2*B) {b : Face N → ℝ}
  (p : ∀ x, b x ≠ 0 → horizontal x)

theorem unchanged (a c : ℕ) (b : Face N → ℝ) (z : ℝ) :
    response β a c (affine b z) = response β a c (src β b) := by
  rw [Curvature.linear β a c univ b z (by simp),src,map_sum]
  simp only [map_smul,smul_eq_mul]

theorem spent (b : Face N → ℝ) (z : ℝ) (hn : 2 ≤ N) :
    ∑ x, b x^2 ≤ penalty β * Q β (affine b z) :=
  regression β hn b (ContinuousMap.const _ z) univ (fun _ _ _ _ _ => rfl)

include per p
theorem read_le {d s : ℕ} {C : ℝ} (sd : s ≤ d) (lo : 3 ≤ s) (hi : 2*d ≤ B)
    (x : corr G N β (2*d) ≤ C) :
    2 * ((s:ℝ) * read β (src β b) (2*d)^2) ≤ (cost β N B * ∑ i, b i^2) * C := by
  have a : Ready B d := ⟨by omega,by omega⟩
  have y := Columns.spatial β p
  have nn : 0 ≤ auto β (src β b) (2*d) := by rw [← as_auto]; exact time_nn β per y a
  have u := (mixed ct (su_symm 2 (by decide)) (su_cyclic 2 (by decide)) β per a y).trans
    (mul_le_mul_of_nonneg_left x nn)
  have cp := (corr_nn ct β (su_symm 2 (by decide)) (su_cyclic 2 (by decide)) per a).trans x
  have t := mul_le_mul_of_nonneg_right (decay β per p hi) cp
  have q := mul_le_mul_of_nonneg_right (show (s:ℝ) ≤ d by exact_mod_cast sd)
    (mul_nonneg nn cp)
  linarith only [t,q,mul_le_mul_of_nonneg_left u (Nat.cast_nonneg s)]

theorem trial {d e s : ℕ} {C : ℝ} (lo : 3 ≤ s) (sd : s ≤ d) (se : s ≤ e)
    (hd : 2*d ≤ B) (he : 2*e ≤ B) (x : corr G N β (2*d) ≤ C)
    (y : corr G N β (2*e) ≤ C) (z : ℝ) :
    evidence β (affine b z) (2*d) (2*e) ≤ (2 * cost β N B * penalty β / s) * C := by
  let f := affine b z
  let g := src β b
  have sp : (0:ℝ) < s := by exact_mod_cast (show 0 < s by omega)
  have cp := (corr_nn ct β (su_symm 2 (by decide)) (su_cyclic 2 (by decide)) per
    (show Ready B d from ⟨by omega,by omega⟩)).trans x
  have kp := cost_nn β N B
  have bp : 0 ≤ penalty β := by unfold penalty; positivity
  have u := read_le β per p sd lo hd x
  have v := read_le β per p se lo he y
  have q := spent β b z (by omega)
  have m := mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left q kp) cp
  rw [evidence,← respond,unchanged,respond]
  change (read β g _ - read β g _)^2 / Q β f ≤ _
  rcases (nonneg β f).eq_or_lt with k|k
  · rw [← k,div_zero]
    positivity
  apply (div_le_iff₀ k).mpr
  rw [div_mul_eq_mul_div,div_mul_eq_mul_div]
  apply (le_div_iff₀ sp).mpr
  have r := mul_nonneg sp.le (sq_nonneg (read β g (2*d)+read β g (2*e)))
  unfold g f at *
  linarith only [u,v,m,r]

#print axioms unchanged
#print axioms read_le
#print axioms trial

end ObliqueWilson.Time.Columns
