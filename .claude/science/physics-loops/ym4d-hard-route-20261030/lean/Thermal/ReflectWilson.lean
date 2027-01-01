import Thermal.ReflectWeights

namespace GapChain.Thermal
open Wilson Wilson.Periodic Kernel MeasureTheory
noncomputable section

variable {R : Box} {n m : ℕ} {β u : ℝ}

def temporalPatchLoss (s : Fin n → Finset (Edge R)) (U : Config (sides n R)) :=
  ∑ t, ∑ e ∈ s t, (1 - halfTrace (transport U (site n R (t,e.1)) 0 e.2.succ))

theorem temporal_patch_cont (s : Fin n → Finset (Edge R)) : Continuous (temporalPatchLoss s) := by
  unfold temporalPatchLoss
  refine continuous_finsetSum _ (fun t _ => continuous_finsetSum _ (fun e _ => ?_))
  exact continuous_const.sub (continuous_faceTrace
    (site n R (t,e.1),⟨(0,e.2.succ),(Fin.succ_ne_zero e.2).symm⟩))

theorem temporal_patch_exp (s : Fin n → Finset (Edge R)) (c : ℝ) (U : Config (sides n R)) :
    Real.exp (c * temporalPatchLoss s U) =
    ∏ t, patchTilt (s t) c ((layers n R U).1 t,
      gaugeAction R ((layers n R U).1 (finRotate n t),(layers n R U).2 t)) := by
  rw [temporalPatchLoss,Finset.mul_sum,Real.exp_sum]
  refine Finset.prod_congr rfl fun t _ => ?_
  rw [tilt_eval,patch_apply]
  apply congrArg (fun y => Real.exp (c*y))
  refine Finset.sum_congr rfl fun e _ => ?_
  rw [transport,site_time,site_space]
  rfl

def sliceWeights (W : Fin n → C(Slice R,ℝ)) (v : Fin n → Fin n) (U : Config (sides n R)) :=
  pathWeight W v ((layers n R U).1)

theorem slice_weights_cont (W : Fin n → C(Slice R,ℝ)) (v : Fin n → Fin n) :
    Continuous (sliceWeights W v) := by
  apply (pathWeight W v).continuous.comp (f := fun U => (layers n R U).1)
  refine continuous_pi fun i => continuous_pi fun e => ?_
  exact continuous_apply (site n R (i,e.1),e.2.succ)

theorem temporal_patch_mean (s : Fin n → Finset (Edge R)) (β u : ℝ)
    (W : Fin n → C(Slice R,ℝ)) (v : Fin n → Fin n) :
    u^(2 * ∑ i, (s i).card) *
      (∫ U, density β U * Real.exp (((1-u)*β) * temporalPatchLoss s U) *
        sliceWeights W v U ∂haar (sides n R)) =
    weightedRing (sliceHaar R) (markedBond β u) W s v := by
  let c := (1-u)*β
  let e := layers n R
  let μ := copies (sliceHaar R) n
  let ν := copies (gaugeHaar R) n
  let w (U : Config (sides n R)) :=
    density β U * Real.exp (c * temporalPatchLoss s U) * sliceWeights W v U
  have hc : Continuous w :=
    ((Continuous.rexp (continuous_const.mul (continuous_action _))).mul
      (Continuous.rexp (continuous_const.mul (temporal_patch_cont s)))).mul (slice_weights_cont W v)
  let F (z : (Fin n → Slice R) × (Fin n → Gauges R)) := w (e.symm z)
  have h := (measurePreserving_layers n R).symm e
  have hi : Integrable F (μ.prod ν) := h.integrable_comp_of_integrable
    (hc.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))
  change _ * (∫ U, w U ∂haar (sides n R)) = _
  rw [← h.integral_comp' w]
  change _ * (∫ z, F z ∂μ.prod ν) = _
  rw [integral_prod F hi,← integral_const_mul]
  refine integral_congr_ae (ae_of_all _ fun x => ?_)
  let f (i : Fin n) (g : Gauges R) := layerWeight β (x i) (x (finRotate n i)) g *
    patchTilt (s i) c (x i,gaugeAction R (x (finRotate n i),g))
  have hf (g : Fin n → Gauges R) : F (x,g) = (∏ i, f i (g i)) * pathWeight W v x := by
    simp only [F,w,density_eq_layerProduct,temporal_patch_exp,sliceWeights,e,MeasurableEquiv.apply_symm_apply,
      f,Finset.prod_mul_distrib]
  have hint : (∫ g, F (x,g) ∂ν) = (∏ i, ∫ g, f i g ∂gaugeHaar R) * pathWeight W v x := by
    simp only [hf,integral_mul_const]
    apply congrArg (· * pathWeight W v x)
    exact integral_fintype_prod_eq_prod (μ := fun _ : Fin n => gaugeHaar R) f
  dsimp only
  rw [hint,← mul_assoc,Finset.mul_sum,← Finset.prod_pow_eq_pow_sum,← Finset.prod_mul_distrib]
  apply congrArg (· * pathWeight W v x)
  refine Finset.prod_congr rfl fun i _ => ?_
  simp only [f,patch_weight,markedBond,normLayer,map_smul,ContinuousMap.smul_apply,smul_eq_mul,c]

theorem remove_temporal (s : CircleIndex m → Finset (Edge R)) (W : CircleIndex m → C(Slice R,ℝ))
    (hb : 0 < β) (hu : 0 < u) (h1 : u ≤ 1) :
    ∃ v : CircleIndex m → CircleIndex m,
      u^(2 * ∑ i, (s i).card) *
        (∫ U, density β U * Real.exp (((1-u)*β) * temporalPatchLoss s U) *
          sliceWeights W id U ∂haar (sides (m+1+(m+1)) R)) ≤
        ∫ U, density β U * sliceWeights W v U ∂haar (sides (m+1+(m+1)) R) := by
  let K := markedBond (R := R) β u
  have hp (p) := (markedBond_order (R := R) hb hu h1 p).1
  have hle (p) : InCone (K ∅ - K p) := by
    unfold K
    rw [markedBond_empty]
    exact (markedBond_order hb hu h1 p).2
  obtain ⟨v,h⟩ := weighted_domination (sliceHaar R) K W ∅ Finset.card
    (fun _ => Finset.card_eq_zero) hp hle s id
  refine ⟨v,?_⟩
  unfold K at h
  rw [← temporal_patch_mean,← temporal_patch_mean] at h
  simpa [temporalPatchLoss] using h

#print axioms temporal_patch_cont
#print axioms temporal_patch_exp
#print axioms temporal_patch_mean
#print axioms slice_weights_cont
#print axioms remove_temporal
end
end GapChain.Thermal
