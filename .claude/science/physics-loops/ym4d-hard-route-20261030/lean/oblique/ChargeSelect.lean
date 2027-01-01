import ChargeRetainBand

/-! Find a pulse with substantial norm and bounded output energy
relative to that norm. The component, vector and frequency may depend
on j. The relative bound is uniform. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman.Pulse

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) {F : Corners E} {A : Layer E}
  {u V : ℝ} {x : H} {j D : ℕ}

def PolynomialBound (F : Corners E) (D : ℕ) := (bounds F D 0).Nonempty

omit [CompleteSpace H] in
theorem all_scales (p : PolynomialBound F D) (j : ℕ) :
    strength F D j ∈ bounds F D j := by
  obtain ⟨V,hV,h⟩ := p
  apply least
  refine ⟨V,hV,fun v hv => (h v hv).trans ?_⟩
  apply mul_le_mul_of_nonneg_left _ hV
  rw [show R 0 = 1 by rfl,one_mul]
  exact pow_le_pow_left₀ (by positivity)
    (add_le_add_right (le_mul_of_one_le_left hv.le (R_ge_one j)) _) _

omit [CompleteSpace H] in
theorem select_scale (z : 0 < strength F D j) :
    ∃ u, 0 < u ∧ strength F D j * weight D j u < 2 * F.N u := by
  by_contra! h
  have b : strength F D j / 2 ∈ bounds F D j :=
    ⟨by positivity,fun v hv => by have a := h v hv; unfold weight at a; linarith⟩
  have q : strength F D j ≤ strength F D j / 2 := csInf_le ⟨0,fun _ l => l.1⟩ b
  linarith

include hE in
theorem select_input (hu : 0 < u) (z : 0 < F.N u) :
    ∃ (i : Fin 3) (x : H), InBand E u x ∧ F.N u / 2 < ‖F.field u i x‖ := by
  have q : ∃ i, F.N u / 2 < ‖F.field u i‖ := by
    by_contra! h
    have k : F.N u ≤ F.N u / 2 := (pi_norm_le_iff_of_nonneg (by positivity)).mpr h
    linarith
  obtain ⟨i,m⟩ := q
  obtain ⟨y,hy,t⟩ := (F.field u i).exists_lt_apply_of_lt_opNorm m
  refine ⟨i,E (low u) y,⟨nested hE le_rfl _, (shrink hE _ _).trans hy.le⟩,?_⟩
  have e := F.compress u u hu le_rfl i (E (low u) y)
  rw [nested hE le_rfl,← F.compress u u hu le_rfl i y] at e
  rwa [e]

def chosenK (D : ℕ) : ℝ := 8 * cost D

include hE in
theorem select_output (p : PolynomialBound F D) (z : 0 < strength F D j) :
    ∃ (u : ℝ) (i : Fin 3) (x w : H), 0 < u ∧ InBand E u x ∧
      Output T (component F i) D u x w ∧
      SlowAt T w (chosenK D * u * ‖w‖) ∧ strength F D j * weight D j u ≤ 8 * ‖w‖ := by
  obtain ⟨u,hu,l⟩ := select_scale z
  have hp := weight_pos hu j D
  obtain ⟨i,x,hx,d⟩ := select_input hE hu
    (show 0 < F.N u by linarith [mul_pos z hp])
  have q : Grows (component F i) D j (strength F D j) :=
    fun v hv => (norm_le_pi_norm (F.field v) i).trans ((all_scales p j).2 v hv)
  obtain ⟨w,o,m⟩ := slow_output hE hu hx z.le q
  have r : strength F D j * weight D j u ≤ 8 * ‖w‖ := by
    have b := shrink hE (low u) w
    rw [o _ le_rfl] at b
    have g := near_field hE hu hx F i D
    rw [norm_sub_rev] at g
    have a := norm_le_norm_sub_add (F.field u i x) (atCut T (component F i) D u x u)
    have c := d.trans_le (a.trans (add_le_add g b))
    linarith only [l,c,norm_nonneg w]
  refine ⟨u,i,x,w,hu,hx,o,fun t => (m t).trans ?_,r⟩
  apply mul_le_mul_of_nonneg_right _ (norm_nonneg _)
  unfold chosenK
  linarith only [mul_le_mul_of_nonneg_left r (mul_pos (cost_pos D) hu).le]

#print axioms all_scales
#print axioms select_scale
#print axioms select_input
#print axioms select_output
end StressCharge.Wightman.Pulse
