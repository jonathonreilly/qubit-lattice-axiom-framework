import ArmShell

/-! Apply the original rotation identity to the field with the
larger polynomial envelope. No higher derivative is assumed. -/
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

variable (hc : 0 ≤ C) (rot : Turns T F D C) (env : Envelope F P j V)
  (fit : 2*P+1 ≤ order D)

include hE hc rot env fit
theorem estimate_turn (i : ℕ) :
    F.N (cut j (i+1)) ≤ 2 * cap F P j i (C * radius j i ^ 5) V := by
  have r := radius_pos j i
  have t : 0 ≤ 2 * cap F P j i (C * radius j i ^ 5) V := by
    unfold cap tailCost
    have := sq_nonneg (F.N (cut j i))
    positivity
  apply (pi_norm_le_iff_of_nonneg t).mpr
  intro e
  obtain ⟨M,d,p,h⟩ := rot _ r e
  refine inner_bound _ t fun x y => ?_
  apply le_of_tendsto (((h _ (cut_pos j (i+1)) x y).comp (level_limit j i)).norm)
  filter_upwards with n
  have g := summed hE (by positivity) (M.cost F d p) env fit i n
  simp only [Function.comp_apply,bracket,norm_mul,Complex.norm_I,one_mul]
  refine (norm_sub_le _ _).trans ?_
  rw [norm_star]
  exact (add_le_add (g x y) (g y x)).trans_eq (by ring)

theorem propagate (i : ℕ) :
    R j ^ 5 * F.N (cut j (i+1)) ≤ rotationCost P C * (4^i)^5 *
      ((R j^5 * F.N (cut j i))^2 + (R j^5 * V)^2 / (4^i)^12) := by
  refine (mul_le_mul_of_nonneg_left (estimate_turn hE hc rot env fit i)
    (pow_pos (R_pos j) 5).le).trans ?_
  have a : 1 ≤ Wightman.penalty P := penalty_one P
  have p := mul_le_mul_of_nonneg_right a (show 0 ≤
    2*C*8^5*((4:ℝ)^i)^5*(R j^5 * F.N (cut j i))^2 by positivity)
  unfold Wightman.cap radius tailCost rotationCost Wightman.penalty
  unfold Wightman.penalty at p
  have h := add_le_add_left p
    (2*C*8^5*(4^i)^5*(4*3^(2*P))*((R j^5*V)^2 / (4^i)^12))
  exact le_trans (le_of_eq (by ring)) (h.trans_eq (by ring))

#print axioms estimate_turn
#print axioms propagate
end StressCharge.Preparation.Reserve
