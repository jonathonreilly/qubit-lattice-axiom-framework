import Thermal.RibbonProduct

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides}

def refit (E : Finset (Site N)) (U V : Config N) : Config N :=
  fun e => if e.2 = 1 ∧ e.1 ∈ E then V e else U e

def exchange (E : Finset (Site N)) (z : Config N × Config N) :=
  (refit E z.1 z.2,refit E z.2 z.1)

theorem refit_cont (E : Finset (Site N)) :
    Continuous (fun z : Config N × Config N => refit E z.1 z.2) := by
  refine continuous_pi fun e => ?_
  simp only [refit]
  split <;> fun_prop

theorem exchange_cont (E : Finset (Site N)) : Continuous (exchange E) :=
  (refit_cont E).prodMk ((refit_cont E).comp continuous_swap)

theorem exchange_inv (E : Finset (Site N)) (z : Config N × Config N) :
    exchange E (exchange E z) = z := by
  ext1 <;> funext e <;> simp only [exchange,refit] <;> split <;> rfl

theorem exchange_div (E : Finset (Site N)) (z w : Config N × Config N) :
    exchange E (z⁻¹ * w) = (exchange E z)⁻¹ * exchange E w := by
  ext1 <;> funext e <;>
    simp only [exchange,refit,Prod.fst_mul,Prod.snd_mul,Prod.fst_inv,Prod.snd_inv,
      Pi.mul_apply,Pi.inv_apply] <;> split <;> rfl

abbrev twinHaar (N : Sides) := (haar N).prod (haar N)

theorem exchange_integral (E : Finset (Site N)) {F : Config N × Config N → ℝ}
    (hc : Continuous F) :
    (∫ z, F (exchange E z) ∂twinHaar N) = ∫ z, F z ∂twinHaar N := by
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
  exact (aux _ (exchange_cont E) (exchange_inv E) (exchange_div E)).trans
    (aux id continuous_id (fun _ => rfl) (fun _ _ => rfl)).symm

#print axioms refit_cont
#print axioms exchange_cont
#print axioms exchange_inv
#print axioms exchange_div
#print axioms exchange_integral
end
end GapChain.Thermal
