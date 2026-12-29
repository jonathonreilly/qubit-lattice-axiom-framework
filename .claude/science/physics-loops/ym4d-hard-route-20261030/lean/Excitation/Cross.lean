import Motion
import Unique

open Set
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether

namespace Excitation
noncomputable section

def entry (X : TestSpaces.SepTupleOfCard 2) (i : Fin 2) : SepTuple :=
  ⟨[X.val i], by
    refine ⟨?_,by simp⟩
    intro f hf
    rw [List.mem_singleton] at hf
    subst f
    exact ⟨(X.property.1 i).1,(X.property.1 i).2.1⟩⟩

theorem blocks :
    ClusterExpansion.SymGraph.partitions (Fin 2) =
      {{{0,1}},{{0},{1}}} := by
  ext P
  simp only [ClusterExpansion.SymGraph.partitions,Finset.mem_filter,Finset.mem_univ,true_and,
    ClusterExpansion.SymGraph.IsPartition,Set.PairwiseDisjoint,Set.Pairwise,Finset.mem_coe,
    Function.onFun,id_eq,Finset.disjoint_left,Finset.mem_insert,Finset.mem_singleton]
  conv_lhs =>
    rhs
    rhs
    rw [Finset.ext_iff]
    simp only [Finset.mem_biUnion,Finset.mem_univ,iff_true,id_eq]
  revert P
  decide +kernel

theorem connected_two (σ : TupleFunctional) (X : TestSpaces.SepTupleOfCard 2) :
    connectedFn σ X =
      σ ((entry X 0).juxt (entry X 1)) - σ (entry X 0) * σ (entry X 1) := by
  have hj : (entry X 0).Composable (entry X 1) := by
    intro f hf g hg
    simp only [entry,List.mem_singleton] at hf hg
    rw [hf,hg]
    exact X.property.2 (by decide)
  have restrict (J : Finset (Fin 2)) (n : ℕ) (hn : J.card = n) :
      (TupleLists.toList ⟨_,TestSpaces.sepRestrict X J⟩).val =
        List.ofFn (fun i : Fin n => X.val (J.orderEmbOfFin hn i)) := by
    subst n
    rfl
  have hpair : TupleLists.toList ⟨_,TestSpaces.sepRestrict X {0,1}⟩ =
      (entry X 0).juxt (entry X 1) := by
    apply Subtype.ext
    rw [SepTuple.juxt_val hj,restrict _ 2 (by decide)]
    let e := ({0,1} : Finset (Fin 2)).orderEmbOfFin (show _ = 2 by decide)
    have he : e 0 < e 1 := e.strictMono (by decide)
    have h₀ : e 0 = 0 := by omega
    have h₁ : e 1 = 1 := by omega
    change [X.val (e 0),X.val (e 1)] = [X.val 0,X.val 1]
    rw [h₀,h₁]
  have hsingle (i : Fin 2) : TupleLists.toList ⟨_,TestSpaces.sepRestrict X {i}⟩ = entry X i := by
    apply Subtype.ext
    rw [restrict _ 1 (Finset.card_singleton _)]
    change [X.val (({i} : Finset (Fin 2)).orderEmbOfFin (Finset.card_singleton i) 0)] = [X.val i]
    rw [Finset.orderEmbOfFin_singleton]
  unfold connectedFn TestSpaces.cumulant evalOnMap
  rw [blocks, Finset.sum_pair (by decide),Finset.prod_singleton,Finset.prod_pair (by decide)]
  rw [hpair,hsingle,hsingle]
  simp [sub_eq_add_neg]

theorem reflect_entry {X : TestSpaces.SepTupleOfCard 2} (h : Cross X) :
    ∃ l r : Upper, push TimeAxis.timeReflection l.val = entry X 0 ∧ r.val = entry X 1 := by
  have he := ConditionDefaults.push_val separatedTuples_basic.1
    (ConditionDefaults.isEuclidIsometry_timeReflection unit_normal_reflection_lattice_mirror)
  have hinv : Function.Involutive TimeAxis.timeReflection := by
    intro x
    ext i
    fin_cases i <;> simp [TimeAxis.timeReflection]
  have he' : invMap TimeAxis.timeReflection = TimeAxis.timeReflection := by
    funext x
    obtain ⟨y,rfl⟩ := hinv.surjective x
    rw [hinv y]
    exact Function.leftInverse_invFun hinv.injective y
  have hc : Continuous TimeAxis.timeReflection := by
    apply continuous_pi
    intro i
    fin_cases i <;> simp [TimeAxis.timeReflection] <;> fun_prop
  let l := push TimeAxis.timeReflection (entry X 0)
  have hl : l ∈ supportedIn TimeAxis.upperHalfSpace := by
    intro f hf
    dsimp only [l] at hf
    rw [he,pushList,he'] at hf
    change f ∈ [X.val 0 ∘ TimeAxis.timeReflection] at hf
    rw [List.mem_singleton] at hf
    subst f
    intro y hy
    have hh := h.1 (TimeAxis.timeReflection y) (tsupport_comp_subset_preimage _ hc hy)
    change -y 3 < 0 at hh
    exact (show 0 < y 3 by linarith)
  have hr : entry X 1 ∈ supportedIn TimeAxis.upperHalfSpace := by
    intro f hf
    simp only [entry,List.mem_singleton] at hf
    subst f
    exact h.2
  refine ⟨⟨l,hl⟩,⟨entry X 1,hr⟩,?_,rfl⟩
  apply Subtype.ext
  dsimp only [l]
  rw [he,he,pushList,pushList,he']
  change [(X.val 0 ∘ TimeAxis.timeReflection) ∘ TimeAxis.timeReflection] = [X.val 0]
  congr 1
  funext x
  simp only [Function.comp_apply, hinv x]

theorem common_entry {S : CumulantFamily} (hs : Rich S) :
    ∃ r : Upper, ∀ A : DecompositionData, A.IsCanonical (centredOf S) →
      ∀ ξ, Excites (A.comp ξ) (posTupleVec r) := by
  obtain ⟨X,hx,hpos,hbound⟩ := positive_cross hs
  obtain ⟨l,r,hl,hr⟩ := reflect_entry hx
  refine ⟨r,fun A ha ξ hp hrec => ?_⟩
  rintro ⟨c,hc⟩
  have hmean := (hrec.1.2.2 r).2
  rw [hc,inner_smul_right,inner_self_eq_norm_sq_to_K,hrec.1.2.1,hr] at hmean
  have he : c = (A.comp ξ (entry X 1) : ℂ) := by simpa using hmean
  have hm := at_zero hrec l r
  rw [hc,inner_smul_right,(hrec.1.2.2 l).1,he,← reflected hrec l,hl,hr,
    ← Complex.ofReal_mul] at hm
  have hz := Complex.ofReal_injective hm
  have hu := hbound A ha ξ
  rw [connected_two,hz.symm,mul_comm (A.comp ξ (entry X 1)),sub_self] at hu
  linarith

theorem common_test {S : CumulantFamily} (hs : Rich S) :
    ∃ Z : PositiveSpan, ∀ A : DecompositionData, A.IsCanonical (centredOf S) →
      ∀ ξ, Excites (A.comp ξ) Z := by
  obtain ⟨r,hr⟩ := common_entry hs
  exact ⟨posTupleVec r,hr⟩

#print axioms blocks
#print axioms connected_two
#print axioms reflect_entry
#print axioms common_entry
#print axioms common_test
end
end Excitation
