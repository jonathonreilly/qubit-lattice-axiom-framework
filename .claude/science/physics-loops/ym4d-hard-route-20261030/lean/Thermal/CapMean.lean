import Thermal.Tilt
import Thermal.Travel

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section

attribute [local fun_prop] continuous_halfTrace

def poleBump (b : SU2) : C(SU2,ℝ) :=
  ⟨fun g => max 0 (1-140*loss g b),by unfold loss; fun_prop⟩

def poleMass (b : SU2) : ℝ := ∫ g, poleBump b g ∂linkHaar

theorem pole_pos (b : SU2) : 0 < poleMass b :=
  integral_pos_of_integrable_nonneg_nonzero (x := b) (poleBump b).continuous
    ((poleBump b).continuous.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))
    (fun _ => le_max_left ..) (by simp [poleBump,loss,show halfTrace 1 = 1 by simpa using align_self 1])

def polarRead : C(SU2,ℝ) :=
  ⟨fun g => max 0 (min 1 (1/2 + 5*halfTrace g)),by fun_prop⟩

theorem polar_range (g : SU2) : 0 ≤ polarRead g ∧ polarRead g ≤ 1 :=
  ⟨le_max_left ..,max_le zero_le_one (min_le_left ..)⟩

theorem cap_mean {β : ℝ} (b : SU2) (w f : C(SU2,ℝ))
    (hf : ∀ g, 0 ≤ f g ∧ f g ≤ 1)
    (h : ∀ g v, 0 < f g → loss v b < 1/140 → w g - w v ≤ -β/4) :
    meanTilt linkHaar w f ≤ Real.exp (-β/4) / poleMass b := by
  let A := ∫ g, Real.exp (w g) * f g ∂linkHaar
  have he (v : SU2) : poleBump b v * A ≤ Real.exp (-β/4) * Real.exp (w v) := by
    unfold A
    rw [← integral_const_mul]
    have hi : Integrable (fun g => poleBump b v * (Real.exp (w g) * f g)) linkHaar :=
      Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
    refine (integral_mono hi (integrable_const (Real.exp (-β/4) * Real.exp (w v))) ?_).trans_eq
      (by simp)
    intro g
    change poleBump b v * (Real.exp (w g) * f g) ≤ Real.exp (-β/4) * Real.exp (w v)
    by_cases hg : 0 < f g
    · by_cases hv : loss v b < 1/140
      · have hm : poleBump b v ≤ 1 :=
          max_le zero_le_one (by unfold loss; linarith only [halfTrace_le_one (v*b⁻¹)])
        refine (mul_le_of_le_one_left (mul_pos (Real.exp_pos _) hg).le hm).trans ?_
        refine (mul_le_of_le_one_right (Real.exp_pos _).le (hf g).2).trans ?_
        rw [← Real.exp_add,Real.exp_le_exp]
        linarith only [h g v hg hv]
      have hz : poleBump b v = 0 := max_eq_left (by linarith)
      rw [hz,zero_mul]
      positivity
    have hz := le_antisymm (le_of_not_gt hg) (hf g).1
    rw [hz,mul_zero,mul_zero]
    positivity
  have hh := integral_mono (μ := linkHaar)
    (Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _))
    (Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)) he
  rw [integral_mul_const,integral_const_mul,mul_comm _ A] at hh
  exact (div_le_div_iff₀ (tilt_pos linkHaar w) (pole_pos b)).mpr hh

#print axioms pole_pos
#print axioms polar_range
#print axioms cap_mean
end
end GapChain.Thermal
