import WilsonTime

/-!
The reflection preserves the actual periodic Wilson law. Reindexing
the links preserves product Haar by uniqueness. Inversion of just
the temporal links uses compactness of the gauge group.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time
open Fold

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (r : ZMod N)

theorem perm_pres : MeasurePreserving (perm (G := G) r) (base G N) (base G N) := by
  have : Measure.IsHaarMeasure (haar G) := by unfold haar; infer_instance
  have : Measure.IsHaarMeasure (base G N) := by unfold base; infer_instance
  let f : Field G N →* Field G N :=
    ⟨⟨perm r,rfl⟩,fun _ _ => rfl⟩
  have hf : Continuous f := by change Continuous (perm (G := G) r); unfold perm; fun_prop
  exact MonoidHom.measurePreserving hf (fun U => ⟨perm r U,perm_perm r U⟩) rfl

theorem invert_pres : MeasurePreserving (invert (G := G) (N := N)) (base G N) (base G N) := by
  have : Measure.IsHaarMeasure (haar G) := by unfold haar; infer_instance
  have : IsProbabilityMeasure (haar G) := ⟨Measure.haarMeasure_self⟩
  let ν := Measure.pi fun _ : Fin 4 => haar G
  have : IsProbabilityMeasure ν := by unfold ν; infer_instance
  let f := fun (a : Fin 4) (u : G.Carrier) => if a = 2 then u⁻¹ else u
  have hf (a : Fin 4) : MeasurePreserving (f a) (haar G) (haar G) := by
    by_cases e : a = 2
    · subst a
      have : Measure.IsMulRightInvariant (haar G) := by
        constructor
        intro g
        have : IsProbabilityMeasure ((haar G).map (· * g)) :=
          Measure.isProbabilityMeasure_map (measurable_mul_const g).aemeasurable
        exact Measure.isHaarMeasure_eq_of_isProbabilityMeasure _ _
      have : IsProbabilityMeasure ((haar G).map Inv.inv) :=
        Measure.isProbabilityMeasure_map measurable_inv.aemeasurable
      have : Measure.IsHaarMeasure ((haar G).map Inv.inv) :=
        { toIsMulLeftInvariant := (inferInstance : Measure.IsMulLeftInvariant (haar G).inv)
          toIsOpenPosMeasure := continuous_inv.isOpenPosMeasure_map inv_surjective }
      exact ⟨measurable_inv,Measure.isHaarMeasure_eq_of_isProbabilityMeasure ((haar G).map Inv.inv) _⟩
    · simp only [f,e,↓reduceIte]
      exact MeasurePreserving.id _
  have step : MeasurePreserving (fun u a => f a (u a)) ν ν :=
    measurePreserving_pi (fun _ => haar G) (fun _ => haar G) hf
  exact measurePreserving_pi (fun _ : Site N => ν) (fun _ => ν) (fun _ => step)

theorem integral_rev (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)
    (β : ℝ) (f : Field G N → ℝ) :
    (∫ U, f (reflect r U) ∂law G N β) = ∫ U, f U ∂law G N β := by
  have h : MeasurePreserving (reflect (G := G) r) (base G N) (base G N) :=
    invert_pres.comp (perm_pres r)
  let e : Field G N ≃ᵐ Field G N :=
    ⟨⟨reflect r,reflect r,invol r,invol r⟩,h.measurable,h.measurable⟩
  have hp : MeasurePreserving e (base G N) (base G N) := h
  rw [law_int ct,law_int ct,← hp.integral_comp' (fun U => weight β U * f U)]
  simp only [e,MeasurableEquiv.coe_mk,Equiv.coe_fn_mk,weight,action_rev r s cy]

#print axioms perm_pres
#print axioms invert_pres
#print axioms integral_rev
end ObliqueWilson.Time
