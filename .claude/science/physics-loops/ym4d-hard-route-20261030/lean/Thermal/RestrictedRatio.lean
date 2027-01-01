import Thermal.RestrictedWilson
import Thermal.Sharp

/-! Reducing the finite ratio test to a region of controlled action.
The short period alone needs a bound on the excluded weight. -/

namespace GapChain.Thermal
open Wilson Wilson.Assembly Filter ShortSteps
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
noncomputable section

theorem ratio_reflect {n : ℕ} (hn : 800 ≤ n) (i j : Dir) (hij : i ≠ j) :
    canReflect (sides n (cube (2*n))) i ∨ canReflect (sides n (cube (2*n))) j := by
  have h (k : Dir) (hk : k ≠ 0) : canReflect (sides n (cube (2*n))) k := by
    have hx : sides n (cube (2*n)) k = n+n := by
      fin_cases k
      · exact (hk rfl).elim
      all_goals change 2*n = _; omega
    exact ⟨hx ▸ Even.add_self n,by omega⟩
  by_cases hi : i = 0
  · exact Or.inr (h j (hi ▸ hij.symm))
  exact Or.inl (h i hi)

def restrictedTest (β : ℝ) (n : ℕ) :=
  ∃ (u : ℝ) (C : Finset (Plaquettes (sides n (cube (2*n)))))
      (a : Plaquettes (sides n (cube (2*n))) → ℝ),
    0 < u ∧ u ≤ 1 ∧ (∀ s ∈ C, 0 ≤ a s) ∧ (∑ s ∈ C, a s) ≤ 1/1000 ∧
    50 * (restrictedZ β u C a)^2 ≤ 51 * Z β (2*n) (cube (2*n))

theorem restricted_pass {β r : ℝ} {n : ℕ} (hb : 0 < β) (hn : 800 ≤ n)
    (hs : 1/2 ≤ slack r n) (ht : restrictedTest β n) :
    passesAt β r n := by
  obtain ⟨u,C,a,hu,h1,ha,hc,hr⟩ := ht
  let R := cube (2*n)
  have hz : 0 < Z β n R := partition_pos _ _
  have hw : 0 < Z β (2*n) R := partition_pos _ _
  have hm : Z β n R - restrictedZ β u C a ≤ 1/1000 * Z β n R :=
    (patch_mass_loss hb hu h1 (ratio_reflect hn) C a ha).trans
      (mul_le_mul_of_nonneg_right hc hz.le)
  have he := pow_le_pow_left₀ (by positivity : 0 ≤ 999/1000 * Z β n R)
    (show 999/1000 * Z β n R ≤ restrictedZ β u C a by linarith only [hm]) 2
  change 50 * (restrictedZ β u C a)^2 ≤ 51 * Z β (2*n) R at hr
  change Z β n R ^ 2 ≤ (1+84/1765*slack r n) * Z β (2*n) R
  linarith only [he,hr,hw,mul_le_mul_of_nonneg_right hs hw.le]

variable {L M : ℕ} {g₀ : ℝ} {K : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

theorem restricted_gap (hL : Conventions.IsAdmissibleBlockingFactor L)
    (h : Inputs L M g₀ K ν S) {T : ℝ} (hT : 0 < T)
    (hp : ∃ᶠ j in atTop, ∃ n : ℕ, 800 ≤ n ∧ mesh L K j * ((n:ℝ)+4) ≤ T ∧
      restrictedTest (betaAt L M (K j) g₀) n) :
    HasMassGap (centredOf S) (Real.log 2 / T) ∧ HasUniqueVacuum (centredOf S) := by
  apply test_gap hL h (div_pos (Real.log_pos (by norm_num)) hT)
  unfold Test
  refine hp.mono ?_
  rintro j ⟨n,hn,ht,hr⟩
  have hw : -Real.log 2 ≤ -(Real.log 2 / T * mesh L K j) * ((n:ℝ)+4) := by
    have hh := Real.log_pos (by norm_num : (1:ℝ) < 2)
    field_simp
    linarith only [ht]
  have hu := Real.exp_le_exp.mpr hw
  rw [Real.exp_neg,Real.exp_log (by norm_num : (0:ℝ) < 2),← one_div] at hu
  exact ⟨n,hn,restricted_pass (h.beta_pos j) hn hu hr⟩

#print axioms ratio_reflect
#print axioms restricted_pass
#print axioms restricted_gap
end
end GapChain.Thermal
