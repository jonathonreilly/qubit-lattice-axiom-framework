import PrepareSplit

/-! Uniform selection with separate estimates on small and large
energies. No relation between the two localization radii is needed. -/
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

include hE in
theorem lift_corners (unique : T.UniqueVacuum) (D : ℕ) :
    ∃ C : ℝ, 0 < C ∧ ∀ (V : ℝ), 0 ≤ V → ∀ B : Op H,
      (∀ u, 0 < u → Near T B u D ∨ ‖truncate E B u‖ ≤ V * weight D 0 u) →
      (∀ v, 0 < v → ‖E (low v) (B T.vacuum)‖ ≤ V * weight D 0 v) →
      ∀ v, 0 < v → ‖truncate E B v‖ ≤ C * V * weight D 0 v := by
  obtain ⟨C,hC,k⟩ := uniform hE unique (chosenK D)
  have c := cost_pos D
  refine ⟨8 * (1 + C * cost D),by positivity,?_⟩
  intro V hv B a b v p
  let F := triple hE B
  have r := weight_pos p 0 D
  suffices strength F D 0 ≤ 8 * (1 + C * cost D) * V by
    have t : ‖truncate E B v‖ ≤ F.N v := norm_le_pi_norm (F.field v) (0:Fin 3)
    exact t.trans (((all_scales (triple_bound hE B D) 0).2 v p).trans
      (mul_le_mul_of_nonneg_right this r.le))
  by_cases pos : 0 < strength F D 0
  · obtain ⟨u,hu,l⟩ := select_scale pos
    have w := weight_pos hu 0 D
    apply le_of_mul_le_mul_right _ w
    rcases a u hu with loc|price
    · obtain ⟨x,hx,slow,t⟩ := at_selected hE hu B pos l
      apply t.trans
      have g := (k u hu x _ _ hx (loc x) slow).trans
        (mul_le_mul_of_nonneg_left (single_vacuum hE hu hv b) hC.le)
      linarith only [g,mul_nonneg hv w.le]
    · have q : F.N u ≤ V * weight D 0 u :=
        (pi_norm_le_iff_of_nonneg (mul_nonneg hv w.le)).mpr (fun _ => price)
      linarith only [l,q,mul_nonneg hv w.le,mul_nonneg (mul_nonneg hC.le c.le) (mul_nonneg hv w.le)]
  exact (not_lt.mp pos).trans (by positivity)

theorem weight_step (D : ℕ) (v : ℝ) :
    weight (D+1) 0 v = (1+v) * weight D 0 v := by
  simp only [weight,R,pow_zero,one_mul,pow_succ']

omit [CompleteSpace H] in
theorem high_gain {M s v : ℝ} (hs : 0 < s) (hv : s ≤ v) (a : 0 ≤ V)
    (p : M ≤ V * s) (b : ‖truncate E B v‖ ≤ M * weight D 0 v) :
    ‖truncate E B v‖ ≤ V * weight (D+1) 0 v := by
  rw [weight_step,← mul_assoc]
  exact b.trans (mul_le_mul_of_nonneg_right
    (p.trans (mul_le_mul_of_nonneg_left (by linarith) a))
    (weight_pos (hs.trans_le hv) 0 D).le)

#print axioms lift_corners
#print axioms high_gain
end StressCharge.Preparation
