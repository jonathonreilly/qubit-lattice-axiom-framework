import Thermal.LiftApprox
import Thermal.SignBox

/-! The support in lattice units can be fixed for each desired power.
The constants do not depend on the order or the box. -/

namespace GapChain.Thermal
open Wilson Wilson.Assembly Filter ShortSteps
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
noncomputable section
variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

theorem local_power (hL : Conventions.IsAdmissibleBlockingFactor L)
    {X₂ X₄} (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄) (r : ℕ) :
    ∀ᶠ j in atTop, ∀ N : Sides, (∀ i l : Dir, i ≠ l → canReflect N i ∨ canReflect N l) →
      ∀ k : ℕ, 12*(r+1) ≤ k → (∀ l, k ≤ N l) →
      ∀ s : Plaquettes N, scattered k s → ∀ f : Config N → ℝ, signFree f →
        let β := betaAt L M (K j) g₀
        |wilsonMean β (fun U => f U * ∏ p ∈ s, faceValue p U) -
          wilsonMean β (fun U => f U * ∏ p ∈ s, localTrace β k p U)| ≤
            s.card * mesh L K j ^ r := by
  have hl : 0 < L := by have := hL.2; omega
  filter_upwards [sign_scales (T := 1) hL hw (by norm_num : (0:ℝ) < 1)] with j h
  intro N hN k hk hn s hs f hf
  let β := betaAt L M (K j) g₀
  let A := (K j:ℝ)*Real.log L
  have hA : 10000 ≤ A := h.1
  have hb : 37/100*A ≤ β := h.2.1
  have hp : 64 ≤ β := by linarith only [hA,hb]
  refine (local_products hp (by omega : 0 < k) hN hn s hs hf).trans
    (mul_le_mul_of_nonneg_left ?_ (by positivity))
  have hr : 12*((r:ℝ)+1) ≤ k := by exact_mod_cast hk
  rw [mesh_exp hl]
  have he : 12 ≤ Real.exp A := by linarith only [hA,Real.add_one_le_exp A]
  refine (mul_le_mul_of_nonneg_right he (Real.exp_pos _).le).trans ?_
  rw [← Real.exp_add,Real.exp_le_exp]
  change A + -(β * k / 4) ≤ -((r:ℝ)*A)
  have h₁ : A ≤ 3*β := by linarith only [hb,hA]
  linarith only [mul_le_mul_of_nonneg_left hr (by linarith only [hp] : 0 ≤ β),
    mul_le_mul_of_nonneg_left h₁ (by positivity : 0 ≤ (r:ℝ)+1)]

theorem scattered_of_coordinates {N : Sides} {k : ℕ} {s : Plaquettes N}
    (hd : ∀ p ∈ s, ∀ q ∈ s, p ≠ q → ∃ i, k ≤ cyclicGap (p.1 i) (q.1 i) + 1) :
    scattered k s := by
  intro p hp q hq he t ht ht₁ ht₂
  obtain ⟨i,hi⟩ := hd p hp q hq he
  exact hi.trans (coordinate_separation i p q t ht ht₁ ht₂)

#print axioms local_power
#print axioms scattered_of_coordinates
end
end GapChain.Thermal
