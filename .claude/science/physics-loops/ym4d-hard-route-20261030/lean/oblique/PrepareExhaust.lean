import PrepareCompression
import PrepareAverages

/-! Remove the output cutoff in a weak limit. A norm estimate
uniform in the approximation index allows density on the test side. -/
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

variable {f : ℕ → H}

include hE in
theorem remove_cut (b : ∀ n, ‖f n‖ ≤ V)
    (h : ∀ v, u ≤ v → WeakLimit (fun n => E (low v) (f n)) (E (low v) w)) :
    WeakLimit f w := by
  intro y
  apply Metric.tendsto_nhds.mpr
  intro ε he
  have e : 0 < ε/2 := by positivity
  have a := ((tendsto_const_nhds (x:=y)).sub (cutoff_limit hE y)).norm.mul_const (V+‖w‖)
  rw [sub_self,norm_zero,zero_mul] at a
  obtain ⟨v,hv,k⟩ := ((eventually_ge_atTop u).and (a.eventually (gt_mem_nhds e))).exists
  have z (x : H) : ⟪E (low v) y,x⟫_ℂ = ⟪y,E (low v) x⟫_ℂ := by
    have q := isAdjointOp_adjointOp (E (low v)) y x
    rwa [(hE.isPVM.isProj _).adjoint_self] at q
  filter_upwards [Metric.tendsto_nhds.mp (h v hv y) (ε/2) e] with n hn
  rw [dist_eq_norm,← inner_sub_right]
  have l : ⟪y,f n-w⟫_ℂ = ⟪y-E (low v) y,f n-w⟫_ℂ +
      (⟪y,E (low v) (f n)⟫_ℂ - ⟪y,E (low v) w⟫_ℂ) := by
    rw [inner_sub_left,z,map_sub,inner_sub_right y,inner_sub_right y]
    abel
  rw [dist_eq_norm] at hn
  rw [l]
  have m := (norm_inner_le_norm (𝕜:=ℂ) (y-E (low v) y) (f n-w)).trans
    (mul_le_mul_of_nonneg_left ((norm_sub_le _ _).trans
      (add_le_add (b n) le_rfl)) (norm_nonneg _))
  exact (norm_add_le _ _).trans_lt ((add_lt_add (m.trans_lt k) hn).trans_eq (add_halves _))

variable {A : ℕ → Op H} {G : Layer E}
  (b : ∀ n, Grows (cuts hE (A n)) D 0 V)
  (lim : ∀ v, 0 < v → MatrixLimit (fun n => truncate E (A n) v) (G.op v))

include b lim in
theorem weak_output (hu : 0 < u) (hp : 0 ≤ V) (hx : InBand E u x)
    (out : Output T G D u x w) :
    WeakLimit (fun n => jet T (spanTime D u) (A n) (count D) 0 x) w := by
  refine remove_cut hE (u:=u) (V:=cost D * V * weight D 0 u) ?_ ?_
  · intro n
    obtain ⟨z,t,bz⟩ := norm_output hE hu hx hp (b n)
    rw [unique_output hE (true_output hE hx (A n) (D:=D)) t]
    exact bz
  intro v hv
  have h := hu.trans_le hv
  have j := (lim v h).jet_limit T (span_pos hu D) (fun n => b n v h) (count D) x
  have m (n : ℕ) := true_output hE hx (A n) (D:=D) v hv
  simp_rw [m,out v hv]
  exact j

#print axioms remove_cut
#print axioms weak_output
end StressCharge.Preparation
