import PrepareMinimum

/-! Heat as the square of a linear image. Convexity only enters
through a norm bound for two vectors. -/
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


def damp (E : FourBorelSet → BddOp H) (t : ℝ) :=
  pvmIntegral E (hyper (t/2) Complex.I)

theorem damp_sq {t : ℝ} (ht : 0 < t) (x : H) : ‖damp E t x‖^2 = heat hE x t := by
  have b := hyper_bdd (show 0 ≤ t/2 by positivity) (show 0 ≤ Complex.I.im by simp)
  rw [damp,norm_pvmIntegral_apply_sq hE.isPVM facts calcFacts weakFacts b,heat]
  apply integral_congr_ae
  filter_upwards with p
  rw [(at_i _ _).1,Complex.norm_real,kernel,Real.norm_of_nonneg (Real.exp_pos _).le,
    sq,← Real.exp_add,kernel]
  ring_nf

variable {t : ℝ}

theorem heat_bisect (ht : 0 < t) {y : H}
    (a : heat hE x t ≤ V) (b : heat hE y t ≤ V) : heat hE (bisect x y) t ≤ V := by
  rw [← damp_sq hE ht] at a b ⊢
  rw [bisect,map_smul,map_add]
  have := mid_identity (damp E t x) (damp E t y)
  unfold bisect at this
  linarith only [a,b,this,sq_nonneg ‖damp E t x - damp E t y‖]

include hE in
theorem low_cauchy {f : ℕ → H} (ht : 0 < t)
    (h : CauchySeq (fun n => damp E t (f n))) (v : ℝ) :
    CauchySeq (fun n => E (low v) (f n)) := by
  apply Metric.cauchySeq_iff.mpr
  intro ε he
  obtain ⟨K,k⟩ := Metric.cauchySeq_iff.mp h (Real.sqrt (ε^2 / Real.exp (t*v))) (by positivity)
  refine ⟨K,fun n hn m hm => ?_⟩
  have e := k n hn m hm
  rw [dist_eq_norm,← map_sub] at e
  have g := pow_lt_pow_left₀ e (norm_nonneg _) (by decide : 2 ≠ 0)
  rw [Real.sq_sqrt (by positivity),damp_sq hE ht,lt_div_iff₀ (Real.exp_pos _),mul_comm] at g
  rw [dist_eq_norm,← map_sub,← sq_lt_sq₀ (norm_nonneg _) he.le]
  exact (fixed_heat hE ht _ v).trans_lt g

#print axioms damp_sq
#print axioms heat_bisect
#print axioms low_cauchy
end StressCharge.Preparation
