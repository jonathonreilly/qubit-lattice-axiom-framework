import Thermal.SignRegion

namespace GapChain.Thermal
open Wilson Wilson.Assembly Filter ShortSteps MeasureTheory
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
noncomputable section

variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

theorem sign_scales (hL : Conventions.IsAdmissibleBlockingFactor L)
    {X₂ X₄} (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    {T ε : ℝ} (he : 0 < ε) :
    ∀ᶠ j in atTop, 10000 ≤ (K j:ℝ)*Real.log L ∧
      37/100*((K j:ℝ)*Real.log L) ≤ betaAt L M (K j) g₀ ∧
      96*T^4*Real.exp (-((K j:ℝ)*Real.log L)/50) ≤ ε := by
  have hl : 2 ≤ L := by have := hL.2; omega
  have hlog : 0 < Real.log L := Real.log_pos (by exact_mod_cast (by omega : 1 < L))
  have hlim : (37/100:ℝ) < 11 / (3*Real.pi^2) := by
    rw [lt_div_iff₀ (by positivity)]
    nlinarith [Real.pi_lt_d4,Real.pi_pos]
  have hm : StrictMono fun j => (K j : ℕ) := fun _ _ hij => hw.inputs.strictMono hij
  obtain ⟨b,hb⟩ := exists_nat_gt ((10000+50*(96*T^4/ε))/Real.log L)
  filter_upwards [hw.2.2.2.2.2.1.eventually (lt_mem_nhds hlim),
    hm.tendsto_atTop (eventually_gt_atTop b)] with j hβ hj
  have hk : 0 < (K j:ℝ) := Nat.cast_pos.mpr (K j).property
  change 37/100 < betaAt L M (K j) g₀ / ((K j:ℝ)*Real.log L) at hβ
  have hh := (div_lt_iff₀ hlog).mp (hb.trans (by exact_mod_cast hj : (b:ℝ) < (K j:ℝ)))
  have hp : 0 ≤ 96*T^4/ε := by positivity
  refine ⟨by linarith only [hh,hp],((lt_div_iff₀ (mul_pos hk hlog)).mp hβ).le,?_⟩
  rw [neg_div,Real.exp_neg,mul_inv_le_iff₀ (Real.exp_pos _),mul_comm ε,← div_le_iff₀ he]
  linarith only [hh,Real.add_one_le_exp ((K j:ℝ)*Real.log L/50)]

theorem sign_budget_box (hL : 0 < L) (K : ℕ → ℕ+) (j : ℕ) {n : ℕ} {T : ℝ}
    (ht : mesh L K j * ((n:ℝ)+4) ≤ T) (d : Moves (shortFaces n)) :
    (∑ s ∈ linkedSets d, walkBudget (signScale ((K j:ℝ)*Real.log L)) s) ≤
      96*T^4*Real.exp (-((K j:ℝ)*Real.log L)/50) := by
  let A := (K j:ℝ)*Real.log L
  have hpow : (signScale A)^5 = (mesh L K j)^4 * Real.exp (-A/50) := by
    rw [sign_scale_pow,mesh_exp hL,← Real.exp_add]
    dsimp only [A]
    push_cast
    congr 1
    ring
  have ha := mesh_pos hL K j
  have hh : mesh L K j * n ≤ T := by linarith
  refine (walk_budget_sum (a := signScale A) (Real.exp_pos _).le d).trans ?_
  rw [hpow,short_faces_card]
  push_cast
  have hs := mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (by positivity) hh 4)
    (Real.exp_pos (-A/50)).le
  change _ ≤ 96*T^4*Real.exp (-A/50)
  linarith only [hs]

theorem sign_box (hL : Conventions.IsAdmissibleBlockingFactor L)
    {X₂ X₄} (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    (T : ℝ) {ε : ℝ} (he : 0 < ε) :
    ∀ᶠ j in atTop, ∀ n : ℕ, 800 ≤ n → mesh L K j * ((n:ℝ)+4) ≤ T →
      ∀ d : Moves (shortFaces n),
        (1-ε) * Z (betaAt L M (K j) g₀) n (cube (2*n)) ≤ signZ (betaAt L M (K j) g₀) d := by
  have hl : 0 < L := by have := hL.2; omega
  filter_upwards [sign_scales (T := T) hL hw he] with j h n hn ht d
  let A := (K j:ℝ)*Real.log L
  let β := betaAt L M (K j) g₀
  have h₁ : restrictedZ β (1/256) (linkedSets d) (walkBudget (signScale A)) ≤ signZ β d :=
    setIntegral_mono_set (integrable_density β _).integrableOn
      (ae_of_all _ fun _ => (Real.exp_pos _).le) (ae_of_all _ fun _ ht => sign_subset h.1 h.2.1 d ht)
  have ha : 0 ≤ signScale A := (Real.exp_pos _).le
  have hh : Z β n (cube (2*n)) - restrictedZ β (1/256) (linkedSets d) (walkBudget (signScale A))
      ≤ ε * Z β n (cube (2*n)) :=
    (patch_mass_loss (hw.inputs.beta_pos j) (by norm_num : (0:ℝ) < 1/256) (by norm_num)
      (ratio_reflect hn) _ _ (fun _ _ => by unfold walkBudget; positivity)).trans
      (mul_le_mul_of_nonneg_right ((sign_budget_box hl K j ht d).trans h.2.2) (partition_pos _ _).le)
  exact le_trans (by linarith only [hh]) h₁

#print axioms sign_scales
#print axioms sign_budget_box
#print axioms sign_box
end
end GapChain.Thermal
