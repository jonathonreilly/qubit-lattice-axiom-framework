import Thermal.LiftDistance
import Thermal.SignBox
import Thermal.TurnFit

namespace GapChain.Thermal
open Wilson Wilson.Assembly Filter ShortSteps
open YangMills YangMills.Construction SeparatedTuples LimitTheorem
noncomputable section
variable {L M : ℕ} {g₀ : ℝ} {K v : ℕ → ℕ+} {ν : CutoffStates L K} {S : CumulantFamily}

theorem lift_physical (hL : Conventions.IsAdmissibleBlockingFactor L)
    {X₂ X₄} (hw : FixedObservableWitnesses L M g₀ K v ν S X₂ X₄)
    {δ : ℝ} (hδ : 0 < δ) (r : ℕ) :
    ∀ᶠ j in atTop, ∀ N : Sides, (∀ i l : Dir, i ≠ l → canReflect N i ∨ canReflect N l) →
      ∀ (p q : Site N × Plane) (i : Dir) (k : ℕ), (∀ l, k ≤ N l) →
        k ≤ cyclicGap (p.1 i) (q.1 i) + 1 → δ ≤ mesh L K j * k →
        let β := betaAt L M (K j) g₀
        |wilsonCov β (faceValue p) (faceValue q) -
          wilsonCov β (liftMean β (faceValue p)) (liftMean β (faceValue q))| ≤
            mesh L K j ^ r := by
  have hl : 0 < L := by have := hL.2; omega
  have hh := beta_fits hL hw (A := 12*((r:ℝ)+1)) (by positivity) hδ
  filter_upwards [sign_scales (T := 1) hL hw (by norm_num : (0:ℝ) < 1),hh] with j h ht
  intro N hN p q i k hn hk hd
  let β := betaAt L M (K j) g₀
  let A := (K j:ℝ)*Real.log L
  have hA : 10000 ≤ A := h.1
  have hb : 37/100*A ≤ β := h.2.1
  have hp : 64 ≤ β := by linarith only [hA,hb]
  have ha := mesh_pos hl K j
  have ht' : 12*((r:ℝ)+1)*β ≤ k := le_of_mul_le_mul_left (ht.trans hd) ha
  have hr : 12*((r:ℝ)+1) ≤ k :=
    (le_mul_of_one_le_right (by positivity) (by linarith only [hp] : 1 ≤ β)).trans ht'
  refine (coordinate_covariance hp hN p q i hn hk).trans ?_
  rw [mesh_exp hl]
  have h₈ : 8 ≤ Real.exp A := by linarith only [hA,Real.add_one_le_exp A]
  refine (mul_le_mul_of_nonneg_right h₈ (Real.exp_pos _).le).trans ?_
  rw [← Real.exp_add,Real.exp_le_exp]
  change A + -(β * k / 4) ≤ -((r:ℝ)*A)
  have h₁ : A ≤ 3*β := by linarith only [hb,hA]
  linarith only [mul_le_mul_of_nonneg_left hr (by linarith only [hp] : 0 ≤ β),
    mul_le_mul_of_nonneg_left h₁ (by positivity : 0 ≤ (r:ℝ)+1)]

#print axioms lift_physical
end
end GapChain.Thermal
