import ChargeSupport

/-! Zero-energy vectors are vacuum vectors when the vacuum is unique.
Only the forward cone and the actual translation representation enter. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E)

theorem vertex {p : RealVec4} (h : p ∈ closedFutureCone) (h0 : p 0 ≤ 0) :
    p = 0 := by
  have t : spaceNorm (spacePart p) ≤ p 0 := sub_nonneg.mp h
  have k : 0 ≤ spaceNorm (spacePart p) := Real.sqrt_nonneg _
  have e : p 0 = 0 := le_antisymm h0 (k.trans t)
  have s : ∑ j : Fin 3, spacePart p j ^ 2 = 0 :=
    (Real.sqrt_eq_zero (by positivity)).mp (le_antisymm (t.trans h0) k)
  funext i
  cases i using Fin.cases with
  | zero => exact e
  | succ j =>
    exact sq_eq_zero_iff.mp ((Finset.sum_eq_zero_iff_of_nonneg
      (fun _ _ => sq_nonneg _)).mp s j (Finset.mem_univ _))

include hE in
theorem at_vertex {x : H} (hx : ∀ t : ℝ, tick T t x = x) :
    ∀ᵐ p ∂diagPos hE.isPVM x, p = 0 := by
  have alln : ∀ᵐ p ∂diagPos hE.isPVM x, ∀ n : ℕ, p ∉ (band (n+1)).1 := by
    apply ae_all_iff.mpr
    intro n
    filter_upwards [(clock_iff hE (1/((n:ℝ)+1)) _).mp (hx _)]
      with p hp using fun h => phase_ne_one h hp
  have cone := (project_iff hE (FourBorelSet.compl closedFutureConeBorel) x).mp
    (by rw [show E (FourBorelSet.compl closedFutureConeBorel) = 0 from hE.supportedOn]; rfl)
  filter_upwards [alln,cone] with p hn hc
  obtain ⟨n,hn'⟩ := exists_nat_gt (p 0)
  exact vertex (not_not.mp hc) (le_of_not_gt fun a => hn n ⟨a,by linarith⟩)

theorem phase_real (a p : RealVec4) :
    minkowskiPhase a p = Complex.exp
      (↑(a 0*p 0 - (a 1*p 1 + a 2*p 2 + a 3*p 3)) * Complex.I) := by
  simp [minkowskiPhase,minkowskiForm,spaceBilin,spacePart,toComplex,Fin.sum_univ_three,
    mul_comm Complex.I]

include hE in
theorem fixed_all {x : H} (hx : ∀ t : ℝ, tick T t x = x) (a : RealVec4) :
    T.rep (pureTranslation a) x = x := by
  have u : IsBddMeasurableFun (minkowskiPhase a) := by
    refine ⟨?_,1,fun p => by rw [phase_real,Complex.norm_exp_ofReal_mul_I]⟩
    change Measurable (fun p => minkowskiPhase a p)
    simp_rw [phase_real]
    fun_prop
  have one : IsBddMeasurableFun (fun _ => 1) :=
    ⟨measurable_const,1,fun _ => by simp⟩
  have b : IsBddMeasurableFun (fun p => (1:ℂ)*minkowskiPhase a p + (-1)*1) := by
    refine ⟨u.1.const_mul _ |>.add measurable_const,2,fun p => ?_⟩
    simp only [one_mul,mul_one]
    refine (norm_add_le _ _).trans ?_
    rw [phase_real,Complex.norm_exp_ofReal_mul_I]
    norm_num
  have v := (vanishes_iff hE b x).mpr (by
    filter_upwards [at_vertex hE hx] with p hp
    simp [hp,phase_real])
  have r := eq_of_hasWeakIntegrals (hE.translation_eq a)
    (hasWeakIntegrals_pvmIntegral hE.isPVM facts calcFacts weakFacts u)
  rw [pvmIntegral_linear_comb hE.isPVM facts calcFacts weakFacts 1 (-1) u one,
    (pvmIntegralRules_holds hE.isPVM facts calcFacts weakFacts).2.2.2, ← r,
    one_smul,neg_smul,one_smul,← sub_eq_add_neg,_root_.sub_apply,sub_eq_zero] at v
  exact v

def Beyond (T : HermitianScalarTheory H) := ∃ x : H, ∀ c : ℂ, x ≠ c • T.vacuum

include hE in
theorem moves_of_beyond (unique : T.UniqueVacuum) (b : Beyond T) : Moves T := by
  obtain ⟨x,hx⟩ := b
  by_contra! h
  unfold Moves at h
  push Not at h
  obtain ⟨c,e⟩ := unique x (fixed_all hE (fun t => h t x))
  exact hx c e

#print axioms vertex
#print axioms at_vertex
#print axioms fixed_all
#print axioms moves_of_beyond
end StressCharge.Wightman
