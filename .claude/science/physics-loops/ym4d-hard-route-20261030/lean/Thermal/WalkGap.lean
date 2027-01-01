import Thermal.WalkRegion

namespace GapChain.Thermal
open Wilson Wilson.Assembly MeasureTheory Filter ShortSteps
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
noncomputable section

variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

theorem walk_scales (hL : Conventions.IsAdmissibleBlockingFactor L)
    {X₂ X₄} (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄) (T : ℝ) :
    ∀ᶠ j in atTop, (K j:ℝ)*Real.log L ≤ 3*betaAt L M (K j) g₀ ∧
      96*T^4*mesh L K j ≤ 1/1000 := by
  have hl : 2 ≤ L := by have := hL.2; omega
  have hlog : 0 < Real.log L := Real.log_pos (by exact_mod_cast (by omega : 1 < L))
  have hlim : (1/3:ℝ) < 11 / (3*Real.pi^2) := by
    rw [lt_div_iff₀ (by positivity)]
    nlinarith [Real.pi_lt_d2,Real.pi_pos]
  have hg := scales_grow hl hw.inputs.strictMono (eventually_ge_atTop ⌈96000*T^4⌉₊)
  filter_upwards [hw.2.2.2.2.2.1.eventually (lt_mem_nhds hlim),hg] with j hβ hj
  have hk : 0 < (K j:ℝ) := Nat.cast_pos.mpr (K j).property
  change 1/3 < betaAt L M (K j) g₀ / ((K j:ℝ)*Real.log L) at hβ
  refine ⟨by linarith only [(lt_div_iff₀ (mul_pos hk hlog)).mp hβ],?_⟩
  change ⌈96000*T^4⌉₊ ≤ L^(K j:ℕ) at hj
  have hh := (Nat.le_ceil (96000*T^4)).trans (Nat.cast_le.mpr hj)
  rw [Nat.cast_pow] at hh
  simp only [mesh,PeriodicLattice.meshSize,zpow_neg,zpow_natCast]
  rw [mul_inv_le_iff₀ (pow_pos (show (0:ℝ) < L by exact_mod_cast (by omega : 0 < L)) _)]
  linarith only [hh]

theorem walk_gap (hL : Conventions.IsAdmissibleBlockingFactor L)
    {X₂ X₄} (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄) {T : ℝ} (hT : 0 < T)
    (hp : ∃ᶠ j in atTop, ∃ n : ℕ, 800 ≤ n ∧ mesh L K j * ((n:ℝ)+4) ≤ T ∧
      ∃ d : Moves (shortFaces n), 50 * (walkZ (betaAt L M (K j) g₀) d)^2 ≤
        51 * Z (betaAt L M (K j) g₀) (2*n) (cube (2*n))) :
    HasMassGap (centredOf S) (Real.log 2 / T) ∧ HasUniqueVacuum (centredOf S) := by
  apply restricted_gap hL hw.inputs hT
  refine (hp.and_eventually (walk_scales hL hw T)).mono ?_
  rintro j ⟨⟨n,hn,ht,d,hr⟩,hb,hc⟩
  have hl : 0 < L := by have := hL.2; omega
  have ha := mesh_pos hl K j
  refine ⟨n,hn,ht,1/16,linkedSets d,walkBudget (mesh L K j),by norm_num,by norm_num,
    fun s _ => by unfold walkBudget; positivity,(walk_budget_box ha.le ht d).trans hc,?_⟩
  refine le_trans (mul_le_mul_of_nonneg_left
    (pow_le_pow_left₀ ?_ (restrict_walk hl hb d) 2) (by norm_num)) hr
  exact integral_nonneg (fun _ => (Real.exp_pos _).le)

#print axioms walk_scales
#print axioms walk_gap
end
end GapChain.Thermal
