import WilsonSliceResetSum

/-!
Every coefficient strictly below 72 admits arbitrarily large
surpluses together with linear dyadic growth. The examples are
stationary finite chains. No Wilson realization is asserted.
-/
noncomputable section
open Filter Topology
namespace ObliqueWilson.Time.Reset

def bound : ℝ := 2^27 * (13*4^8*4)

theorem no_uniform_gap {δ : ℝ} (p : 0 < δ) :
    ∀ᶠ K : ℕ in atTop, ∃ (f : State K → ℝ) (r : ℝ),
      f ≠ 0 ∧ (∑ x, pi x * f x) = 0 ∧ (∀ x, step f x = r*f x) ∧ 1-δ < r ∧ r < 1 := by
  have t : Tendsto (fun K : ℕ => Real.log 32 / 2^K) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_pow_atTop_atTop_of_one_lt (by norm_num))
  filter_upwards [t.eventually (gt_mem_nhds p)] with K h
  obtain ⟨z,nz,e⟩ := eigen K
  exact ⟨mode K,stay K,nz,z,e,(sub_lt_sub_left h _).trans_le (slow K),(live K).2⟩

variable {m K : ℕ}

theorem relative (h : 2^32 ≤ m) (l : m ≤ K) :
    0 < S K m ∧ m*|T K m - 72*S K m| ≤ bound*S K m := by
  have a := large h l
  have d := discrepancy (le_trans (by decide : 2 ≤ (2:ℕ)^32) h) l
  have p : 0 < (m:ℝ) := by exact_mod_cast lt_of_lt_of_le (by decide : 0 < (2:ℕ)^32) h
  constructor
  · linarith only [p,a]
  unfold bound
  linarith only [mul_le_mul_of_nonneg_left d p.le,a]

theorem sharp {c : ℝ} (h : c < 72) (L : ℝ) :
    ∀ᶠ m : ℕ in atTop, ∀ K ≥ m,
      (m+1:ℝ)/2048 ≤ Curvature.samples (signal K) m ∧
      L*S K m < m*(T K m - c*S K m) := by
  obtain ⟨j,b⟩ := exists_nat_gt ((L+bound)/(72-c))
  filter_upwards [eventually_ge_atTop j,eventually_ge_atTop (2^32)] with m u v
  intro K l
  obtain ⟨p,d⟩ := relative v l
  have e : L+bound < m*(72-c) :=
    (div_lt_iff₀ (sub_pos.mpr h)).mp (b.trans_le (by exact_mod_cast u))
  have a := mul_le_mul_of_nonneg_left (neg_le_abs (T K m-72*S K m)) (Nat.cast_nonneg m)
  exact ⟨growth l,by linarith only [d,a,mul_lt_mul_of_pos_right e p]⟩

#print axioms no_uniform_gap
#print axioms relative
#print axioms sharp
end ObliqueWilson.Time.Reset
