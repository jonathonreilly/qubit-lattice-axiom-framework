import Thermal.RibbonCancel

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides}

def roomFill (E : Finset (Link N)) (U V : Config N) : Config N :=
  fun e => if e ∈ E then V e else U e

def roomSwap (E : Finset (Link N)) (z : Config N × Config N) :=
  (roomFill E z.1 z.2,roomFill E z.2 z.1)

theorem roomFill_cont (E : Finset (Link N)) :
    Continuous (fun z : Config N × Config N => roomFill E z.1 z.2) := by
  refine continuous_pi fun e => ?_
  simp only [roomFill]
  split <;> fun_prop

theorem roomSwap_cont (E : Finset (Link N)) : Continuous (roomSwap E) :=
  (roomFill_cont E).prodMk ((roomFill_cont E).comp continuous_swap)

theorem roomSwap_inv (E : Finset (Link N)) (z : Config N × Config N) :
    roomSwap E (roomSwap E z) = z := by
  ext1 <;> funext e <;> simp only [roomSwap,roomFill] <;> split <;> rfl

theorem roomSwap_div (E : Finset (Link N)) (z w : Config N × Config N) :
    roomSwap E (z⁻¹ * w) = (roomSwap E z)⁻¹ * roomSwap E w := by
  ext1 <;> funext e <;>
    simp only [roomSwap,roomFill,Prod.fst_mul,Prod.snd_mul,Prod.fst_inv,Prod.snd_inv,
      Pi.mul_apply,Pi.inv_apply] <;> split <;> rfl

theorem roomSwap_integral (E : Finset (Link N)) {F : Config N × Config N → ℝ}
    (hc : Continuous F) :
    (∫ z, F (roomSwap E z) ∂twinHaar N) = ∫ z, F z ∂twinHaar N := by
  let μ := twinHaar N
  have : μ.IsMulLeftInvariant := by unfold μ twinHaar; infer_instance
  have aux (T : Config N × Config N → Config N × Config N)
      (ht : Continuous T) (hi : ∀ z, T (T z) = z)
      (hd : ∀ z w, T (z⁻¹*w) = (T z)⁻¹ * T w) :
      (∫ y, F (T y) ∂μ) = ∫ x, F x⁻¹ ∂μ := by
    let H (x y : Config N × Config N) := F (T ((T x)⁻¹*y))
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
  exact (aux _ (roomSwap_cont E) (roomSwap_inv E) (roomSwap_div E)).trans
    (aux id continuous_id (fun _ => rfl) (fun _ _ => rfl)).symm

#print axioms roomFill_cont
#print axioms roomSwap_cont
#print axioms roomSwap_inv
#print axioms roomSwap_div
#print axioms roomSwap_integral
end
end GapChain.Thermal
