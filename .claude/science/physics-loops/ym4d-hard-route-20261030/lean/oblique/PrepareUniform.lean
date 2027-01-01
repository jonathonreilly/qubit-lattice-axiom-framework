import PrepareWeak
import PrepareTravel

/-! Uniform preparation inequality. A single constant works for every
energy scale, every weak pair and every input of norm at most one.
Only the output needs a time regularity estimate. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Preparation
open StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) {K u : ℝ} {v : H}

theorem reading_from_test (hv : ‖v‖ = 1) (a : RealVec4) (R : Op H)
    (h : ‖R (act T (-a) v)‖ ≤ 1/4) : 3/4 ≤ reading (move T a (1-R)) v := by
  have b : ‖act T a (R (act T (-a) v))‖ ≤ 1/4 := by rw [act_iso]; exact h
  have q := (abs_le.mp ((re_unit hv _).trans b)).2
  rw [reading,move_apply,_root_.sub_apply,one_apply_eq_self,map_sub,← act_add,
    add_neg_cancel,act_zero,inner_sub_right,Complex.sub_re,real_sq,hv]
  linarith

include hE in
theorem finite_obstruction (unique : T.UniqueVacuum) (K : ℝ) :
    ∃ (S : Finset Shift) (δ : ℝ), 0 < δ ∧ (∀ b ∈ S, Tiny b) ∧
      ∀ u : ℝ, 0 < u → ∀ v : H, ‖v‖ = 1 → Pulse.SlowAt T v (K*u) →
        ∀ R : Op H, ‖R‖ ≤ 1 → Local T u (1-R) → Cyclic T u (1-R) →
        Checks T S δ u v R → 1/4 < reading (1-R) T.vacuum := by
  obtain ⟨n,hn⟩ := exists_nat_gt (2097152*(1+K^2))
  have pos : 0 < n := (Nat.cast_pos (α := ℝ)).mp (lt_trans (by positivity) hn)
  obtain ⟨S,δ,hδ,b,p⟩ := test_near (s := cube n) (a := fun i u => -spot u (patch n i))
    (fun i _ => reach_spot hE K (patch n i)) (by norm_num : (0:ℝ) < 1/4)
  refine ⟨S,δ,hδ,b,fun u hu x hx slow R hR loc cy check => ?_⟩
  by_contra! small
  obtain ⟨i,hi,q⟩ := escapes hE unique hx hu slow loc cy small pos hn.le
  exact q.not_ge (reading_from_test hx _ _ (p u hu x hx slow R hR check i hi))

theorem normalize_slow {w : H} (hw : 0 < ‖w‖) (h : Pulse.SlowAt T w (K*u*‖w‖)) :
    ‖((‖w‖:ℂ)⁻¹) • w‖ = 1 ∧ Pulse.SlowAt T (((‖w‖:ℂ)⁻¹) • w) (K*u) := by
  constructor
  · rw [norm_smul,norm_inv,Complex.norm_real,Real.norm_of_nonneg hw.le,inv_mul_cancel₀ hw.ne']
  intro t
  rw [map_smul,← smul_sub,norm_smul,norm_inv,Complex.norm_real,Real.norm_of_nonneg hw.le]
  exact (inv_mul_le_iff₀ hw).mpr ((h t).trans_eq (by ring))

include hE in
theorem uniform (unique : T.UniqueVacuum) (K : ℝ) :
    ∃ C : ℝ, 0 < C ∧ ∀ u : ℝ, 0 < u → ∀ x w z : H, ‖x‖ ≤ 1 →
      WeakPair T u x w z → Pulse.SlowAt T w (K*u*‖w‖) → ‖w‖ ≤ C*‖z‖ := by
  obtain ⟨S,δ,hδ,b,p⟩ := finite_obstruction hE unique K
  refine ⟨4*((S.card:ℝ)+1)/δ,by positivity,fun u hu x w z hx pair slow => ?_⟩
  rcases (norm_nonneg w).eq_or_lt with hw|hw
  · rw [← hw]
    positivity
  obtain ⟨hv,h⟩ := normalize_slow hw slow
  obtain ⟨R,hR,loc,cy,price,c⟩ := weak_detector hu hx pair b (mul_pos hδ hw)
  have m := p u hu _ hv h R hR loc cy (by
    intro a ha
    rw [map_smul,map_smul,norm_smul,norm_inv,Complex.norm_real,Real.norm_of_nonneg hw.le]
    exact (inv_mul_le_iff₀ hw).mpr (by rw [mul_comm]; exact c a ha))
  have l := m.trans_le price
  rw [← mul_div_assoc,lt_div_iff₀ (mul_pos hδ hw)] at l
  rw [div_mul_eq_mul_div,le_div_iff₀ hδ]
  linarith [norm_nonneg z]

#print axioms finite_obstruction
#print axioms normalize_slow
#print axioms uniform
end StressCharge.Preparation
