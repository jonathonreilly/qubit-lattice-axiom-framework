import Thermal.Sharp

namespace GapChain.Thermal
open ShortSteps Filter
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
noncomputable section

def improved (A : ℕ) : ℝ := Real.log (1848/1765) / ((201/200)*A)

theorem improved_pos {A : ℕ} (hA : 0 < A) : 0 < improved A :=
  div_pos (Real.log_pos (by norm_num)) (by positivity)

theorem rate_comparison {A : ℕ} (hA : 0 < A) :
    1500 * gapRate (262144*A) < improved A := by
  have hlo : (16:ℝ)*(1 - (100287/100000 : ℝ)⁻¹) ≤ Real.log (1848/1765) := by
    have h := Real.log_le_log (by norm_num : (0:ℝ) < (100287/100000)^16)
      (by norm_num : (100287/100000:ℝ)^16 ≤ 1848/1765)
    rw [Real.log_pow] at h
    push_cast at h
    linarith [Real.one_sub_inv_le_log_of_pos (by norm_num : (0:ℝ) < 100287/100000)]
  have hhi : Real.log ((2:ℝ)^18/5041) ≤ 6 * 0.6931471808 + 4096/5041 - 1 := by
    rw [show (2:ℝ)^18/5041 = 2^6 * (4096/5041) by norm_num,
      Real.log_mul (by norm_num) (by norm_num), Real.log_pow]
    push_cast
    linarith [Real.log_two_lt_d9,Real.log_le_sub_one_of_pos (by norm_num : (0:ℝ) < 4096/5041)]
  unfold gapRate improved
  push_cast
  have hA' : (0:ℝ) < A := by exact_mod_cast hA
  field_simp
  linarith

theorem ordinary_test {L M A : ℕ} {g₀ : ℝ} {K : ℕ → ℕ+}
    (hL : 0 < L) (hA : 0 < A) (ho : Occurs ordinary L M g₀ K A) :
    Test L M g₀ K (improved A) := by
  unfold Occurs at ho
  unfold Test
  refine ho.mono ?_
  rintro j ⟨n,hn,he,ht⟩
  have ha := mesh_pos hL K j
  have hroom : mesh L K j * n ≤ A := by
    have hl : (n:ℝ) ≤ A * (L:ℝ)^(K j : ℕ) := by exact_mod_cast he
    have hp : 0 < (L:ℝ)^(K j : ℕ) := by positivity
    simp only [mesh,PeriodicLattice.meshSize,zpow_neg,zpow_natCast]
    rw [inv_mul_le_iff₀ hp,mul_comm]
    exact hl
  have hn' : (800:ℝ) ≤ n := by exact_mod_cast hn
  have hd : mesh L K j * (n+4) ≤ (201/200)*A := by
    linarith [mul_le_mul_of_nonneg_left hn' ha.le]
  have hx : improved A * mesh L K j * (n+4) ≤ Real.log (1848/1765) := by
    have hm := mul_le_mul_of_nonneg_left hd (improved_pos hA).le
    rw [← mul_assoc] at hm
    refine hm.trans_eq ?_
    exact div_mul_cancel₀ _ (by positivity : (201:ℝ)/200 * A ≠ 0)
  have hs : 1765/1848 ≤ slack (improved A * mesh L K j) n := by
    rw [slack, ← Real.log_le_iff_le_exp (by norm_num : (0:ℝ) < 1765/1848),
      show (1765:ℝ)/1848 = (1848/1765)⁻¹ by norm_num, Real.log_inv]
    linarith
  unfold ordinary at ht
  refine ⟨n,hn,?_⟩
  unfold passesAt
  refine ht.trans ?_
  exact mul_le_mul_of_nonneg_right (by linarith) (Wilson.partition_pos _ _).le

def Comparison (L M : ℕ) (g₀ : ℝ) : Prop :=
  ∃ K v ν S X₂ X₄, FixedObservableWitnesses L M g₀ K v ν S X₂ X₄ ∧
    Excitation.Rich S ∧
    (∃ D : ℝ, 0 < D ∧ ∀ᶠ j in atTop, ∀ n : ℕ, 800 ≤ n →
      ¬ passesAt (betaAt L M (K j) g₀) (D * mesh L K j) n) ∧
    (∀ m, 0 < m → Test L M g₀ K m →
      HasMassGap (centredOf S) m ∧ HasUniqueVacuum (centredOf S)) ∧
    (∀ A, 0 < A → Occurs ordinary L M g₀ K A →
      HasMassGap (centredOf S) (improved A) ∧ HasUniqueVacuum (centredOf S))

theorem su2_comparison : FixedObservableLimit Comparison := by
  obtain ⟨L₀,h⟩ := su2_tail
  refine ⟨max L₀ 13, fun L hodd hL => ?_⟩
  obtain ⟨M,δ,hside,hδ,hall,hlim⟩ := h L hodd ((le_max_left ..).trans hL)
  have hadm : Conventions.IsAdmissibleBlockingFactor L := ⟨hodd,(le_max_right ..).trans hL⟩
  refine ⟨M,δ,hside,hδ,hall,fun g₀ hg₀ => ?_⟩
  obtain ⟨K,v,ν,S,X₂,X₄,hw,hr,_⟩ := hlim g₀ hg₀
  have hp : 0 < L := lt_of_lt_of_le (by decide : 0 < 13) hadm.2
  exact ⟨K,v,ν,S,X₂,X₄,hw,hr,ratio_floor hadm hw.inputs hr,
    fun _ => test_gap hadm hw.inputs,fun _ ha ho =>
      test_gap hadm hw.inputs (improved_pos ha) (ordinary_test hp ha ho)⟩

#print axioms improved_pos
#print axioms rate_comparison
#print axioms ordinary_test
#print axioms su2_comparison
end
end GapChain.Thermal
