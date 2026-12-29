import WilsonPredict

/-!
Use a change of the links followed by a gauge transformation.
If both are supported beyond a prescribed layer the prediction
there is fixed, even though incoming links of the support can
have origins on that layer.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Fold
variable {G : GaugeModel} {N : ℕ}

def Cyclic (G : GaugeModel) := ∀ a b, G.normalizedRealTrace (a*b) = G.normalizedRealTrace (b*a)

theorem su_cyclic (r : ℕ) (hr : 2 ≤ r) : Cyclic (specialUnitary r hr) := by
  change ∀ a b : Matrix.specialUnitaryGroup (Fin r) ℂ, ((a * b).val.trace.re / (r:ℝ)) = ((b * a).val.trace.re / (r:ℝ))
  intro a b
  change ((a.val * b.val).trace.re / (r:ℝ)) = ((b.val * a.val).trace.re / (r:ℝ))
  rw [Matrix.trace_mul_comm]

def gauge (h : Site N → G.Carrier) (U : Field G N) : Field G N :=
  fun x a => h x * U x a * (h (x+Pi.single a 1))⁻¹

def vary (R : Field G N) (h : Site N → G.Carrier) (U : Field G N) :=
  gauge h (fun x a => R x a * U x a)

theorem gauge_face (cy : Cyclic G) (h : Site N → G.Carrier)
    (U : Field G N) (p : Face N) : energy G (gauge h U) p = energy G U p := by
  obtain ⟨⟨x,a,b⟩,hab⟩ := p
  let P := U x a * U (x+Pi.single a 1) b * (U (x+Pi.single b 1) a)⁻¹ * (U x b)⁻¹
  have e : gauge h U x a * gauge h U (x+Pi.single a 1) b *
      (gauge h U (x+Pi.single b 1) a)⁻¹ * (gauge h U x b)⁻¹ = h x * (P * (h x)⁻¹) := by
    unfold gauge P
    rw [add_right_comm x (Pi.single a 1) (Pi.single b 1)]
    group
  dsimp only [energy]
  rw [e,cy,mul_assoc,inv_mul_cancel,mul_one]

variable (R : Field G N) (h : Site N → G.Carrier)

theorem vary_cont : Continuous (vary R h) := by
  unfold vary gauge
  fun_prop

variable [NeZero N] [SecondCountableTopology G.Carrier]

omit [NeZero N] [SecondCountableTopology G.Carrier] in
private theorem right (t : G.Carrier) : MeasurePreserving (· * t) (haar G) (haar G) := by
  have : IsProbabilityMeasure (haar G) := ⟨Measure.haarMeasure_self⟩
  have m := measurable_mul_const t
  have : IsProbabilityMeasure ((haar G).map (· * t)) :=
    Measure.isProbabilityMeasure_map m.aemeasurable
  have : Measure.IsHaarMeasure (haar G) := by unfold haar; infer_instance
  exact ⟨m,Measure.isHaarMeasure_eq_of_isProbabilityMeasure _ _⟩

theorem vary_int (f : Field G N → ℝ) :
    (∫ U, f (vary R h U) ∂base G N) = ∫ U, f U ∂base G N := by
  let ν := Measure.pi fun _ : Fin 4 => haar G
  have : IsProbabilityMeasure (haar G) := ⟨Measure.haarMeasure_self⟩
  have : IsProbabilityMeasure ν := by unfold ν; infer_instance
  let g := fun (x : Site N) (a : Fin 4) (t : G.Carrier) =>
    h x * (R x a * t) * (h (x+Pi.single a 1))⁻¹
  have step (x : Site N) (a : Fin 4) : MeasurePreserving (g x a) (haar G) (haar G) := by
    unfold g
    have left (u : G.Carrier) : MeasurePreserving (u * ·) (haar G) (haar G) := by
      unfold haar
      exact measurePreserving_mul_left _ _
    exact (right (G := G) _).comp ((left _).comp (left _))
  have atSite (x : Site N) :
      MeasurePreserving (fun t a => g x a (t a)) ν ν :=
    measurePreserving_pi (fun _ => haar G) (fun _ => haar G) (step x)
  have a : MeasurePreserving (vary R h) (base G N) (base G N) :=
    measurePreserving_pi (fun _ => ν) (fun _ => ν) atSite
  let undo : Field G N → Field G N :=
    fun V x j => (R x j)⁻¹ * ((h x)⁻¹ * V x j * h (x+Pi.single j 1))
  have l : Function.LeftInverse undo (vary R h) := by
    intro U
    funext x j
    unfold undo vary gauge
    group
  have r : Function.RightInverse undo (vary R h) := by
    intro U
    funext x j
    unfold undo vary gauge
    group
  have b : Continuous undo := by unfold undo; fun_prop
  let e : Field G N ≃ᵐ Field G N := ⟨⟨vary R h,undo,l,r⟩,a.measurable,b.measurable⟩
  have p : MeasurePreserving e (base G N) (base G N) := a
  exact p.integral_comp' f

theorem vary_fixed (d : Depth N) {r : ℕ} (hr : 2 < r) (ct : Continuous G.normalizedRealTrace)
    (cy : Cyclic G) (β : ℝ) (off : ∀ y, d.r y ≤ r → h y = 1)
    (same : ∀ y, d.r y = r → ∀ j, R y j = 1) (U : Field G N) :
    predict d β r (vary R h U) = predict d β r U := by
  have first : predict d β r (vary R h U) = predict d β r (gauge h U) := by
    apply predict_layer d ct β hr
    intro y hy
    funext j
    simp only [vary,gauge,same y hy j,one_mul]
  have eq (V : Field G N) : sew d (tailMask r) (gauge h U) V = gauge h (sew d (tailMask r) U V) := by
    funext y j
    by_cases e : r ≤ d.r y
    · simp [sew,tailMask,gauge,e]
    have s := d.near y j
    simp [sew,tailMask,gauge,e,off y (by omega),off (y+Pi.single j 1) (by omega)]
  have a (V : Field G N) : weight β (gauge h V) = weight β V := by
    simp only [weight,action,gauge_face cy]
  have b (V : Field G N) : mark G 0 (gauge h V) = mark G 0 V := by
    apply local_mark d
    intro y _ hy
    funext j
    have u := d.origin
    have s := d.near y j
    simp [gauge,off y (by omega),off (y+Pi.single j 1) (by omega)]
  rw [first]
  simp only [predict,marginal,eq,a,b]

#print axioms su_cyclic
#print axioms gauge_face
#print axioms vary_int
#print axioms vary_fixed
end ObliqueWilson.Fold
