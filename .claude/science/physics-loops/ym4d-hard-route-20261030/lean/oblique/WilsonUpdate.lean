import WilsonLocal

/-!
Replace the four outgoing links of one site by an independent Haar
draw. The acceptance rule is reversible for the actual Wilson density.
-/
noncomputable section
open Finset YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Local
open Fold
variable {N : ℕ} [NeZero N] {G : GaugeModel} (i : Site N)

def swapSite (P : Field G N × Field G N) := (put i P.1 P.2, put i P.2 P.1)

omit [NeZero N] in
theorem put_cont : Continuous (Function.uncurry (put (G := G) i)) := by
  apply continuous_pi
  intro j
  by_cases e : j = i <;> simp only [Function.uncurry,put,e,↓reduceIte] <;> fun_prop

omit [NeZero N] in
theorem swap_inv : Function.Involutive (swapSite (G := G) i) := by
  rintro ⟨U,V⟩
  apply Prod.ext <;> funext j <;> by_cases h : j = i <;> simp [swapSite,put,h]

theorem swap_int (F : Field G N × Field G N → ℝ) :
    (∫ p, F (swapSite i p) ∂(base G N).prod (base G N)) =
      ∫ p, F p ∂(base G N).prod (base G N) := by
  have : IsProbabilityMeasure (haar G) := ⟨Measure.haarMeasure_self⟩
  let E := Fin 4 → G.Carrier
  let ν : Measure E := Measure.pi fun _ : Fin 4 => haar G
  have : IsProbabilityMeasure ν := by unfold ν; infer_instance
  let f := fun j : Site N => if j = i then Prod.swap else (id : E × E → E × E)
  have hp (j : Site N) : MeasurePreserving (f j) (ν.prod ν) (ν.prod ν) := by
    unfold f
    split
    · exact Measure.measurePreserving_swap
    · exact MeasurePreserving.id _
  have hp' := measurePreserving_pi (fun _ => ν.prod ν) (fun _ => ν.prod ν) hp
  let e := MeasurableEquiv.arrowProdEquivProdArrow E E (Site N)
  have he := measurePreserving_arrowProdEquivProdArrow E E (Site N) (fun _ => ν) (fun _ => ν)
  have h : MeasurePreserving (swapSite i) ((base G N).prod (base G N)) ((base G N).prod (base G N)) := by
    have eq : swapSite (G := G) i = e ∘ (fun v j => f j (v j)) ∘ e.symm := by
      funext p
      apply Prod.ext <;> funext j
      · change put i p.1 p.2 j = (f j (p.1 j,p.2 j)).1
        by_cases b : j = i <;> simp [put,f,b]
      · change put i p.2 p.1 j = (f j (p.1 j,p.2 j)).2
        by_cases b : j = i <;> simp [put,f,b]
    rw [eq]
    exact he.comp (hp'.comp (MeasurePreserving.symm e he))
  let a : (Field G N × Field G N) ≃ᵐ (Field G N × Field G N) :=
    ⟨⟨swapSite i,swapSite i,swap_inv i,swap_inv i⟩,h.measurable,h.measurable⟩
  have ha : MeasurePreserving a ((base G N).prod (base G N)) ((base G N).prod (base G N)) := h
  exact ha.integral_comp' F

variable (β : ℝ)

def accept (U V : Field G N) := Real.exp (β * delta i U V / 2 - 80*|β|)
def addMove (f : Field G N → ℝ) (U V : Field G N) := accept i β U V * (f (put i U V) - f U)
def update (f : Field G N → ℝ) (U : Field G N) := f U + ∫ V, addMove i β f U V ∂base G N

theorem balance (U V : Field G N) :
    weight β U * accept i β U V =
    weight β (put i U V) * accept i β (put i U V) (put i V U) := by
  have e : put i (put i U V) (put i V U) = U := congrArg Prod.fst (swap_inv i (U,V))
  unfold weight accept delta
  rw [e,← Real.exp_add,← Real.exp_add]
  congr 1
  ring

variable (ct : Continuous G.normalizedRealTrace) {f g : Field G N → ℝ}

include ct in
theorem add_cont (hf : Continuous f) : Continuous (Function.uncurry (addMove i β f)) := by
  have ha : Continuous (action G (N := N)) := continuous_finsetSum _ fun p _ => face_cont G ct p
  have c := put_cont (G := G) i
  exact (Real.continuous_exp.comp
    ((continuous_const.mul ((ha.comp continuous_fst).sub (ha.comp c))).div_const _ |>.sub
      continuous_const)).mul ((hf.comp c).sub (hf.comp continuous_fst))

variable [SecondCountableTopology G.Carrier]
include ct

theorem update_cont (hf : Continuous f) : Continuous (update i β f) := by
  have h := continuous_parametric_integral_of_continuous (μ := base G N)
    (f := addMove i β f) (add_cont i β ct hf) isCompact_univ
  unfold update
  exact hf.add (by simpa only [Measure.restrict_univ] using h)

theorem preserve (hf : Continuous f) (hg : Continuous g)
    (off : ∀ U V, g (put i U V) = g U) :
    (∫ U, update i β f U * g U ∂law G N β) = ∫ U, f U * g U ∂law G N β := by
  let F := fun p : Field G N × Field G N => weight β p.1 * (addMove i β f p.1 p.2 * g p.1)
  have c : Continuous F := ((weight_cont ct β).comp continuous_fst).mul
    ((add_cont i β ct hf).mul (hg.comp continuous_fst))
  have s : (fun p => F (swapSite i p)) = fun p => -F p := by
    funext ⟨U,V⟩
    have e : put i (put i U V) (put i V U) = U := congrArg Prod.fst (swap_inv i (U,V))
    simp only [F,swapSite,off,addMove,e]
    linear_combination ((f (put i U V) - f U) * g U) * balance i β U V
  have z : (∫ p, F p ∂(base G N).prod (base G N)) = 0 := by
    have a := swap_int i F
    rw [s,integral_neg] at a
    linarith only [a]
  rw [integral_prod F (c.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))] at z
  simp only [F,integral_const_mul,integral_mul_const] at z
  rw [law_int ct,law_int ct]
  congr 1
  have h : Continuous (fun U => ∫ V, addMove i β f U V ∂base G N) := by
    have a := continuous_parametric_integral_of_continuous (μ := base G N)
      (f := addMove i β f) (add_cont i β ct hf) isCompact_univ
    simpa only [Measure.restrict_univ] using a
  have h₁ : Integrable (fun U => weight β U * (f U * g U)) (base G N) :=
    ((weight_cont ct β).mul (hf.mul hg)).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  have h₂ : Integrable (fun U => weight β U * ((∫ V, addMove i β f U V ∂base G N) * g U)) (base G N) :=
    ((weight_cont ct β).mul (h.mul hg)).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  simp only [update,add_mul,mul_add]
  rw [integral_add h₁ h₂,z,add_zero]

#print axioms swap_int
#print axioms balance
#print axioms preserve
end ObliqueWilson.Local
