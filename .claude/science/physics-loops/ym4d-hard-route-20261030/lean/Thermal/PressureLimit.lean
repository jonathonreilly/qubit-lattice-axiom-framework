import Thermal.RatioLimit
import Thermal.Tail

/-! The rate exists on the calibrated cutoffs even when it is zero. -/

namespace GapChain.Thermal
open Filter ShortSteps Wilson Wilson.Assembly
noncomputable section

theorem growth_bound {β : ℝ} (hβ : 0 < β) {n : ℕ} (hn : 3 ≤ n) :
    pressure n β ≤ 96*β*(n:ℝ)^4 := by
  have hd : ∀ i, 2 ≤ sides (2*n) (cube (2*n)) i := by
    intro i
    fin_cases i <;> simp [sides,cube] <;> omega
  have hf : (Fintype.card (Site (sides (2*n) (cube (2*n)))) : ℝ) = (2*(n:ℝ))^4 := by
    unfold Site
    rw [Fintype.card_pi]
    simp only [Fintype.card_fin, Fin.prod_univ_four]
    change ((2*n*(2*n)*(2*n)*(2*n) : ℕ) : ℝ) = _
    push_cast
    ring
  have h := jensen β (sides (2*n) (cube (2*n)))
  rw [mean_action hd,hf] at h
  have hh : -β * (6 * (2*(n:ℝ))^4) ≤ Real.log (Z β (2*n) (cube (2*n))) :=
    (Real.le_log_iff_exp_le (partition_pos _ _)).mpr h
  obtain ⟨hp,hu⟩ := Z_bounds β hβ n (cube (2*n))
  unfold pressure
  linarith [Real.log_nonpos hp.le hu]

theorem pressure_limit {β D : ℝ} (hβ : 0 < β) (hd : 0 < D)
    (hl : ∀ n : ℕ, 800 ≤ n → Real.exp (-D*n) < 10082 * pressure n β) :
    Tendsto (fun n : ℕ => -Real.log (pressure n β) / n) atTop
      (nhds (best (torusData β hβ))) := by
  let T := torusData β hβ
  have hs : ∀ n : ℕ, 800 ≤ n → Real.exp (-D*n) < 20164*T.seed n := by
    intro n hn
    have hu : pressure n β ≤ 2*T.seed n := (pressure_bounds hβ (by omega : 3 ≤ n)).2
    linarith [hl n hn]
  obtain ⟨hb,hz,_⟩ := lower_best hd hs
  have hp : ∀ n : ℕ, 800 ≤ n → 0 < pressure n β := by
    intro n hn
    linarith [hl n hn,Real.exp_pos (-D*n)]
  change Tendsto _ _ (nhds (best T))
  apply tendsto_order.mpr
  constructor
  · intro r hr
    have ht : ∀ᶠ n : ℕ in atTop, pressure n β < Real.exp (-r*n) := by
      by_cases hg : 0 < best T
      · obtain ⟨s,hs',hu⟩ := exists_between (max_lt hg hr)
        have hm := (max_lt_iff.mp hs').1
        filter_upwards [propagate_rate hm (fit_below hm hu),eventually_ge_atTop 800] with n h hn
        have hw : pressure n β ≤ 2*T.seed n := (pressure_bounds hβ (by omega : 3 ≤ n)).2
        have hx := Real.exp_le_exp.mpr (mul_le_mul_of_nonneg_right
          (neg_le_neg (max_lt_iff.mp hs').2.le) (Nat.cast_nonneg (α := ℝ) n))
        linarith [h.2,Real.exp_pos (-s*n)]
      have hr' : 0 < -r := by linarith
      filter_upwards [absorb hr' (96*β) 4,eventually_ge_atTop 800] with n h hn
      rw [neg_neg,show r*(n:ℝ) = -(-r*n) by ring,Real.exp_neg] at h
      have hm := (div_le_iff₀ (Real.exp_pos (-r*n))).mp (by
        rw [div_eq_mul_inv]
        exact h : 10082*(96*β*n^4) / Real.exp (-r*n) ≤ 1)
      linarith [growth_bound hβ (by omega : 3 ≤ n), Real.exp_pos (-r*n)]
    filter_upwards [ht,eventually_ge_atTop 800] with n hn hn'
    rw [lt_div_iff₀ (by exact_mod_cast (show 0 < n by omega) : (0:ℝ) < n)]
    linarith [(Real.log_lt_iff_lt_exp (hp n hn')).mpr hn]
  · intro g hg
    obtain ⟨r,hr,hu⟩ := exists_between hg
    have hr' := hz.trans_lt hr
    obtain ⟨s,hsr,hsg⟩ := exists_between hu
    filter_upwards [factor hsr,factor hsg,eventually_ge_atTop 800] with n hf hf₁ hn
    have hn' : (0:ℝ) < n := by exact_mod_cast (show 0 < n by omega)
    rw [div_lt_iff₀ hn']
    by_contra! h
    have he := (Real.log_le_iff_le_exp (hp n hn)).mp
      (by linarith : Real.log (pressure n β) ≤ -g*n)
    have hf' : HasSeedRate T r := by
      have hx' := tiny_seed hβ (by omega : 3 ≤ n)
        (by positivity : 0 ≤ 10082*Real.exp (-g*n))
        (by linarith [Real.exp_le_one_iff.mpr (mul_nonpos_of_nonpos_of_nonneg
          (neg_nonpos.mpr hr'.le) hn'.le)] : 10082*Real.exp (-g*n) ≤ 1)
        (by linarith : 10082*pressure n β ≤ 10082*Real.exp (-g*n))
      change 5041*T.seed n ≤ _ at hx'
      refine ⟨n,hn,?_⟩
      linarith [Real.exp_pos (-s*n)]
    exact hr.not_ge (le_csSup hb (show r ∈ rates T from Or.inr ⟨hr',hf'⟩))

#print axioms growth_bound
#print axioms pressure_limit
end
end GapChain.Thermal
