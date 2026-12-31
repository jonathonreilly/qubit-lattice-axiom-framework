import WilsonPlaneScore

/-! Limits of the fast and slow contributions at fixed physical times. -/
noncomputable section
open Matrix
namespace ObliqueWilson.Time.Rare
open Filter

def period (k : ℕ) := 2*k^2
def units (k : ℕ) := (512:ℝ)*(k:ℝ)^8

theorem r_zero : Tendsto r atTop (nhds 0) := by
  have a : Tendsto (fun k : ℕ => 1/(k:ℝ)) atTop (nhds 0) :=
    tendsto_one_div_atTop_nhds_zero_nat
  have b : r = fun k : ℕ => (1/4:ℝ)*(1/(k:ℝ))^2 := by
    ext k
    simp [r]
    ring
  rw [b]
  simpa using (a.pow 2).const_mul (1/4:ℝ)

theorem fixed (m : ℕ) :
    Tendsto (fun k => fast k ^ (m*k)) atTop (nhds ((1/2:ℝ)^m)) := by
  apply tendsto_const_nhds.congr'
  filter_upwards [eventually_gt_atTop 0] with k hk
  rw [Nat.mul_comm m k,pow_mul,fast_pow hk]

theorem remote (m : ℕ) :
    Tendsto (fun k => fast k ^ (period k - m*k)) atTop (nhds 0) := by
  have l : Tendsto (fun k : ℕ => 2*k-m) atTop atTop := by
    apply tendsto_atTop.2
    intro b
    filter_upwards [eventually_ge_atTop (b+m)] with k hk
    omega
  have t := tendsto_pow_atTop_nhds_zero_of_lt_one
    (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num)
  apply (t.comp l).congr'
  filter_upwards [eventually_gt_atTop 0] with k hk
  rw [show period k - m*k = k*(2*k-m) by rw [Nat.mul_sub,period]; ring_nf,pow_mul,fast_pow hk]
  rfl

theorem frozen (a : ℕ → ℕ) (p : ∀ᶠ k in atTop, a k ≤ period k) :
    Tendsto (fun k => slow k ^ a k) atTop (nhds 1) := by
  have l : Tendsto (fun k => 1-r k) atTop (nhds 1) := by
    simpa using r_zero.const_sub 1
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' l tendsto_const_nhds ?_ ?_
  · filter_upwards [p,eventually_gt_atTop 0] with k hi hk
    exact slow_power hk hi
  filter_upwards [eventually_gt_atTop 0] with k hk
  exact pow_le_one₀ (slow_range hk).1.le (slow_range hk).2

theorem late (m : ℕ) : ∀ᶠ k in atTop, m*k < period k := by
  filter_upwards [eventually_gt_atTop m] with k hk
  rw [period,sq,← Nat.mul_assoc]
  exact Nat.mul_lt_mul_of_pos_right (by omega) (by omega)

theorem trace_limit : Tendsto (fun k => Z k (period k)) atTop (nhds 2) := by
  have s := frozen period (Eventually.of_forall fun _ => le_rfl)
  have u : Tendsto (fun k => fast k ^ period k) atTop (nhds 0) := by simpa using remote 0
  have a : Tendsto (fun k => 1+fast k ^ period k+slow k ^ period k) atTop (nhds 2) := by
    convert (u.const_add 1).add s using 1
    norm_num
  apply a.congr'
  filter_upwards [eventually_gt_atTop 0] with k hk
  rw [Z,T,power _ _ _ (show 0 < period k by unfold period; positivity),trace]

#print axioms r_zero
#print axioms fixed
#print axioms remote
#print axioms frozen
#print axioms trace_limit
end ObliqueWilson.Time.Rare
