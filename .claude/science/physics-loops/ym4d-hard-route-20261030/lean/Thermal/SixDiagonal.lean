import Thermal.SixSigns
import Thermal.HaarVariance

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable (u v : Slice sixBox)

theorem trace_shift (a : SU2) :
    (∫ h, halfTrace (h*a)^2 ∂linkHaar) = traceMoment := by
  have he (h : SU2) : halfTrace (h*a) = halfTrace (a*h) :=
    congrArg (fun z : ℂ => z.re / 2) (Matrix.trace_mul_comm h.val a.val)
  simp_rw [he]
  exact integral_mul_left_eq_self (fun h => halfTrace h^2) a

theorem mark_square (e : LinkSix) :
    (∫ g, mark u v e g ^ 2 ∂gaugeHaar sixBox) = traceMoment := by
  let a (h : SU2) : Gauges sixBox := fun x => if x = e.1 then h else 1
  have ha : Continuous a := by
    apply continuous_pi
    intro x
    by_cases hx : x = e.1 <;> simp only [a,hx,if_true,if_false] <;> fun_prop
  let M (h : SU2) (g : Gauges sixBox) := mark u v e (a h*g) ^ 2
  have hi : Integrable (Function.uncurry M) (linkHaar.prod (gaugeHaar sixBox)) := by
    apply Continuous.integrable_of_hasCompactSupport _ (HasCompactSupport.of_compactSpace _)
    exact ((mark_cont u v e).comp ((ha.comp continuous_fst).mul continuous_snd)).pow 2
  have he (g : Gauges sixBox) : (∫ h, M h g ∂linkHaar) = traceMoment := by
    rw [← trace_shift (gaugeAction sixBox (v,g) e * (u e)⁻¹)]
    exact integral_congr_ae (ae_of_all _ fun h => by
      simp [M,a,mark,gaugeAction,mul_assoc,show spatialStep e.1 e.2 ≠ e.1 from dest_ne e])
  have hx (h : SU2) : (∫ g, M h g ∂gaugeHaar sixBox) =
      ∫ g, mark u v e g ^ 2 ∂gaugeHaar sixBox :=
    integral_mul_left_eq_self (fun g => mark u v e g ^ 2) (a h)
  have hh := integral_integral_swap (f := M) hi
  simpa only [he,hx,integral_const,probReal_univ,one_smul] using hh

theorem gaugeSum_square :
    (∫ g, gaugeSum u v g ^ 2 ∂gaugeHaar sixBox) = Fintype.card LinkSix * traceMoment := by
  let μ := gaugeHaar sixBox
  have hi (e f : LinkSix) :
      Integrable (fun g => mark u v e g * mark u v f g) μ :=
    ((mark_cont u v e).mul (mark_cont u v f)).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  have h (e : LinkSix) :
      (∫ g, ∑ f, mark u v e g * mark u v f g ∂μ) = traceMoment := by
    rw [integral_finsetSum _ (fun f _ => hi e f),
      Finset.sum_eq_single_of_mem e (Finset.mem_univ _)
        (fun f _ hf => pair_zero u v (Ne.symm hf))]
    simp_rw [← sq]
    exact mark_square u v e
  simp only [gaugeSum,sq,Finset.sum_mul]
  simp only [Finset.mul_sum]
  rw [integral_finsetSum _ (fun e _ => integrable_finsetSum _ (fun f _ => hi e f))]
  exact (Finset.sum_congr rfl (fun e _ => h e)).trans (by simp)

#print axioms trace_shift
#print axioms mark_square
#print axioms gaugeSum_square
end
end GapChain.Thermal
