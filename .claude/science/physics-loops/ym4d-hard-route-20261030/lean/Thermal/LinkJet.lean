import Thermal.ArraySlope

/-! Gram array of the Gaussian feature and its coordinate
derivatives. The entrywise limit is uniform on the compact domain. -/

namespace GapChain.Thermal
open Kernel Filter Topology
noncomputable section
variable {X I J : Type*} [TopologicalSpace X] [CompactSpace X]

variable [Fintype I] [DecidableEq I]

def atomScore (a : ℝ) (v : I → C(X,ℝ)) : PairFn X :=
  a • ∑ i, gram (v i)

def atomWeight (a : ℝ) (v : I → C(X,ℝ)) := NormedSpace.exp (atomScore a v)

def jetTerm (a : ℝ) (v : I → C(X,ℝ)) : Blocks X (Option I)
  | none, none => 1
  | some i, none => (v i).comp ContinuousMap.snd
  | none, some j => (v j).comp ContinuousMap.fst
  | some i, some j => (v i).comp ContinuousMap.snd * (v j).comp ContinuousMap.fst +
      ContinuousMap.const _ (if i = j then a⁻¹ else 0)

def jetScore (a h : ℝ) (v : I → C(X,ℝ)) : Blocks X (Option I) :=
  a • ∑ i, blockAtom (fun j => v i + ContinuousMap.const X (if j = some i then h/a else 0))

omit [CompactSpace X] in
theorem jet_exp {a : ℝ} (ha : 0 < a) (h : ℝ) (v : I → C(X,ℝ))
    (i j : Option I) :
    jetScore a h v i j = atomScore a v +
      ((match i with | none => 0 | some k => h • (v k).comp ContinuousMap.snd) +
       (match j with | none => 0 | some l => h • (v l).comp ContinuousMap.fst) +
        h^2 • ContinuousMap.const _ (if i = j ∧ i ≠ none then a⁻¹ else 0)) := by
  ext ⟨x,y⟩
  simp only [jetScore,atomScore,Pi.smul_apply,Finset.sum_apply,ContinuousMap.sum_apply,
    ContinuousMap.smul_apply,smul_eq_mul,blockAtom,gram,ContinuousMap.coe_mk,
    ContinuousMap.add_apply,ContinuousMap.const_apply,add_mul,mul_add,Finset.sum_add_distrib]
  cases i <;> cases j <;> simp [ite_mul,mul_ite,Finset.sum_ite_eq] <;>
    (try split_ifs) <;> field_simp <;> ring

theorem jet_gram {a : ℝ} (ha : 0 < a) (v : I → C(X,ℝ)) :
    ArrayGram (fun i j => atomWeight a v * jetTerm a v i j) := by
  let A h := diffSlots h (fun i j => NormedSpace.exp (jetScore a h v i j))
  apply array_limit (l := 𝓝[≠] (0:ℝ)) A
  · exact Eventually.of_forall fun h => diff_gram h (array_exp
      (array_smul (array_sum _ fun _ => array_atom _) ha.le))
  intro i j
  have hl := tendsto_const_nhds (x := atomWeight a v) (f := 𝓝[≠] (0:ℝ))
  cases i with
  | none =>
    cases j with
    | none => simp [A,diffSlots,jetTerm,jet_exp ha,atomWeight]
    | some j =>
      refine (hl.mul (entrySlope_limit ((v j).comp ContinuousMap.fst))).congr (fun h => ?_)
      simp [A,entrySlope,diffSlots,jet_exp ha,NormedSpace.exp_add,atomWeight,mul_sub]
  | some i =>
    cases j with
    | none =>
      refine (hl.mul (entrySlope_limit ((v i).comp ContinuousMap.snd))).congr (fun h => ?_)
      simp [A,entrySlope,diffSlots,jet_exp ha,NormedSpace.exp_add,atomWeight,mul_sub]
    | some j =>
      refine (hl.mul (mixed_slope ((v i).comp ContinuousMap.snd) ((v j).comp ContinuousMap.fst)
        (ContinuousMap.const _ (if i = j then a⁻¹ else 0)))).congr (fun h => ?_)
      simp [A,diffSlots,jet_exp ha,NormedSpace.exp_add,atomWeight,mul_sub,mul_add]

#print axioms jet_exp
#print axioms jet_gram
end
end GapChain.Thermal
