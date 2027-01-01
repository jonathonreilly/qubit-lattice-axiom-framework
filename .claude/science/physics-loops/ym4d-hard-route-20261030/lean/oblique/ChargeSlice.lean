import ChargePulse

/-! Vector increments on dyadic cutoffs after applying the pulse.
Compatibility is needed only on the input band. -/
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

def atCut (T : HermitianScalarTheory H) (A : Layer E) (D : ℕ) (u : ℝ)
    (x : H) (v : ℝ) :=
  jet T (spanTime D u) (A.op v) (count D) 0 x

def InBand (E : FourBorelSet → BddOp H) (u : ℝ) (x : H) : Prop :=
  E (low u) x = x ∧ ‖x‖ ≤ 1

def Grows (A : Layer E) (D j : ℕ) (V : ℝ) : Prop :=
  ∀ v, 0 < v → ‖A.op v‖ ≤ V * weight D j v

variable (hu : 0 < u) (hx : InBand E u x)
  (hp : 0 ≤ V) (h : Grows A D j V)

include hE hx in
theorem match_cut (A : Layer E) (D : ℕ) {v w : ℝ} (hv : 0 < v)
    (hv' : u ≤ v) (hw : v ≤ w) :
    E (low v) (atCut T A D u x w) = atCut T A D u x v :=
  (coherent_jet hE A _ _ hv hw (by rw [← hx.1,nested hE hv'])).symm

include hE hu hx in
theorem same_cut (A : Layer E) (D : ℕ) (n : ℕ) :
    E (low (height u n)) (atCut T A D u x (height u n)) =
      atCut T A D u x (height u n) :=
  match_cut hE hx _ _ (hu.trans (height_gt hu n)) (height_gt hu n).le le_rfl

include hu hx hp h in
theorem first_cut (T : HermitianScalarTheory H) :
    ‖atCut T A D u x (height u 0)‖ ≤ 2^D * V * weight D j u := by
  refine (ContinuousLinearMap.le_opNorm _ _).trans ?_
  apply (mul_le_of_le_one_right (norm_nonneg _) hx.2).trans
  apply (norm_smoothed T (span_pos hu D) _ _).trans
  apply (h _ (hu.trans (height_gt hu 0))).trans
  exact (mul_le_mul_of_nonneg_left (start hu j D) hp).trans_eq (by ring)

include hE hu hx hp h in
theorem change_cut (n : ℕ) :
    ‖atCut T A D u x (height u (n+1)) - atCut T A D u x (height u n)‖ ≤
      price D * V * weight D j u / (R n)^2 := by
  have g := height_gt hu n
  have d := height_le hu n
  have p := hu.trans g
  have l := span_pos hu D
  let B := A.op (height u (n+1))
  let Q := jet T (spanTime D u) B (count D) 0
  have e : atCut T A D u x (height u (n+1)) - atCut T A D u x (height u n) =
      cross E (height u n) u Q x := by
    rw [← match_cut hE hx A D p g.le d]
    change Q x - E (low (height u n)) (Q x) =
      Q (E (low u) x) - E (low (height u n)) (Q (E (low u) x))
    rw [hx.1]
  rw [e]
  refine (ContinuousLinearMap.le_opNorm _ _).trans
    ((mul_le_of_le_one_right (norm_nonneg _) hx.2).trans ?_)
  apply (smoothed_cross hE B hu.le g l (count D)).trans
  have := sub_pos.mpr g
  apply (mul_le_mul_of_nonneg_left (h _ (p.trans_le d)) (by positivity)).trans
  convert mul_le_mul_of_nonneg_left (factor hu n j D) hp using 1 <;> ring

#print axioms match_cut
#print axioms first_cut
#print axioms change_cut
end StressCharge.Wightman.Pulse
