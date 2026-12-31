import Thermal.Extraction
import Thermal.FactorLimit

/-! On the calibrated sequence every pointwise comparison of the
ordinary one-step kernel to a product loses powers of the mesh. -/

namespace GapChain.Thermal
open Filter Wilson ShortSteps
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
noncomputable section

theorem volume_even (n : ℕ) :
    Fintype.card (Vertex (cube (2*n))) = 8*n^3 := by
  unfold Vertex
  rw [Fintype.card_pi]
  simp only [Fintype.card_fin,Fin.prod_univ_three]
  change 2*n*(2*n)*(2*n) = 8*n^3
  ring

theorem mesh_exp {L : ℕ} (hL : 0 < L) (K : ℕ → ℕ+) (j k : ℕ) :
    (mesh L K j)^k = Real.exp (-((k:ℝ)*((K j:ℝ)*Real.log L))) := by
  simp only [mesh,PeriodicLattice.meshSize,zpow_neg,zpow_natCast]
  rw [inv_pow,Real.exp_neg,Real.exp_nat_mul,Real.exp_nat_mul,
    Real.exp_log (show (0:ℝ) < L by exact_mod_cast hL)]

variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

theorem calibrated_factor (hL : Conventions.IsAdmissibleBlockingFactor L)
    {X₂ X₄} (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄) :
    ∀ᶠ j in atTop, ∀ n : ℕ, 0 < n → ∀ k : ℕ, 3*k ≤ n^3 →
      ∀ (r : ℝ) (p q : Slice (cube (2*n)) → ℝ), 0 ≤ r →
      (∀ u w, r * transferKernel (betaAt L M (K j) g₀) (cube (2*n)) (u,w) ≤ p u * q w ∧
        p u * q w ≤ 2 * transferKernel (betaAt L M (K j) g₀) (cube (2*n)) (u,w)) →
      r ≤ 2 * (mesh L K j)^k := by
  have hmono : StrictMono fun j => (K j : ℕ) := fun _ _ hij => hw.inputs.strictMono hij
  have hp : 2 ≤ L := by have := hL.2; omega
  have hlog : 0 < Real.log L := Real.log_pos (by exact_mod_cast (by omega : 1 < L))
  have hlim : (1/3:ℝ) < 11 / (3*Real.pi^2) := by
    rw [lt_div_iff₀ (by positivity)]
    nlinarith [Real.pi_lt_d2,Real.pi_pos]
  obtain ⟨B,hB⟩ := eventually_atTop.mp rank_one_limit
  obtain ⟨N,hN⟩ := exists_nat_gt (3*B / Real.log L)
  have hc := hw.2.2.2.2.2.1
  filter_upwards [hc.eventually (lt_mem_nhds hlim),hmono.tendsto_atTop (eventually_gt_atTop N)]
    with j hβ hj
  intro n hn k hk r p q hr hf
  let β := betaAt L M (K j) g₀
  have hK : (0:ℝ) < ((K j : ℕ) : ℝ) := Nat.cast_pos.mpr (K j).property
  change 1/3 < β / ((K j:ℝ)*Real.log L) at hβ
  have hl := (lt_div_iff₀ (mul_pos hK hlog)).mp hβ
  have ht := (div_lt_iff₀ hlog).mp (hN.trans (by exact_mod_cast hj : (N:ℝ) < (K j:ℝ)))
  have he : 2 ∣ spatialSides (cube (2*n)) 0 := dvd_mul_right 2 n
  have hs : 2 ≤ spatialSides (cube (2*n)) 0 := by change 2 ≤ 2*n; omega
  refine (hB β (by linarith only [ht,hl]) _ he hs r p q hr hf).trans ?_
  rw [mesh_exp (by omega),volume_even]
  apply mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr _) (by norm_num)
  have hk' : 3*(k:ℝ) ≤ (n:ℝ)^3 := by exact_mod_cast hk
  push_cast
  linarith only [mul_le_mul_of_nonneg_right hk' (hw.inputs.beta_pos j).le,
    mul_le_mul_of_nonneg_left hl.le (Nat.cast_nonneg (α := ℝ) k)]

#print axioms volume_even
#print axioms mesh_exp
#print axioms calibrated_factor
end
end GapChain.Thermal
