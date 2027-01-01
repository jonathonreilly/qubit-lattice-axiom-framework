import ChargeApprox
import ChargeOrders

/-! First regularize the inputs separately. Then take the limits
on each closed half before using the real locality identity. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

open StressCharge.Annulus
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E)

variable {x y : H} {z : ℂ} {s b a M t : ℝ}
open HilbertToolkit

theorem reflect_south : Set.MapsTo (fun z : ℂ => -z) south north := by
  intro z h
  have k : -z ∈ wide := by
    change ‖-z‖ ∈ Set.Ioo _ _
    rw [norm_neg]
    exact h.1
  exact ⟨k,by change 0 ≤ (-z).im; rw [Complex.neg_im]; exact neg_nonneg.mpr h.2⟩

include hE in
theorem moving_mask (hs : 0 ≤ s) (hb : 0 ≤ b) {f : ℂ → H} (h : DifferentiableOn ℂ f south) :
    DifferentiableOn ℂ (fun z => masked E b s z (f z)) south := by
  intro z hz
  apply move_deriv hz (masked_deriv hE hs hb) _ (h z hz) (C := (1+b)*Real.exp (9*s*b))
  intro w hw y
  rw [masked,masked_formula]
  have d := south_control hs hb
  exact kernel_bound hE (dressed_bdd d hw) d.positive
    (Eventually.of_forall (dressed_bound d hw))

include hE in
theorem bottom_half (hs : 0 < s) (hb : 0 ≤ b) (Q : BddOp H) (x y : H) :
    Half (bottom E b s Q x y) south := by
  let C := (1+b)*Real.exp (9*s*b)
  refine by_cutoff hE (F := bottom E b s Q x) (x := y)
    (C := ‖x‖ * (C * ‖adjointOp Q‖)) ?_ ?_
  · intro w hw
    have d : DifferentiableOn ℂ (fun z => tube E s (-z) w) south :=
      (domain_deriv hE hs.le hw).comp (differentiableOn_id.neg) reflect_south
    have e := (adjointOp Q).differentiable.comp_differentiableOn d
    exact (innerSL ℂ x).differentiable.comp_differentiableOn (moving_mask hE hs.le hb e)
  · intro w z hz
    have c := south_control hs.le hb
    have a := tube_norm hE hs.le (show 0 ≤ (-z).im by rw [Complex.neg_im]; exact neg_nonneg.mpr hz.2)
      (y-w)
    have e := ((adjointOp Q).le_opNorm _).trans (mul_le_mul_of_nonneg_left a (norm_nonneg _))
    have m : ∀ v, ‖masked E b s z v‖ ≤ C * ‖v‖ := by
      intro v
      rw [masked,masked_formula]
      exact kernel_bound hE (dressed_bdd c hz) c.positive
        (Eventually.of_forall (dressed_bound c hz))
    rw [bottom,bottom,← inner_sub_right,← map_sub,← map_sub,← map_sub]
    have l := (m _).trans (mul_le_mul_of_nonneg_left e c.positive)
    exact (norm_inner_le_norm _ _).trans ((mul_le_mul_of_nonneg_left l
      (norm_nonneg x)).trans_eq (by ring))

include hE in
theorem top_half (hs : 0 < s) (b : ℝ) (A : BddOp H) (x y : H) :
    Half (topOrder E b s A x y) north := by
  refine by_cutoff hE (F := topOrder E b s A x) (x := y) (C := ‖x‖ * ‖A‖) ?_ ?_
  · intro w hw
    have d := A.differentiable.comp_differentiableOn (domain_deriv hE hs.le hw)
    have e := (E (low b)).differentiable.comp_differentiableOn d
    have r := (tube E s Complex.I).differentiable.comp_differentiableOn e
    exact (innerSL ℂ x).differentiable.comp_differentiableOn r
  · intro w z hz
    rw [topOrder,topOrder,← inner_sub_right,← map_sub,← map_sub,← map_sub,← map_sub]
    have a := tube_norm hE hs.le (show 0 ≤ z.im from hz.2) (y-w)
    have e := (A.le_opNorm _).trans (mul_le_mul_of_nonneg_left a (norm_nonneg _))
    have l := (tube_norm hE hs.le (by simp : 0 ≤ Complex.I.im) _).trans
      ((shrink hE (low b) _).trans e)
    exact (norm_inner_le_norm _ _).trans ((mul_le_mul_of_nonneg_left l
      (norm_nonneg x)).trans_eq (by ring))

#print axioms moving_mask
#print axioms bottom_half
#print axioms top_half
end StressCharge.Wightman
