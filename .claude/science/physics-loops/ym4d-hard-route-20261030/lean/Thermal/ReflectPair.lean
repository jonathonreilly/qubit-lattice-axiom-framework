import Thermal.PatchOrder

/-! Reflection in two bonds. First use the Gram form on the paths in
a half circle, then enlarge both boundary kernels in Gram order. -/

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section

variable {X : Type*} [TopologicalSpace X] [CompactSpace X] [MeasurableSpace X]
  [BorelSpace X] [SecondCountableTopology X]
variable (μ : Measure X) [IsProbabilityMeasure μ]

def pathIntegralCLM : PairFn X →L[ℝ] ℝ :=
  (ContinuousMap.evalCLM ℝ ()).comp
    (average (μ.prod μ) (ContinuousMap.snd : C(Unit × (X × X),X × X)))

theorem integral_cone {p : PairFn X} (hp : InCone p) : 0 ≤ pathIntegralCLM μ p := by
  refine (isClosed_le continuous_const (pathIntegralCLM μ).continuous).closure_subset_iff.mpr ?_ hp
  intro q hq
  change FiniteGram q at hq
  change 0 ≤ pathIntegralCLM μ q
  induction hq with
  | zero => rw [map_zero]
  | atom f =>
    change 0 ≤ ∫ z, f z.1 * f z.2 ∂μ.prod μ
    rw [integral_prod_mul]
    exact mul_self_nonneg _
  | add _ _ h k => rw [map_add]; exact add_nonneg h k

def pathPair (p : PairFn X) (A B : C(X,ℝ)) :=
  pathIntegralCLM μ (p * (A.comp ContinuousMap.fst * B.comp ContinuousMap.snd))

theorem path_pair_swap {p : PairFn X} (hp : InCone p) (A B : C(X,ℝ)) :
    pathPair μ p A B = pathPair μ p B A := by
  refine Eq.trans ?_ (integral_prod_swap (μ := μ) (ν := μ)
    (fun z => p z * (B z.1 * A z.2)))
  refine integral_congr_ae (ae_of_all _ fun z => ?_)
  change p z * (A z.1 * B z.2) = p z.swap * (B z.2 * A z.1)
  rw [mul_comm (A _),show p z = p z.swap from cone_symm hp _ _]

theorem path_pair_le {p q : PairFn X} (hp : InCone p) (hle : InCone (q-p)) (A B : C(X,ℝ)) :
    2 * pathPair μ p A B ≤ pathPair μ q A A + pathPair μ q B B := by
  have h (u : C(X,ℝ)) : pathPair μ p u u ≤ pathPair μ q u u := by
    have hm := integral_cone μ (cone_mul hle
      (show InCone (gram u) from subset_closure (FiniteGram.atom u)))
    rw [sub_mul,map_sub] at hm
    exact sub_nonneg.mp hm
  refine le_trans ?_ (add_le_add (h A) (h B))
  have h0 := integral_cone μ (cone_mul hp
    (show InCone (gram (A-B)) from subset_closure (FiniteGram.atom _)))
  have he : gram (A-B) = gram A + gram B -
      (A.comp ContinuousMap.fst * B.comp ContinuousMap.snd +
       B.comp ContinuousMap.fst * A.comp ContinuousMap.snd) := by
    ext z
    simp only [gram,ContinuousMap.coe_mk,ContinuousMap.add_apply,ContinuousMap.sub_apply,
      ContinuousMap.mul_apply,ContinuousMap.comp_apply,ContinuousMap.fst_apply,
      ContinuousMap.snd_apply]
    ring
  rw [he,mul_sub,mul_add,mul_add,map_sub,map_add,map_add] at h0
  change 0 ≤ pathPair μ p A A + pathPair μ p B B -
    (pathPair μ p A B + pathPair μ p B A) at h0
  rw [path_pair_swap μ hp B A,← two_mul] at h0
  exact sub_nonneg.mp h0

#print axioms integral_cone
#print axioms path_pair_swap
#print axioms path_pair_le
end
end GapChain.Thermal
