import Thermal.RoomSwap

namespace GapChain.Thermal
open MeasureTheory
noncomputable section
open Stage3 YangMills YangMills.Construction TransferOperators
variable {n : spatialAxis → ℕ} {I : Type}

def channelFill (D : I → Prop) [DecidablePred D] (z u : JointSlice n I) : JointSlice n I :=
  fun i => if D i then u i else z i

def channelSwap (D : I → Prop) [DecidablePred D] (p : JointSlice n I × JointSlice n I) :=
  (channelFill D p.1 p.2,channelFill D p.2 p.1)

variable (D : I → Prop) [DecidablePred D]

theorem channel_fill_cont :
    Continuous (fun p : JointSlice n I × JointSlice n I => channelFill D p.1 p.2) := by
  refine continuous_pi fun i => ?_
  unfold channelFill
  split <;> fun_prop

theorem channel_swap_cont :
    Continuous (channelSwap (n := n) D) :=
  (channel_fill_cont D).prodMk ((channel_fill_cont D).comp continuous_swap)

theorem channel_swap_inv (p : JointSlice n I × JointSlice n I) :
    channelSwap D (channelSwap D p) = p := by
  ext1 <;> funext i <;> simp only [channelSwap,channelFill] <;> split <;> rfl

theorem channel_swap_div (p q : JointSlice n I × JointSlice n I) :
    channelSwap D (p⁻¹*q) = (channelSwap D p)⁻¹ * channelSwap D q := by
  ext1 <;> funext i <;>
    simp only [channelSwap,channelFill,Prod.fst_mul,Prod.snd_mul,Prod.fst_inv,Prod.snd_inv,
      Pi.mul_apply,Pi.inv_apply] <;> split <;> rfl

set_option synthInstance.maxSize 1024
set_option maxHeartbeats 1200000
theorem channel_haar [Fintype I] (f : C(JointSlice n I,ℝ)) :
    (∫ z, ∫ u, f (channelFill D z u) ∂jointHaar n I ∂jointHaar n I) =
      ∫ z, f z ∂jointHaar n I := by
  let μ := (jointHaar n I).prod (jointHaar n I)
  have : μ.IsMulLeftInvariant := by unfold μ jointHaar rectGaugeHaar rectHaar; infer_instance
  let F (z : JointSlice n I × JointSlice n I) := f z.1
  have hc : Continuous F := f.continuous.comp continuous_fst
  have aux (T : JointSlice n I × JointSlice n I → JointSlice n I × JointSlice n I)
      (ht : Continuous T) (hi : ∀ z, T (T z) = z)
      (hd : ∀ z w, T (z⁻¹*w) = (T z)⁻¹ * T w) :
      (∫ y, F (T y) ∂μ) = ∫ x, F x⁻¹ ∂μ := by
    let H (x y : JointSlice n I × JointSlice n I) := F (T ((T x)⁻¹*y))
    have hh : Continuous (Function.uncurry H) :=
      hc.comp (ht.comp (((ht.comp continuous_fst).inv).mul continuous_snd))
    have hr (y) : (∫ x, H x y ∂μ) = ∫ x, F x⁻¹ ∂μ := by
      rw [← integral_mul_left_eq_self (μ := μ) (fun x => F x⁻¹) (T y)⁻¹]
      simp only [H,hd,hi,mul_inv_rev,inv_inv]
    have hl (x) : (∫ y, H x y ∂μ) = ∫ y, F (T y) ∂μ :=
      integral_mul_left_eq_self (fun y => F (T y)) _
    have h := integral_integral_swap (μ := μ) (ν := μ) (f := H)
      (hh.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))
    simpa only [hr,hl,integral_const,probReal_univ,one_smul] using h
  have eq := (aux _ (channel_swap_cont D) (channel_swap_inv D) (channel_swap_div D)).trans
    (aux id continuous_id (fun _ => rfl) (fun _ _ => rfl)).symm
  unfold μ at eq
  have hc' : Continuous (fun z => F (channelSwap D z)) := hc.comp (channel_swap_cont D)
  simp only [id_eq] at eq
  rw [integral_prod _ (ribbon_int hc'),
    integral_prod _ (ribbon_int hc)] at eq
  simpa only [F,channelSwap,integral_const,probReal_univ,one_smul] using eq

#print axioms channel_fill_cont
#print axioms channel_swap_cont
#print axioms channel_swap_inv
#print axioms channel_swap_div
#print axioms channel_haar
end
end GapChain.Thermal
