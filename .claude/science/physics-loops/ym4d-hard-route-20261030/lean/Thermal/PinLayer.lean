import Thermal.PinCycle

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
open Kernel Wilson.Periodic
variable {R : Box} {β : ℝ} {n t : ℕ}

def pinSlice (n : ℕ) (R : Box) (i : Fin n) (U : Config (sides n R)) := (layers n R U).1 i

theorem pin_slice_cont (n : ℕ) (R : Box) (i : Fin n) : Continuous (pinSlice n R i) :=
  continuous_pi fun e => continuous_apply (site n R (i,e.1),e.2.succ)

theorem pin_slice_test (n : ℕ) (R : Box) (i : Fin n)
    (P : Site (sides n R) → Prop) (hp : ∀ x, x 0 = i → P x)
    (f : C(Slice R,ℝ)) (hf : ∀ x, 0 < f x) :
    pinTest P (fun U => f (pinSlice n R i U)) := by
  refine ⟨f.continuous.comp (pin_slice_cont ..),fun _ => hf _,?_⟩
  intro V W he
  apply congrArg f
  funext e
  exact he (site n R (i,e.1),e.2.succ) (hp _ rfl)

def pinEnds (t : ℕ) (R : Box) (U : Config (sides (t+t+2) R)) :=
  (pinSlice _ R (pinMid t t) U,pinSlice _ R (Fin.last _) U)

theorem pin_ends_cont (t : ℕ) (R : Box) : Continuous (pinEnds t R) :=
  (pin_slice_cont ..).prodMk (pin_slice_cont ..)

theorem pin_layer (β : ℝ) (t : ℕ) (H : PairFn (Slice R)) :
    (∫ U, density β U * H (pinEnds t R U) ∂haar (sides (t+t+2) R)) =
      ∫ u, pinArc β (t+t) 0 (pinMid t t) H u ∂copies (sliceHaar R) (t+t+2) := by
  let n := t+t+2
  let e := layers n R
  let μ := copies (sliceHaar R) n
  let ν := copies (gaugeHaar R) n
  let F (z : (Fin n → Slice R) × (Fin n → Gauges R)) :=
    density β (e.symm z) * H (pinEnds t R (e.symm z))
  have h := (measurePreserving_layers n R).symm e
  have hc := (ribbon_density_cont β).mul (H.continuous.comp (pin_ends_cont t R))
  have hi : Integrable F (μ.prod ν) := h.integrable_comp_of_integrable (ribbon_int hc)
  rw [← h.integral_comp']
  change (∫ z, F z ∂μ.prod ν) = _
  rw [integral_prod F hi]
  refine integral_congr_ae (ae_of_all _ fun u => ?_)
  let f (i : Fin n) (g : Gauges R) := layerWeight β (u i) (u (finRotate n i)) g
  have point (g : Fin n → Gauges R) :
      F (u,g) = (∏ i, f i (g i)) * H (u (pinMid t t),u (Fin.last _)) := by
    simp only [F,f,e,n,pinEnds,pinSlice,density_eq_layerProduct,MeasurableEquiv.apply_symm_apply]
  simp only [point,integral_mul_const]
  rw [integral_fintype_prod_eq_prod (μ := fun _ : Fin n => gaugeHaar R) f]
  simp only [f,integral_layerWeight,n]
  rw [Fin.prod_univ_castSucc,finRotate_last,spine_reindex]
  rfl

#print axioms pin_slice_cont
#print axioms pin_slice_test
#print axioms pin_ends_cont
#print axioms pin_layer
end
end GapChain.Thermal
