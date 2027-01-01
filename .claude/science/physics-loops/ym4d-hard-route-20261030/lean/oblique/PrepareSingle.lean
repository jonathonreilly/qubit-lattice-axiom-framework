import PrepareFamily

/-! Apply the selection argument to one bounded operator at a time.
Its own norm is finite. This first estimate is not uniform along a
sequence of increasingly localized operators. -/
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

include hE

def triple (B : Op H) : Corners E where
  field v _ := truncate E B v
  compress _ _ _ h _ x := congrArg (fun Q : Op H => Q x) (truncate_nested hE h B).symm

theorem direct (B : Op H) (v : ℝ) : ‖truncate E B v‖ ≤ ‖B‖ := by
  apply ContinuousLinearMap.opNorm_le_bound _ (norm_nonneg _)
  intro x
  rw [truncate_apply]
  exact (shrink hE _ _).trans
    ((B.le_opNorm _).trans (mul_le_mul_of_nonneg_left (shrink hE _ _) (norm_nonneg _)))

theorem triple_bound (B : Op H) (D : ℕ) : PolynomialBound (triple hE B) D := by
  refine ⟨‖B‖,norm_nonneg _,fun v hv => ?_⟩
  have a := R_pos 0
  apply (pi_norm_le_iff_of_nonneg (by positivity)).mpr
  intro i
  exact (direct hE B v).trans (le_mul_of_one_le_right (norm_nonneg _)
    (one_le_pow₀ (le_add_of_nonneg_right (by positivity))))

theorem single_select (B : Op H) (D : ℕ) (p : 0 < strength (triple hE B) D 0) :
    ∃ (u : ℝ) (x : H), 0 < u ∧ InBand E u x ∧
      let y := jet T (spanTime D u) B (count D) 0 x
      SlowAt T y (chosenK D * u * ‖y‖) ∧
      strength (triple hE B) D 0 * weight D 0 u ≤ 8 * ‖y‖ := by
  obtain ⟨u,i,x,w,hu,hx,o,l,m⟩ := select_output hE (triple_bound hE B D) p
  have t : Output T (cuts hE B) D u x w := o
  rw [unique_output hE t (true_output hE hx B)] at l m
  exact ⟨u,x,hu,hx,l,m⟩

theorem single_vacuum (hu : 0 < u) (hp : 0 ≤ V)
    (b : ∀ v, 0 < v → ‖E (low v) (B T.vacuum)‖ ≤ V * weight D 0 v) :
    ‖jet T (spanTime D u) B (count D) 0 T.vacuum‖ ≤ cost D * V * weight D 0 u := by
  have m (v : ℝ) (hv : 0 < v) :
      ‖(cuts hE B).op v T.vacuum‖ ≤ V * weight D 0 v := by
    change ‖truncate E B v T.vacuum‖ ≤ _
    rw [truncate_apply,vacuum_low hE hv]
    exact b v hv
  obtain ⟨z,o,k⟩ := vacuum_output (A:=cuts hE B) hE hu hp m
  have hx : InBand E u T.vacuum := ⟨vacuum_low hE hu,T.norm_vacuum.le⟩
  rw [unique_output hE o (true_output hE hx B)] at k
  exact k

#print axioms direct
#print axioms triple_bound
#print axioms single_select
#print axioms single_vacuum
end StressCharge.Preparation
