import WilsonExchange

/-!
Integrate all links off a chosen family of layers. The reference
measure here is exactly the product measure used by Wilson.law.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Fold

variable {G : GaugeModel} {N : ℕ} (d : Depth N) (K : ℕ → Bool)

/-- The retained origins take their links from U, the others from V. -/
def sew (U V : Field G N) : Field G N :=
  fun x => if K (d.r x) then U x else V x

def exchange (P : Field G N × Field G N) := (sew d K P.1 P.2, sew d K P.2 P.1)

theorem sew_cont : Continuous (Function.uncurry (sew (G := G) d K)) := by
  apply continuous_pi
  intro x
  cases h : K (d.r x) <;> simp only [Function.uncurry,sew,h,Bool.false_eq_true,↓reduceIte] <;>
    fun_prop

theorem exchange_inv : Function.Involutive (exchange (G := G) d K) := by
  rintro ⟨U,V⟩
  apply Prod.ext <;> funext x <;> cases h : K (d.r x) <;> simp [exchange,sew,h]

variable [NeZero N]

theorem exchange_pres : MeasurePreserving (exchange d K)
    ((base G N).prod (base G N)) ((base G N).prod (base G N)) := by
  have : IsProbabilityMeasure (haar G) := ⟨Measure.haarMeasure_self⟩
  let E := Fin 4 → G.Carrier
  let ν : Measure E := Measure.pi fun _ : Fin 4 => haar G
  have : IsProbabilityMeasure ν := by unfold ν; infer_instance
  let f := fun (x : Site N) => if K (d.r x) then (id : E × E → E × E) else Prod.swap
  have hp (x : Site N) : MeasurePreserving (f x) (ν.prod ν) (ν.prod ν) := by
    unfold f
    split
    · exact MeasurePreserving.id _
    · exact Measure.measurePreserving_swap
  have hp' := measurePreserving_pi (fun _ => ν.prod ν) (fun _ => ν.prod ν) hp
  let e := MeasurableEquiv.arrowProdEquivProdArrow E E (Site N)
  have he := measurePreserving_arrowProdEquivProdArrow E E (Site N) (fun _ => ν) (fun _ => ν)
  have eq : exchange (G := G) d K = e ∘ (fun v x => f x (v x)) ∘ e.symm := by
    funext p
    apply Prod.ext <;> funext x
    · change sew d K p.1 p.2 x = (f x (p.1 x,p.2 x)).1
      cases h : K (d.r x) <;> simp [sew,f,h]
    · change sew d K p.2 p.1 x = (f x (p.1 x,p.2 x)).2
      cases h : K (d.r x) <;> simp [sew,f,h]
  rw [eq]
  exact he.comp (hp'.comp (MeasurePreserving.symm e he))

theorem exchange_int (f : Field G N × Field G N → ℝ) :
    (∫ p, f (exchange d K p) ∂(base G N).prod (base G N)) =
    ∫ p, f p ∂(base G N).prod (base G N) := by
  have h := exchange_pres (G := G) d K
  let e : (Field G N × Field G N) ≃ᵐ (Field G N × Field G N) :=
    ⟨⟨exchange d K, exchange d K, exchange_inv d K, exchange_inv d K⟩, h.measurable, h.measurable⟩
  have hp : MeasurePreserving e ((base G N).prod (base G N)) ((base G N).prod (base G N)) := h
  exact hp.integral_comp' f

def marginal (w : Field G N → ℝ) (U : Field G N) :=
  ∫ V, w (sew d K U V) ∂base G N

variable [SecondCountableTopology G.Carrier]
  {w : Field G N → ℝ}

theorem marginal_cont (hw : Continuous w) : Continuous (marginal d K w) := by
  have h := continuous_parametric_integral_of_continuous (μ := base G N)
    (f := fun U V => w (sew d K U V)) (hw.comp (sew_cont d K)) isCompact_univ
  unfold marginal
  simpa only [Measure.restrict_univ] using h

theorem marginal_pos (hw : Continuous w) (hp : ∀ U, 0 < w U) (U : Field G N) :
    0 < marginal d K w U := by
  have h : Continuous (fun V => w (sew d K U V)) :=
    hw.comp ((sew_cont d K).comp (continuous_const.prodMk continuous_id))
  apply (integral_pos_iff_support_of_nonneg (fun V => (hp _).le)
    (h.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))).mpr
  rw [show Function.support (fun V => w (sew d K U V)) = Set.univ from
    Set.eq_univ_of_forall (fun V => (hp _).ne'),measure_univ]
  exact zero_lt_one

def Kept (f : Field G N → ℝ) := ∀ U V, f (sew d K U V) = f U

omit [SecondCountableTopology G.Carrier] in
theorem marginal_kept (w : Field G N → ℝ) : Kept d K (marginal d K w) := by
  intro U V
  have h (W : Field G N) : sew d K (sew d K U V) W = sew d K U W := by
    funext x
    cases b : K (d.r x) <;> simp [sew,b]
  simp only [marginal,h]

theorem marginal_int (hw : Continuous w) {f : Field G N → ℝ}
    (hf : Continuous f) (hk : Kept d K f) :
    (∫ U, marginal d K w U * f U ∂base G N) = ∫ U, w U * f U ∂base G N := by
  let g := fun P : Field G N × Field G N => w (sew d K P.1 P.2) * f P.1
  have cg : Continuous g := (hw.comp (sew_cont d K)).mul (hf.comp continuous_fst)
  calc
    _ = ∫ p, g p ∂(base G N).prod (base G N) := by
      rw [integral_prod g (cg.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))]
      simp only [g,marginal,integral_mul_const]
    _ = ∫ p, w p.1 * f p.1 ∂(base G N).prod (base G N) := by
      rw [← exchange_int d K (fun p => w p.1 * f p.1)]
      unfold Kept at hk
      simp only [g,exchange,hk]
    _ = _ := by simpa using
      (integral_fun_fst (μ := base G N) (ν := base G N) (fun U => w U * f U))

#print axioms exchange_pres
#print axioms marginal_int
end ObliqueWilson.Fold
