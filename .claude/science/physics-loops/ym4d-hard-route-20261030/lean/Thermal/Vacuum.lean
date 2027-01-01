import Thermal.Centre
import Thermal.Complement

/-! A continuous nonnegative maximizing function invariant under all
spatial centre shifts. Only a pointwise lower inequality is needed. -/

namespace GapChain.Thermal
open MeasureTheory Wilson Kernel
noncomputable section
variable {R : Box}

def joinBits (b c : Bits) : Bits := fun i => xor (b i) (c i)

theorem seam_join (b c : Bits) : seam R (joinBits b c) = seam R b * seam R c := by
  have hh : centerMinus * centerMinus = 1 := by
    simpa only [flip_inv] using mul_inv_cancel centerMinus
  funext e
  by_cases h : (e.1 e.2).val = 0
  · cases hb : b e.2 <;> cases hc : c e.2 <;> simp [seam,joinBits,h,hb,hc,hh]
  · simp [seam,h]

def above (k : C(Slice R × Slice R, ℝ)) (rate : ℝ) (w : C(Slice R, ℝ)) :=
  ∀ x, rate * w x ≤ ∫ y, k (x,y) * w y ∂sliceHaar R

theorem smooth_vector {β : ℝ} (hb : 0 ≤ β)
    (v : Space (sliceHaar R))
    (he : transfer β R v = (‖transfer β R‖:ℂ) • v) :
    ∃ w : C(Slice R, ℝ), (∀ x, 0 ≤ w x) ∧
      (∀ᵐ x ∂sliceHaar R, ‖transfer β R‖ * ‖v x‖ ≤ w x) ∧
      above (transferKernel β R) ‖transfer β R‖ w := by
  let μ := sliceHaar R
  let k := transferKernel β R
  have hi : Integrable (fun y => ‖v y‖) μ := ((Lp.memLp v).integrable (by norm_num)).norm
  have hm (x : Slice R) : AEStronglyMeasurable (fun y => k (x,y) * ‖v y‖) μ :=
    (show Continuous (fun y => k (x,y)) by fun_prop).aestronglyMeasurable.mul hi.aestronglyMeasurable
  have hd (x : Slice R) : ∀ᵐ y ∂μ, ‖k (x,y) * ‖v y‖‖ ≤ ‖v y‖ := by
    filter_upwards with y
    rw [norm_mul,Real.norm_eq_abs,abs_of_pos (transferKernel_pos β R _),norm_norm]
    exact mul_le_of_le_one_left (norm_nonneg _) (transferKernel_le_one hb R _)
  let w : C(Slice R, ℝ) := ⟨fun x => ∫ y, k (x,y) * ‖v y‖ ∂μ, by
    apply continuous_of_dominated (bound := fun y => ‖v y‖) hm hd hi
    exact ae_of_all _ fun y => by fun_prop⟩
  have hw (x : Slice R) : 0 ≤ w x :=
    integral_nonneg fun y => mul_nonneg (transferKernel_pos β R (x,y)).le (norm_nonneg _)
  have ha : ∀ᵐ x ∂μ, ‖transfer β R‖ * ‖v x‖ ≤ w x := by
    have hi' := transfer_apply β R v
    rw [he] at hi'
    filter_upwards [hi',Lp.coeFn_smul (‖transfer β R‖:ℂ) v] with x hx hs
    rw [hs,Pi.smul_apply] at hx
    have hu := norm_integral_le_of_norm_le (hi.mono' (hm x) (hd x))
      (ae_of_all μ fun y => (show ‖(k (x,y):ℂ) * v y‖ ≤ k (x,y) * ‖v y‖ by
        rw [norm_mul,Complex.norm_real,Real.norm_eq_abs,abs_of_pos (transferKernel_pos β R _)]))
    change _ = ∫ y, (k (x,y):ℂ) * v y ∂μ at hx
    rw [← hx,norm_smul,Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg (norm_nonneg _)] at hu
    exact hu
  refine ⟨w,hw,ha,fun x => ?_⟩
  change ‖transfer β R‖ * (∫ y, k (x,y) * ‖v y‖ ∂μ) ≤ ∫ y, k (x,y) * w y ∂μ
  rw [← integral_const_mul]
  refine integral_mono_ae ((hi.mono' (hm x) (hd x)).const_mul _)
    (Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)) ?_
  filter_upwards [ha] with y hy
  rw [mul_left_comm]
  exact mul_le_mul_of_nonneg_left hy (transferKernel_pos β R _).le

theorem average_vector {β : ℝ} {a : ℝ} {w : C(Slice R, ℝ)}
    (hw : ∀ x, 0 ≤ w x) (ha : above (transferKernel β R) a w) :
    ∃ u : C(Slice R, ℝ), (∀ x, w x ≤ u x) ∧ (∀ b x, u (seam R b * x) = u x) ∧
      above (transferKernel β R) a u := by
  let μ := sliceHaar R
  let k := transferKernel β R
  let u : C(Slice R, ℝ) := ⟨fun x => ∑ b, w (seam R b * x),by fun_prop⟩
  refine ⟨u,fun x => ?_,fun b x => ?_,fun x => ?_⟩
  · have he : seam R (fun _ => false) = 1 := by funext e; simp [seam]
    exact le_trans (le_of_eq (by rw [he,one_mul] : w x = w (seam R (fun _ => false) * x)))
      (Finset.single_le_sum (f := fun b => w (seam R b * x)) (fun i _ => hw _) (Finset.mem_univ _))
  · have hinv : Function.Involutive (fun c => joinBits c b) := by
      intro c
      funext i
      cases hb : b i <;> cases hc : c i <;> simp [joinBits,hb,hc]
    change ∑ c, w (seam R c * (seam R b * x)) = ∑ c, w (seam R c * x)
    exact Finset.sum_bijective (fun c => joinBits c b) hinv.bijective
      (fun _ => by simp) (fun c _ => by rw [seam_join,mul_assoc])
  · change a * (∑ b, w (seam R b * x)) ≤ ∫ y, k (x,y) * ∑ b, w (seam R b * y) ∂μ
    simp_rw [Finset.mul_sum]
    rw [integral_finsetSum _ fun _ _ =>
      Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)]
    refine Finset.sum_le_sum fun b _ => (ha (seam R b * x)).trans_eq ?_
    change (∫ y, k (seam R b * x,y) * w y ∂μ) = _
    rw [← integral_mul_left_eq_self (μ := μ)
      (fun y => k (seam R b * x,y) * w y) (seam R b)]
    exact integral_congr_ae (ae_of_all _ fun y => by simp only [k,seam_kernel])

#print axioms seam_join
#print axioms smooth_vector
#print axioms average_vector
end
end GapChain.Thermal
