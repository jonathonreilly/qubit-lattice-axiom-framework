import Bridge
import Bumps

/-! Obtain uniqueness of fixed vectors directly from the power-law
clustering of separated tuples in each phase. -/

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed

namespace Excitation
noncomputable section

variable {σ : TupleFunctional} {hp : IsPosSemidef (reflectionForm σ)}

abbrev Upper := ↥(supportedIn TimeAxis.upperHalfSpace)

theorem matrix (hr : HasReconstruction σ hp) (X Y : Upper) (t : ℝ≥0) :
    ⟪posClass σ hp (posTupleVec X),timeShift σ hp t (posClass σ hp (posTupleVec Y))⟫_ℂ =
      (σ ((push TimeAxis.timeReflection X.val).juxt
        (push (translate ((t:ℝ) • timeBasisVec)) Y.val)) : ℂ) := by
  have he := hr.2.2.2 (posTupleVec X) (posTupleVec Y) t 0
  have hz : embedSpatial 0 = 0 := by ext i; fin_cases i <;> rfl
  rw [hr.2.2.1.2.2.2.1.map_zero, one_apply_eq_self, hz, add_zero] at he
  rw [he]
  simp only [posTupleVec,reflectConj,conjugation_basisVec,pushSpan_basisVec,formalMul_basisVec,
    TupleFunctional.spanExtension,linearExtend_basisVec]

theorem at_zero (hr : HasReconstruction σ hp) (X Y : Upper) :
    ⟪posClass σ hp (posTupleVec X),posClass σ hp (posTupleVec Y)⟫_ℂ =
      (σ ((push TimeAxis.timeReflection X.val).juxt Y.val) : ℂ) := by
  have he := matrix hr X Y 0
  have hz : push (SeparatedTuples.translate 0) Y.val = Y.val := by
    apply Subtype.ext
    rw [push_translate_val, pushList_translate]
    convert List.map_id Y.val.val using 2
    funext f t
    exact congrArg f (sub_zero t)
  rwa [(dynamics hr).zero,NNReal.coe_zero,zero_smul,hz] at he

theorem reflected (hr : HasReconstruction σ hp) (X : Upper) :
    σ (push TimeAxis.timeReflection X.val) = σ X.val := by
  let Y : Upper := ⟨SepTuple.nil,by simp [supportedIn,SepTuple.nil]⟩
  have hY : (push TimeAxis.timeReflection X.val).juxt Y.val =
      push TimeAxis.timeReflection X.val := by
    apply Subtype.ext
    rw [SepTuple.juxt_val (by intro _ _ _ h; simp [Y,SepTuple.nil] at h)]
    exact List.append_nil _
  have he := at_zero hr X Y
  rw [hY] at he
  exact Complex.ofReal_injective (he.symm.trans (hr.1.2.2 X).1)

