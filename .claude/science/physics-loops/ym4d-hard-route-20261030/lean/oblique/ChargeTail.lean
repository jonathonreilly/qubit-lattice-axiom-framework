import ChargeFilter

/-! A sequence of time smears on a fixed low energy input. Only the
last derivative has a decay hypothesis, only the original smear needs
a vanishing low corner. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E)

structure Smears (T : HermitianScalarTheory H) where
  Q : ℕ → ℕ → BddOp H
  order : ℕ
  step : ∀ n j, j < order → Step T (Q n j) (Q n (j+1))
  last : Tendsto (fun n => ‖Q n order‖) atTop (𝓝 0)

variable (F : Smears T)

include hE in
theorem high_tail {a b : ℝ} (hb : 0 ≤ b) (sep : b < a) :
    Tendsto (fun n => ‖cross E a b (F.Q n 0)‖) atTop (𝓝 0) := by
  have h := pow_pos (sub_pos.mpr sep) F.order
  have l := (F.last.const_mul 2).div_const ((a-b)^F.order)
  rw [mul_zero,zero_div] at l
  refine squeeze_zero (fun _ => norm_nonneg _) (fun n => ?_) l
  rw [le_div_iff₀ h,mul_comm]
  exact (filtered hE hb sep _ _ (F.step n)).trans (cross_cost hE _ _ _)

include hE in
theorem both_tails {a b : ℝ} (hb : 0 ≤ b) (sep : b < a)
    (small : ∀ n, ∀ x, E (low b) x = x → E (low a) (F.Q n 0 x) = 0)
    {x : H} (hx : E (low b) x = x) :
    Tendsto (fun n => F.Q n 0 x) atTop (𝓝 0) := by
  rw [tendsto_zero_iff_norm_tendsto_zero]
  have l := (high_tail hE F hb sep).mul_const ‖x‖
  rw [zero_mul] at l
  refine squeeze_zero (fun _ => norm_nonneg _) (fun n => ?_) l
  have k := (cross E a b (F.Q n 0)).le_opNorm x
  have e : cross E a b (F.Q n 0) x = F.Q n 0 x := by
    change F.Q n 0 (E (low b) x) - E (low a) (F.Q n 0 (E (low b) x)) = _
    rw [hx,small n x hx,sub_zero]
  rwa [e] at k

include hE in
theorem vacuum_low {b : ℝ} (hb : 0 < b) : E (low b) T.vacuum = T.vacuum := by
  have alln : ∀ᵐ p ∂diagPos hE.isPVM T.vacuum, ∀ n : ℕ, p ∉ (band (n+1)).1 := by
    apply ae_all_iff.mpr
    intro n
    filter_upwards [(clock_iff hE (1/((n:ℝ)+1)) _).mp (T.rep_vacuum _)]
      with p hp using fun h => phase_ne_one h hp
  have cone := (project_iff hE (FourBorelSet.compl closedFutureConeBorel) T.vacuum).mp
    (by rw [show E (FourBorelSet.compl closedFutureConeBorel) = 0 from hE.supportedOn]; rfl)
  have e : E (low b).compl T.vacuum = 0 := by
    apply (project_iff hE _ _).mpr
    filter_upwards [alln,cone] with p hn hc
    have k : 0 ≤ p 0 - spaceNorm (spacePart p) := not_not.mp hc
    have nonneg : 0 ≤ p 0 := (Real.sqrt_nonneg _).trans (sub_nonneg.mp k)
    obtain ⟨n,hn'⟩ := exists_nat_gt (p 0)
    have m : p 0 ≤ 0 := le_of_not_gt fun a => hn n ⟨a,by linarith⟩
    exact not_not.mpr (show |p 0| ≤ b by rw [abs_of_nonneg nonneg]; exact m.trans hb.le)
  have q := pvmIntegral_linear_comb hE.isPVM facts calcFacts weakFacts 1 1
    (mark_bound (low b)) (mark_bound (low b).compl)
  have s : (fun p => 1 * mark (low b) p + 1 * mark (low b).compl p) =
      fun _ => 1 := by
    ext1 p
    by_cases h : p ∈ (low b).1 <;> simp [mark,FourBorelSet.compl,h]
  rw [s,(pvmIntegralRules_holds hE.isPVM facts calcFacts weakFacts).2.2.2,
    one_smul,one_smul] at q
  unfold mark at q
  rw [pvmIntegral_indicator_one hE.isPVM facts weakFacts,
    pvmIntegral_indicator_one hE.isPVM facts weakFacts] at q
  have z := congrArg (fun A : BddOp H => A T.vacuum) q
  simpa only [ComplexHilbert.idOp,ContinuousLinearMap.id_apply,_root_.add_apply,
    e,add_zero] using z.symm

#print axioms high_tail
#print axioms both_tails
#print axioms vacuum_low
end StressCharge.Wightman
