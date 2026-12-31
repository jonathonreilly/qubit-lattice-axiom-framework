import WilsonPlaneBarrier

/-! For any physically shrinking q the estimate diverges already
at w = M^(1/4). This concerns the bound proved by this route. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Tangent
open Fold Wave Information Information.Junction Information.Patch Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob
open Filter

theorem endpoint (M β w : ℝ) (p : 1 ≤ M) (b : 1 ≤ β) (a : M^(1/4:ℝ) ≤ w)
    {q : ℕ} (large : 3 ≤ q) (c : ℝ) (small : c^2 * ((q:ℝ)/M) < 1) :
    c < estimate β w q := by
  have v : 0 < M := zero_lt_one.trans_le p
  have t : M ≤ w^4 := by
    have u := pow_le_pow_left₀ (Real.rpow_nonneg v.le _) a 4
    rw [← Real.rpow_mul_natCast v.le,show (1/4:ℝ)*↑(4:ℕ)=1 by norm_num,Real.rpow_one] at u
    exact u
  have d : 1 ≤ β*w^4/M := by
    rw [le_div_iff₀ v,one_mul]
    exact t.trans (le_mul_of_one_le_left (by positivity) b)
  rw [budget_id β w b large M,le_div_iff₀ (by norm_num)] at d
  by_contra! h
  have e := pow_le_pow_left₀ (show 0 ≤ estimate β w q by unfold estimate; positivity) h 2
  have y := mul_le_mul_of_nonneg_right e (show 0 ≤ (q:ℝ)/M by positivity)
  linarith only [d,small,y]

theorem blows_up (M β w : ℕ → ℝ) (q : ℕ → ℕ)
    (p : ∀ᶠ j in atTop, 1 ≤ M j) (b : ∀ᶠ j in atTop, 1 ≤ β j)
    (a : ∀ᶠ j in atTop, (M j)^(1/4:ℝ) ≤ w j)
    (large : ∀ᶠ j in atTop, 3 ≤ q j)
    (patchSmall : Tendsto (fun j => (q j:ℝ)/M j) atTop (nhds 0)) :
    Tendsto (fun j => estimate (β j) (w j) (q j)) atTop atTop := by
  apply tendsto_atTop.2
  intro c
  have u : Tendsto (fun j => c^2 * ((q j:ℝ)/M j)) atTop (nhds 0) := by
    simpa only [mul_zero] using patchSmall.const_mul (c^2)
  filter_upwards [p,b,a,large,u.eventually (gt_mem_nhds zero_lt_one)] with j h v r l e
  exact (endpoint _ _ _ h v r l c e).le

#print axioms endpoint
#print axioms blows_up
end ObliqueWilson.Time.Tangent
