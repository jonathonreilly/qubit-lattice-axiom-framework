import WilsonPlaneModes

/-!
The full correlation has a strictly positive physical limit. Even
allowing the one-state trial to depend on the mesh, its reading on
any difference vanishes in those same units.
-/
noncomputable section
open Matrix
namespace ObliqueWilson.Time.Rare
open Filter

theorem unit_eq {k : ℕ} (p : 0 < k) : units k * r k ^ 4 = 2 := by
  unfold units r
  field_simp
  norm_num

theorem scale_limit : Tendsto (fun k => units k * scale k (period k)) atTop (nhds 1) := by
  have d := (((r_zero.pow 2).const_add 1).mul ((r_zero.pow 4).const_add 1)).mul trace_limit
  have t : Tendsto (fun k => 2 / ((1+r k^2)*(1+r k^4)*Z k (period k))) atTop (nhds 1) := by
    convert (tendsto_const_nhds (x:=(2:ℝ))).div d (by norm_num) using 1
    · rfl
    norm_num
  apply t.congr'
  filter_upwards [eventually_gt_atTop 0] with k hk
  rw [scale,amp,← mul_div_assoc,← mul_div_assoc,unit_eq hk]
  simp only [div_eq_mul_inv,_root_.mul_inv_rev]
  ring

theorem response_limit (m : ℕ) :
    Tendsto (fun k => response k (period k) (m*k)) atTop (nhds ((1/2:ℝ)^m)) := by
  have l := frozen (fun k => m*k) ((late m).mono fun _ t => t.le)
  have u := frozen (fun k => period k - m*k) (Eventually.of_forall fun _ => Nat.sub_le _ _)
  simpa [response] using (((r_zero.pow 2).add (fixed m)).mul u).add
    (l.mul ((r_zero.pow 2).add (remote m)))

theorem pair_limit {m : ℕ} (p : 0 < m) :
    Tendsto (fun k => units k * pair k (period k) (m*k)) atTop (nhds ((1/2:ℝ)^m)) := by
  have t := scale_limit.mul (response_limit m)
  rw [one_mul] at t
  apply t.congr'
  filter_upwards [eventually_gt_atTop 0,late m] with k hk h
  rw [correlation (Nat.mul_pos p hk) h,mul_assoc]

theorem invisible (a b : ℕ → ℕ) (g : ℕ → State → ℝ)
    (lo : ∀ᶠ k in atTop, 0 < a k ∧ a k < period k)
    (hi : ∀ᶠ k in atTop, 0 < b k ∧ b k < period k) :
    Tendsto (fun k => units k * score k (period k) (a k) (b k) (g k)) atTop (nhds 0) := by
  have t : Tendsto (fun k => 512*r k^2) atTop (nhds 0) := by
    simpa using (r_zero.pow 2).const_mul 512
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds t ?_ ?_
  · filter_upwards [lo,hi,eventually_gt_atTop 0] with k l u hk
    exact mul_nonneg (by unfold units; positivity) (uniform hk l.1 l.2 u.1 u.2 _).1
  filter_upwards [lo,hi,eventually_gt_atTop 0] with k l u hk
  have x := (uniform hk l.1 l.2 u.1 u.2 (g k)).2
  refine (mul_le_mul_of_nonneg_left x (by unfold units; positivity : 0 ≤ units k)).trans ?_
  linarith only [congrArg (fun z => z * r k^2) (unit_eq hk)]

def deficit (k : ℕ) (g : State → ℝ) :=
  pair k (period k) (2*k) - 2*pair k (period k) (3*k) + pair k (period k) (4*k)
    - score k (period k) k (2*k) g

theorem retained_loss (g : ℕ → State → ℝ) :
    Tendsto (fun k => units k * deficit k (g k)) atTop (nhds (1/16)) := by
  have z := invisible id (fun k => 2*k) g
    (by filter_upwards [late 1,eventually_gt_atTop 0] with k hk p; simpa [p] using hk)
    (by filter_upwards [late 2,eventually_gt_atTop 0] with k hk p; exact ⟨by positivity,hk⟩)
  have t := (((pair_limit (m:=2) (by decide)).sub
    ((pair_limit (m:=3) (by decide)).const_mul 2)).add (pair_limit (m:=4) (by decide))).sub z
  convert t using 1
  · ext k
    simp only [deficit,id]
    ring
  norm_num

#print axioms scale_limit
#print axioms pair_limit
#print axioms invisible
#print axioms retained_loss
end ObliqueWilson.Time.Rare
