import Spatial

/-! The same window at a given N approximates every centered test
as N grows. The bound is first proved on individual tuples. -/

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal CStarAlgebra
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Momentum
noncomputable section
variable {σ : TupleFunctional} {hp : IsPosSemidef (reflectionForm σ)}
    {C : SystemsWithFiveBounds.LimitConstants}

theorem local_limit (hr : HasReconstruction σ hp)
    (hc : SystemsWithFiveBounds.InverseSquareClustering C σ) (X : Upper) :
    let x := localState σ hp X
    Tendsto (fun N => cut (screen σ hp N) x) atTop (𝓝 x) := by
  intro x
  have h : Tendsto (fun N => ‖x - cut (screen σ hp N) x‖^2) atTop (𝓝 0) := by
    apply squeeze_zero' (Eventually.of_forall fun _ => sq_nonneg _)
      ((eventually_gt_atTop 0).mono fun _ hn => screen_error hr hc X hn)
    exact tendsto_const_nhds.div_atTop tendsto_natCast_atTop_atTop
  have ht := h.sqrt
  rw [Real.sqrt_zero] at ht
  apply tendsto_iff_norm_sub_tendsto_zero.mpr
  exact ht.congr' (Eventually.of_forall fun N => by rw [Real.sqrt_sq (norm_nonneg _),norm_sub_rev])

def centerMap (σ : TupleFunctional) (hp : IsPosSemidef (reflectionForm σ)) :
    PositiveSpan →ₗ[ℂ] PhysicalSpace σ hp := by
  let Ω := vacuum σ hp
  exact
    { toFun := fun Z => TorusRedraw.Transfer.center Ω (posClass σ hp Z)
      map_add' := by
        intro X Y
        simp only [TorusRedraw.Transfer.center,map_add,inner_add_right,add_smul]
        abel
      map_smul' := by
        intro c X
        simp only [TorusRedraw.Transfer.center,map_smul,inner_smul_right,smul_sub,
          smul_smul,RingHom.id_apply] }

set_option maxHeartbeats 800000 in
theorem by_tuples {E : Type*} [AddCommMonoid E] [Module ℂ E]
    (L : PositiveSpan →ₗ[ℂ] E) (P : E → Prop)
    (hx : ∀ X : Upper, P (L (posTupleVec X))) (hz : P 0)
    (ha : ∀ x y, P x → P y → P (x+y))
    (hs : ∀ c : ℂ, ∀ x, P x → P (c • x)) (Z : PositiveSpan) :
    P (L Z) := by
  rcases Z with ⟨F,hF⟩
  induction hF using Submodule.span_induction with
  | mem F hF =>
    obtain ⟨X,rfl⟩ := hF
    exact hx X
  | zero =>
    change P (L 0)
    rw [map_zero]
    exact hz
  | add F G hf hg ihf ihg =>
    change P (L (⟨F,hf⟩ + ⟨G,hg⟩))
    rw [map_add]
    exact ha _ _ ihf ihg
  | smul c F hf ih =>
    change P (L (c • ⟨F,hf⟩))
    rw [map_smul]
    exact hs c _ ih

theorem dense_tests (hr : HasReconstruction σ hp)
    (hc : SystemsWithFiveBounds.InverseSquareClustering C σ) (Z : PositiveSpan) :
    let x := TorusRedraw.Transfer.center (vacuum σ hp) (posClass σ hp Z)
    Tendsto (fun N => cut (screen σ hp N) x) atTop (𝓝 x) := by
  apply by_tuples (centerMap σ hp) (fun x => Tendsto (fun N => cut (screen σ hp N) x) atTop (𝓝 x))
    (local_limit hr hc) _ _ _ Z
  · simp
  · intro x y hx hy
    simp only [map_add]
    exact hx.add hy
  · intro c x hx
    simp only [map_smul]
    exact hx.const_smul c

theorem nonempty_bands (hr : HasReconstruction σ hp)
    (hc : SystemsWithFiveBounds.InverseSquareClustering C σ) {X : Upper}
    (hx : Excites σ (posTupleVec X)) :
    ∀ᶠ N in atTop, ∃ x : PhysicalSpace σ hp, x ∈ band (screen σ hp N) ∧ x ≠ 0 := by
  have hn : localState σ hp X ≠ 0 := fun e => hx hp hr ⟨_,sub_eq_zero.mp e⟩
  filter_upwards [(local_limit hr hc X).eventually_ne hn] with N hN
  exact ⟨_,cut_mem _ _,hN⟩

theorem uniform_suffices (hr : HasReconstruction σ hp)
    (hc : SystemsWithFiveBounds.InverseSquareClustering C σ)
    {m : ℝ} (hm : 0 < m)
    (h : ∃ᶠ N in atTop, ∀ x ∈ band (screen σ hp N),
      ‖timeShift σ hp 1 x‖ ≤ Real.exp (-m) * ‖x‖) : HasMassGap σ m := by
  let T := timeShift σ hp
  let Ω := vacuum σ hp
  have hd : DenseRange (posClass σ hp) :=
    ReflectionPositivity.ReconstructionComplements.dense_range_posClass
      hilbertSpace_basic_facts.2.2.2.2.2.1
  have hu (v : PhysicalSpace σ hp) :
      ‖T 1 (TorusRedraw.Transfer.center Ω v)‖ ≤ Real.exp (-m) * ‖TorusRedraw.Transfer.center Ω v‖ := by
    apply hd.induction_on (p := fun x => ‖T 1 (TorusRedraw.Transfer.center Ω x)‖ ≤
      Real.exp (-m) * ‖TorusRedraw.Transfer.center Ω x‖) v
    · unfold TorusRedraw.Transfer.center
      exact isClosed_le (by fun_prop) (by fun_prop)
    intro Z
    have hl := dense_tests hr hc Z
    exact le_of_tendsto_of_tendsto_of_frequently (((T 1).continuous.continuousAt.tendsto.comp hl).norm)
      (hl.norm.const_mul _) (h.mono fun _ hh => hh _ (cut_mem _ _))
  refine ⟨hp,hr,allTimes (dynamics hr) hm (fun x hx => ?_)⟩
  simpa only [Ω,T,TorusRedraw.Transfer.center,hx,zero_smul,sub_zero] using hu x

#print axioms local_limit
#print axioms by_tuples
#print axioms dense_tests
#print axioms nonempty_bands
#print axioms uniform_suffices
end
end Momentum
