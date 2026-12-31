import ChargeTransfer

/-! Project only after differentiating the time commutator. No
smoothness of an energy eigenbasis is used. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E)

def reject (E : FourBorelSet → BddOp H) (a : ℝ) : BddOp H :=
  ContinuousLinearMap.id ℂ H - E (low a)

def cross (E : FourBorelSet → BddOp H) (a b : ℝ) (Q : BddOp H) : BddOp H :=
  (reject E a).comp (Q.comp (E (low b)))

include hE in
theorem commute (B : FourBorelSet) (t : ℝ) (x : H) :
    tick T t (E B x) = E B (tick T t x) := by
  have k := (pvmIntegralRules_holds hE.isPVM facts calcFacts weakFacts).1
  have r := k _ _ (wave_bound t) (mark_bound B)
  have s := k _ _ (mark_bound B) (wave_bound t)
  simp only [mul_comm (wave t _)] at r
  have z := r.symm.trans s
  unfold mark at z
  rw [pvmIntegral_indicator_one hE.isPVM facts weakFacts B] at z
  rw [tick,← time_integral hE,← time_integral hE]
  exact congrArg (fun A : BddOp H => A x) z

include hE in
theorem cross_step {Q D : BddOp H} (a b : ℝ) (d : Step T Q D) :
    Step T (cross E a b Q) (cross E a b D) := by
  intro x
  have e : (fun t => tick T t (cross E a b Q x) - cross E a b Q (tick T t x)) =
      fun t => reject E a (tick T t (Q (E (low b) x)) - Q (tick T t (E (low b) x))) := by
    ext1 t
    simp only [cross,ContinuousLinearMap.comp_apply,map_sub,reject,_root_.sub_apply,
      ContinuousLinearMap.id_apply,commute hE]
  rw [e]
  exact (reject E a).restrictScalars ℝ |>.hasFDerivAt |>.comp_hasDerivAt 0 (d _)

include hE in
theorem cross_cost (a b : ℝ) (Q : BddOp H) :
    ‖cross E a b Q‖ ≤ 2 * ‖Q‖ := by
  apply ContinuousLinearMap.opNorm_le_bound _ (by positivity)
  intro x
  let y := Q (E (low b) x)
  have l : ‖y‖ ≤ ‖Q‖ * ‖x‖ := (Q.le_opNorm _).trans
    (mul_le_mul_of_nonneg_left (shrink hE _ x) (norm_nonneg _))
  change ‖y - E (low a) y‖ ≤ _
  linarith only [l,shrink hE (low a) y,norm_sub_le y (E (low a) y)]

include hE in
theorem filtered {a b : ℝ} (hb : 0 ≤ b) (sep : b < a) (Q : ℕ → BddOp H)
    (k : ℕ) (d : ∀ j, j < k → Step T (Q j) (Q (j+1))) :
    (a-b)^k * ‖cross E a b (Q 0)‖ ≤ ‖cross E a b (Q k)‖ := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [pow_succ',mul_assoc]
    refine (mul_le_mul_of_nonneg_left (ih fun j h => d j (by omega)) (sub_nonneg.mpr sep.le)).trans ?_
    apply separated hE hb sep (cross_step hE a b (d k (by omega)))
    · intro x
      simp only [cross,ContinuousLinearMap.comp_apply,
        subproject hE (Set.Subset.refl (low b).1)]
    · intro x
      simp only [cross,reject,ContinuousLinearMap.comp_apply,_root_.sub_apply,
        ContinuousLinearMap.id_apply,map_sub,subproject hE (Set.Subset.refl (low a).1),sub_self]

#print axioms commute
#print axioms cross_step
#print axioms cross_cost
#print axioms filtered
end StressCharge.Wightman
