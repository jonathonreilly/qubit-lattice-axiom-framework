import PrepareLift

/-! The high-energy alternative can use the compressed operator
itself. This matters for differences with two different localization
radii, where using the full norm can lose uniformity. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Preparation
open StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
open StressCharge.Wightman.Pulse
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) {F : Corners E}
  {u V r : ℝ} {D : ℕ} {x w : H} {B : Op H}

def Near (T : HermitianScalarTheory H) (B : Op H) (u : ℝ) (D : ℕ) :=
  ∀ x : H, WeakPair T u x (jet T (spanTime D u) B (count D) 0 x)
      (jet T (spanTime D u) B (count D) 0 T.vacuum)

theorem near_sub (N : VacuumNet T) (hu : 0 < u) {B A : Op H} (b : Herm B) (a : Herm A)
    (l : B ∈ N.ball (1/(2*u))) (r : A ∈ N.ball (1/(2*u))) (D : ℕ) :
    Near T (B-A) u D := by
  intro x
  let Q := jet T (spanTime D u) (B-A) (count D) 0
  have h : Herm (B-A) := by
    intro x y
    rw [_root_.sub_apply,_root_.sub_apply,inner_sub_left,inner_sub_right,b,a]
  have e : ContinuousLinearMap.adjoint Q = Q := by
    ext y
    apply ext_inner_left ℂ
    intro z
    rw [ContinuousLinearMap.adjoint_inner_right]
    exact jet_herm T (span_pos hu D) h _ _ _
  have q (v : RealVec4) (hv : ∀ j, |v j| ≤ 1/(4*u)) :
      Inside (N.room hu) (move T v Q) := by
    apply jet_inside _ (span_pos hu D)
    rw [show (count D : ℝ) * spanTime D u = 1/(16*u) by
      have := count_pos D
      unfold spanTime
      field_simp]
    intro t ht C c
    rw [move,mul_sub,sub_mul]
    exact (N.inside hu l v hv t ht C c).sub_left (N.inside hu r v hv t ht C c)
  have p := bounded_pair (N.room hu) Q q x
  rw [e] at p
  exact p

include hE in
theorem at_selected (hu : 0 < u) (B : Op H)
    (p : 0 < strength (triple hE B) D 0)
    (l : strength (triple hE B) D 0 * weight D 0 u < 2 * (triple hE B).N u) :
    ∃ (x : H), ‖x‖ ≤ 1 ∧
      let y := jet T (spanTime D u) B (count D) 0 x
      SlowAt T y (chosenK D * u * ‖y‖) ∧
      strength (triple hE B) D 0 * weight D 0 u ≤ 8 * ‖y‖ := by
  let F := triple hE B
  let S := strength F D 0
  have a := weight_pos hu 0 D
  obtain ⟨i,x,hx,d⟩ := select_input hE hu
    (show 0 < F.N u by exact lt_of_mul_lt_mul_left (by linarith [mul_pos p a] :
       (2:ℝ)*0 < 2*(triple hE B).N u) (by norm_num))
  have q : Grows (cuts hE B) D 0 S :=
    fun v hv => (norm_le_pi_norm (F.field v) i).trans
      ((all_scales (triple_bound hE B D) 0).2 v hv)
  obtain ⟨w,o,m⟩ := slow_output hE hu hx p.le q
  have r : S * weight D 0 u ≤ 8 * ‖w‖ := by
    have b := shrink hE (low u) w
    rw [o _ le_rfl] at b
    have g := near_field hE hu hx F i D
    rw [norm_sub_rev] at g
    have z := norm_le_norm_sub_add (F.field u i x) (atCut T (component F i) D u x u)
    have c := d.trans_le (z.trans (add_le_add g b))
    change S * weight D 0 u < 2 * F.N u at l
    linarith only [c,l,norm_nonneg w]
  rw [unique_output hE o (true_output hE hx B)] at r m
  refine ⟨x,hx.2,fun t => (m t).trans ?_,r⟩
  apply mul_le_mul_of_nonneg_right _ (norm_nonneg _)
  unfold chosenK
  change 8 * cost D * u * _ ≥ cost D * S * weight D 0 u * u
  linarith only [mul_le_mul_of_nonneg_left r (mul_pos (cost_pos D) hu).le]

#print axioms near_sub
#print axioms at_selected
end StressCharge.Preparation