theorem annihilate (hr : HasReconstruction σ hp) {C : SystemsWithFiveBounds.LimitConstants}
    (hc : SystemsWithFiveBounds.InverseSquareClustering C σ)
    {w : PhysicalSpace σ hp} (hfix : ∀ t, timeShift σ hp t w = w)
    (ho : ⟪w,vacuum σ hp⟫_ℂ = 0) (X : Upper) :
    ⟪w,posClass σ hp (posTupleVec X)⟫_ℂ = 0 := by
  let d := dynamics hr
  let u := posClass σ hp (posTupleVec X)
  let Ω := vacuum σ hp
  let X' := push TimeAxis.timeReflection X.val
  let a := C.clusterConst X' X.val
  let R := C.clusterRadius X' X.val
  let v (n : ℕ) := ((n:ℝ)+n) • timeBasisVec
  let b (n : ℕ) := TorusMetric.euclidNormVec (v n)
  have hb : Tendsto b atTop atTop := by
    refine tendsto_atTop_mono (f := fun n : ℕ => (n:ℝ)) (fun n => ?_) tendsto_natCast_atTop_atTop
    apply le_trans _ (coord (v n))
    simp only [v,timeBasisVec,PeriodicLattice.coordVec,Pi.smul_apply,Pi.single_eq_same,
      smul_eq_mul,mul_one]
    exact (le_add_of_nonneg_right (by positivity)).trans (le_abs_self _)
  have lim : Tendsto (fun n => ‖w‖^2 * (a * (b n ^ 2)⁻¹)) atTop (𝓝 0) := by
    have hl := (tendsto_inv_atTop_zero.comp hb).pow 2
    simpa [Function.comp_def,inv_pow]
      using (hl.const_mul a).const_mul (‖w‖^2)
  have he : ‖⟪w,u⟫_ℂ‖^2 ≤ 0 := by
    apply ge_of_tendsto lim
    filter_upwards [hb.eventually (eventually_ge_atTop R)] with n hn
    have hcl := (hc X' X.val (v n) hn).2
    have heq : ⟪w,u⟫_ℂ = ⟪w,timeShift σ hp n (TorusRedraw.Transfer.center Ω u)⟫_ℂ := by
      rw [← d.symm,hfix,TorusRedraw.Transfer.center,inner_sub_right,inner_smul_right,ho,mul_zero,sub_zero]
    rw [heq]
    apply le_trans (pow_le_pow_left₀ (norm_nonneg _) (norm_inner_le_norm (𝕜 := ℂ) _ _) 2)
    rw [mul_pow,centered_norm d]
    apply mul_le_mul_of_nonneg_left _ (sq_nonneg _)
    dsimp only [Ω,u]
    rw [matrix hr, (hr.1.2.2 X).2,NNReal.coe_add,NNReal.coe_natCast,Complex.ofReal_re,
      Complex.norm_real,Real.norm_eq_abs,sq_abs, sq]
    dsimp only [X'] at hcl
    rw [reflected hr X] at hcl
    exact (le_abs_self _).trans hcl
  exact norm_eq_zero.mp (show ‖⟪w,u⟫_ℂ‖ = 0 by nlinarith only [he])

theorem simple_of_cluster (hr : HasReconstruction σ hp) {C : SystemsWithFiveBounds.LimitConstants}
    (hc : SystemsWithFiveBounds.InverseSquareClustering C σ) : HasUniqueVacuum σ := by
  refine ⟨hp,hr,fun x hx => ?_⟩
  let Ω := vacuum σ hp
  let w := TorusRedraw.Transfer.center Ω x
  have hw : ∀ t, timeShift σ hp t w = w := by
    intro t
    dsimp [w,TorusRedraw.Transfer.center,Ω]
    rw [map_sub,map_smul,hx,(dynamics hr).fixed]
  have ho : ⟪w,vacuum σ hp⟫_ℂ = 0 := by
    apply inner_eq_zero_symm.mp
    dsimp only [w,Ω,TorusRedraw.Transfer.center]
    rw [inner_sub_right,inner_smul_right,inner_self_eq_norm_sq_to_K,(dynamics hr).unit]
    simp
  have vanish (Z : PositiveSpan) : ⟪w,posClass σ hp Z⟫_ℂ = 0 := by
    rcases Z with ⟨F,hF⟩
    induction hF using Submodule.span_induction with
    | mem F hF =>
      obtain ⟨X,rfl⟩ := hF
      exact annihilate hr hc hw ho X
    | zero =>
      change ⟪w,posClass σ hp 0⟫_ℂ = 0
      simp
    | add F G hf hg ihf ihg =>
      change ⟪w,posClass σ hp (⟨F,hf⟩ + ⟨G,hg⟩)⟫_ℂ = 0
      rw [map_add,inner_add_right,ihf,ihg,add_zero]
    | smul c F hf ih =>
      change ⟪w,posClass σ hp (c • ⟨F,hf⟩)⟫_ℂ = 0
      rw [map_smul,inner_smul_right,ih,mul_zero]
  have hd : DenseRange (posClass σ hp) :=
    ReflectionPositivity.ReconstructionComplements.dense_range_posClass
      hilbertSpace_basic_facts.2.2.2.2.2.1
  have he : ⟪w,w⟫_ℂ = 0 :=
    hd.induction_on (p := fun y => ⟪w,y⟫_ℂ = 0) w
      (isClosed_eq (by fun_prop) continuous_const) vanish
  exact ⟨⟪Ω,x⟫_ℂ,sub_eq_zero.mp (inner_self_eq_zero.mp he)⟩

theorem unique {S : CumulantFamily} (hs : Rich S) :
    ∀ A : DecompositionData, A.IsCanonical (centredOf S) →
      ∀ ξ, HasUniqueVacuum (A.comp ξ) := by
  obtain ⟨_,_,hc⟩ := hs.2.2
  obtain ⟨_,_,_,_,_,ha⟩ := hc 1 ⟨zero_lt_one,le_rfl⟩
  intro A hA ξ
  have hξ := ha A hA ξ
  obtain ⟨hp,hr,_⟩ := hξ.reconstruction.conditions.2.2
  exact simple_of_cluster hr hξ.clustering

#print axioms matrix
#print axioms at_zero
#print axioms reflected
#print axioms annihilate
#print axioms simple_of_cluster
#print axioms unique
end
end Excitation
