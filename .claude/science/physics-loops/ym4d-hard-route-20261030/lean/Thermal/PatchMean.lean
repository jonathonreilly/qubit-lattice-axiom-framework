import Thermal.PatchKernel
import Thermal.MarkedTime

namespace GapChain.Thermal
open Wilson Wilson.Periodic Kernel MeasureTheory
noncomputable section
variable {R : Box}

def continuousMean (β : ℝ) (R : Box) (n : ℕ) : PairFn (Slice R) →L[ℝ] ℝ :=
  let M := markedMean β R n
  M.mkContinuous (M 1) (by
    intro p
    have h (x y : Slice R) : |p (x,y)| ≤ ‖p‖ := by
      rw [← Real.norm_eq_abs]
      exact p.norm_coe_le_norm _
    have h₁ : M p ≤ M (‖p‖ • (1 : PairFn (Slice R))) := by
      apply marked_order
      intro x y
      simpa using (abs_le.mp (h x y)).2
    have h₂ : M (-(‖p‖ • (1 : PairFn (Slice R)))) ≤ M p := by
      apply marked_order
      intro x y
      simpa using (abs_le.mp (h x y)).1
    rw [map_neg,map_smul,smul_eq_mul] at h₂
    rw [map_smul,smul_eq_mul] at h₁
    rw [Real.norm_eq_abs,mul_comm]
    exact abs_le.mpr ⟨h₂,h₁⟩)

def patchTilt (s : Finset (Edge R)) (c : ℝ) : PairFn (Slice R) :=
  NormedSpace.exp (c • patchLoss s)

theorem tilt_eval (s : Finset (Edge R)) (c : ℝ) (z : Slice R × Slice R) :
    patchTilt s c z = Real.exp (c * patchLoss s z) := by
  rw [Real.exp_eq_exp_ℝ]
  exact NormedSpace.map_exp (ContinuousMap.evalAlgHom ℝ ℝ z) (continuous_eval_const _) _

theorem tilt_split (s : Finset (Edge R)) (β u : ℝ) :
    patchTilt s ((1-u)*β) * temporal β R = patchKernel sᶜ β * patchKernel s (u*β) := by
  rw [patch_split s]
  ext z
  simp only [ContinuousMap.mul_apply,patch_eval,tilt_eval,← Real.exp_add]
  congr 1
  ring

theorem tilt_fixed (s : Finset (Edge R)) (β c : ℝ) (x y : Slice R) (g : Gauges R) :
    (patchTilt s c * temporal β R) (gaugeAction R (x,g),gaugeAction R (y,g)) =
      (patchTilt s c * temporal β R) (x,y) := by
  simp only [ContinuousMap.mul_apply,temporal_gauge,tilt_eval,patch_apply,loss]
  have h (e : Edge R) : gaugeAction R (y,g) e * (gaugeAction R (x,g) e)⁻¹ =
      g e.1 * (y e * (x e)⁻¹) * (g e.1)⁻¹ := by simp [gaugeAction,mul_assoc]
  simp only [h,halfTrace_conjugate]

theorem tilt_bound (s : Finset (Edge R)) {β u : ℝ} (hb : 0 < β)
    (hu : 0 < u) (h1 : u ≤ 1) (n : ℕ) :
    markedMean β R n (patchTilt s ((1-u)*β) * temporal β R) ≤
      (u^(2*s.card))⁻¹ * Z β (n+2) R := by
  rw [tilt_split,← marked_temporal,patch_split s]
  exact patch_comparison s (continuousMean β R n) (fun _ h => marked_gram hb.le n h) hb hu h1

#print axioms tilt_eval
#print axioms tilt_split
#print axioms tilt_fixed
#print axioms tilt_bound
end
end GapChain.Thermal
