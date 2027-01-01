import Thermal.ArrayExp

namespace GapChain.Thermal
open Kernel Filter Topology
noncomputable section
variable {X I J : Type*} [TopologicalSpace X] [CompactSpace X]

def entrySlope (h : ℝ) (t : PairFn X) :=
  h⁻¹ • (NormedSpace.exp (h • t) - 1)

theorem entrySlope_limit (t : PairFn X) :
    Tendsto (fun h => entrySlope h t) (𝓝[≠] (0:ℝ)) (𝓝 t) := by
  simpa [entrySlope] using (hasDerivAt_exp_smul_const t (0:ℝ)).tendsto_slope_zero

theorem square_slot : Tendsto (fun h : ℝ => h^2) (𝓝[≠] (0:ℝ)) (𝓝[≠] 0) := by
  apply tendsto_nhdsWithin_iff.mpr
  constructor
  · exact (by simpa using (tendsto_id : Tendsto (fun h : ℝ => h) (𝓝 0) (𝓝 0)).pow 2 :
      Tendsto (fun h : ℝ => h^2) (𝓝 0) (𝓝 0)).mono_left nhdsWithin_le_nhds
  · filter_upwards [self_mem_nhdsWithin] with h hh
    exact pow_ne_zero 2 (show h ≠ 0 from hh)

theorem mixed_slope (a b d : PairFn X) :
    Tendsto (fun h : ℝ => (h⁻¹*h⁻¹) •
      (NormedSpace.exp (h • a + h • b + h^2 • d) - NormedSpace.exp (h • a) -
        NormedSpace.exp (h • b) + 1))
        (𝓝[≠] 0) (𝓝 (a*b + d)) := by
  have he (p : PairFn X) : Tendsto (fun h : ℝ => NormedSpace.exp (h • p)) (𝓝[≠] 0) (𝓝 1) := by
    simpa only [zero_smul,NormedSpace.exp_zero] using
      (hasDerivAt_exp_smul_const p (0:ℝ)).continuousAt.tendsto.mono_left
        (nhdsWithin_le_nhds (s := {0}ᶜ))
  have hl := ((entrySlope_limit a).mul (entrySlope_limit b)).add
    (((he a).mul (he b)).mul ((entrySlope_limit d).comp square_slot))
  rw [one_mul,one_mul] at hl
  refine hl.congr (fun h => ?_)
  simp only [entrySlope,Function.comp_apply,NormedSpace.exp_add]
  ext z
  simp only [ContinuousMap.mul_apply,ContinuousMap.add_apply,ContinuousMap.sub_apply,
    ContinuousMap.one_apply,ContinuousMap.smul_apply,smul_eq_mul]
  ring

def diffSlots (h : ℝ) (A : Blocks X (Option I)) : Blocks X (Option I)
  | none, none => A none none
  | some i, none => h⁻¹ • (A (some i) none - A none none)
  | none, some j => h⁻¹ • (A none (some j) - A none none)
  | some i, some j => (h⁻¹*h⁻¹) • (A (some i) (some j) - A (some i) none - A none (some j) + A none none)

theorem diff_gram (h : ℝ) {A : Blocks X (Option I)} (ha : ArrayGram A) :
    ArrayGram (diffSlots h A) := by
  refine array_map ha (diffSlots h) ?_ ?_ ?_ ?_
  · apply continuous_pi
    intro i
    apply continuous_pi
    intro j
    cases i <;> cases j <;> simp only [diffSlots] <;> fun_prop
  · funext i j
    cases i <;> cases j <;> simp [diffSlots]
  · intro a b
    funext i j
    cases i <;> cases j <;> simp only [diffSlots,Pi.add_apply,smul_sub,smul_add] <;> abel
  · intro f
    refine ⟨fun i => match i with
      | none => f none
      | some k => h⁻¹ • (f (some k) - f none),?_⟩
    funext i j
    ext z
    cases i <;> cases j <;>
      simp only [blockAtom,diffSlots,ContinuousMap.smul_apply,ContinuousMap.coe_mk,
        ContinuousMap.add_apply,ContinuousMap.sub_apply,smul_eq_mul] <;> ring

#print axioms entrySlope_limit
#print axioms square_slot
#print axioms mixed_slope
#print axioms diff_gram
end
end GapChain.Thermal
