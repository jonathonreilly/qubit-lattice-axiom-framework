import ArmTailColumn

/-! Choose an almost maximizing input energy on the tail
starting at a. Portions of the fields below a need no smallness. -/
noncomputable section
open Filter Topology MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Preparation.Reserve
open StressCharge.Wightman
local notation "cut" => StressCharge.band

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) {F : Corners E} {D P j : ℕ} {C V : ℝ}

open StressCharge.Wightman.Pulse
variable {a b c : ℝ}

variable (ha : 0 < a) (p : PolynomialBound F D)

omit [CompleteSpace H] in
theorem all_components (p : PolynomialBound F D) (i : Fin 3) :
    ∃ W, 0 ≤ W ∧ Grows (component F i) D 0 W := by
  obtain ⟨W,hW,w⟩ := p
  exact ⟨W,hW,fun v hv => (norm_le_pi_norm (F.field v) i).trans (w v hv)⟩

omit [CompleteSpace H] in
theorem tail_max (ha : 0 < a) (p : PolynomialBound F D) (live : 0 < F.N a) :
    ∃ V : ℝ, 0 < V ∧ (∀ v, a ≤ v → F.N v ≤ V * weight D 0 v) ∧
      ∃ u, a ≤ u ∧ V * weight D 0 u < 2 * F.N u := by
  let B := {V : ℝ | 0 ≤ V ∧ ∀ v, a ≤ v → F.N v ≤ V * weight D 0 v}
  have m : B.Nonempty := by
    obtain ⟨W,hW,w⟩ := p
    exact ⟨W,hW,fun v hv => w _ (ha.trans_le hv)⟩
  have z : 0 ≤ sInf B := le_csInf m fun _ h => h.1
  have h (v : ℝ) (hv : a ≤ v) : F.N v ≤ sInf B * weight D 0 v := by
    have r := weight_pos (ha.trans_le hv) 0 D
    rw [← div_le_iff₀ r]
    exact le_csInf m fun _ t => (div_le_iff₀ r).mpr (t.2 v hv)
  have t := pos_of_mul_pos_left (live.trans_le (h a le_rfl)) (weight_pos ha 0 D).le
  refine ⟨sInf B,t,h,?_⟩
  by_contra! b
  have d : sInf B/2 ∈ B := ⟨by positivity,fun u hu => by linarith only [b u hu]⟩
  have w := csInf_le (show BddBelow B from ⟨0,fun _ v => v.1⟩) d
  linarith only [t,w]

include hE p ha in
theorem tail_output (live : 0 < F.N a) :
    ∃ (u : ℝ) (i : Fin 3) (x w : H), a ≤ u ∧ InBand E u x ∧
      Output T (component F i) D u x w ∧
      SlowAt T w (chosenK D * u * ‖w‖) ∧
      F.N a * weight D 0 u ≤ 8 * ‖w‖ * weight D 0 a := by
  obtain ⟨V,hV,env,u,b,l⟩ := tail_max ha p live
  have hu := ha.trans_le b
  have hp := weight_pos hu 0 D
  obtain ⟨i,x,hx,d⟩ := select_input hE hu
    (show 0 < F.N u by linarith only [l,mul_pos hV hp])
  obtain ⟨W,e⟩ := all_components p i
  obtain ⟨w,o,m⟩ := slow_high hE hu hx hV.le (j:=0)
    (fun v hv => (norm_le_pi_norm (F.field v) i).trans (env v (b.trans hv))) e
  have r : V * weight D 0 u ≤ 8 * ‖w‖ := by
    have s := shrink hE (low u) w
    rw [o _ le_rfl] at s
    have g := near_field hE hu hx F i D
    rw [norm_sub_rev] at g
    have y := norm_le_norm_sub_add (F.field u i x) (atCut T (component F i) D u x u)
    have z := d.trans_le (y.trans (add_le_add g s))
    linarith only [l,z,norm_nonneg w]
  refine ⟨u,i,x,w,b,hx,o,fun t => (m t).trans ?_,?_⟩
  · apply mul_le_mul_of_nonneg_right _ (norm_nonneg _)
    unfold chosenK
    linarith only [mul_le_mul_of_nonneg_left r (mul_pos (cost_pos D) hu).le]
  apply (mul_le_mul_of_nonneg_right (env _ le_rfl) hp.le).trans
  rw [mul_right_comm]
  exact mul_le_mul_of_nonneg_right r (weight_pos ha 0 D).le

#print axioms all_components
#print axioms tail_max
#print axioms tail_output
end StressCharge.Preparation.Reserve
