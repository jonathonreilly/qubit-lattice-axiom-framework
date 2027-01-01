import Thermal.MarkedCycle

namespace GapChain.Thermal
open Wilson Wilson.Periodic Kernel MeasureTheory
noncomputable section

variable {R : Box}

theorem layer_last {X : Type*} [MeasurableSpace X] (μ : Measure X) [IsProbabilityMeasure μ]
    {n : ℕ} (v : Fin (n+1) → X → ℝ) (w : X → ℝ) :
    (∫ g, (∏ i, v i (g i)) * w (g (Fin.last n)) ∂copies μ (n+1)) =
    (∏ i : Fin n, ∫ h, v i.castSucc h ∂μ) * ∫ h, v (Fin.last n) h * w h ∂μ := by
  let f (i : Fin (n+1)) (x : X) := if i = Fin.last n then v i x * w x else v i x
  have ht (i : Fin n) (x : X) : f i.castSucc x = v i.castSucc x :=
    if_neg (Fin.castSucc_ne_last i)
  have hh (x : X) : f (Fin.last n) x = v (Fin.last n) x * w x := if_pos rfl
  have h := integral_fintype_prod_eq_prod (μ := fun _ : Fin (n+1) => μ) f
  simp only [Fin.prod_univ_castSucc,ht,hh,mul_assoc] at h ⊢
  exact h

theorem layer_mark (β : ℝ) (n : ℕ) (w : Config (sides (n+2) R) → ℝ)
    (hw : Continuous w) (W : Slice R → Slice R → Gauges R → ℝ) (q : PairFn (Slice R))
    (he : ∀ U, w U = W ((layers (n+2) R U).1 (Fin.last _)) ((layers (n+2) R U).1 0)
      ((layers (n+2) R U).2 (Fin.last _)))
    (hq : ∀ x y, (∫ g, layerWeight β x y g * W x y g ∂gaugeHaar R) = q (x,y)) :
    (∫ U, density β U * w U ∂haar (sides (n+2) R)) = markedCycle β R n q := by
  let e := layers (n+2) R
  let μ := copies (sliceHaar R) (n+2)
  let ν := copies (gaugeHaar R) (n+2)
  let F (z : (Fin (n+2) → Slice R) × (Fin (n+2) → Gauges R)) :=
    density β (e.symm z) * w (e.symm z)
  have h := (measurePreserving_layers (n+2) R).symm e
  have hc : Continuous (fun U => density β U * w U) :=
    (Continuous.rexp (continuous_const.mul (continuous_action _))).mul hw
  have hi : Integrable F (μ.prod ν) := h.integrable_comp_of_integrable
    (hc.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))
  rw [← h.integral_comp' (fun U => density β U * w U)]
  change (∫ z, F z ∂μ.prod ν) = _
  rw [integral_prod F hi]
  refine integral_congr_ae (ae_of_all _ fun u => ?_)
  let f (i : Fin (n+2)) (g : Gauges R) := layerWeight β (u i) (u (finRotate (n+2) i)) g
  have point (g : Fin (n+2) → Gauges R) :
      F (u,g) = (∏ i, f i (g i)) * W (u (Fin.last _)) (u 0) (g (Fin.last _)) := by
    simp only [F,f,e,density_eq_layerProduct,he,MeasurableEquiv.apply_symm_apply]
  simp only [point]
  unfold ν
  rw [layer_last _ f (W (u (Fin.last _)) (u 0))]
  simp only [f,integral_layerWeight,finRotate_last,hq]
  rw [spine_reindex]
  rfl

#print axioms layer_last
#print axioms layer_mark
end
end GapChain.Thermal
