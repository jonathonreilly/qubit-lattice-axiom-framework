import Thermal.LinkJet

namespace GapChain.Thermal
open Kernel Filter Topology
noncomputable section
variable {X I J : Type*} [TopologicalSpace X] [CompactSpace X]

def arrayForm [Fintype I] (w : I → C(X,ℝ)) (A : Blocks X I) : PairFn X :=
  ∑ i, ∑ j, (w i).comp ContinuousMap.fst * (w j).comp ContinuousMap.snd * A i j

theorem form_gram [Fintype I] (w : I → C(X,ℝ)) {A : Blocks X I} (hA : ArrayGram A) :
    arrayForm w A ∈ closure {q | FiniteGram q} := by
  have hc : Continuous (arrayForm w) := by
    unfold arrayForm
    apply continuous_finsetSum
    intro i _
    apply continuous_finsetSum
    intro j _
    fun_prop
  refine (isClosed_closure.preimage hc).closure_subset_iff.mpr ?_ hA
  intro B hB
  apply subset_closure
  change FiniteGram (arrayForm w B)
  change ArraySum B at hB
  induction hB with
  | zero => simp [arrayForm,FiniteGram.zero]
  | atom f =>
    rw [show arrayForm w (blockAtom f) = gram (∑ i, w i * f i) by
      ext ⟨x,y⟩
      simp only [arrayForm,gram,ContinuousMap.coe_mk,ContinuousMap.sum_apply,ContinuousMap.mul_apply,
        ContinuousMap.comp_apply,ContinuousMap.fst_apply,ContinuousMap.snd_apply,blockAtom,
        Finset.sum_mul,Finset.mul_sum]
      rw [Finset.sum_comm]
      exact Finset.sum_congr rfl fun _ _ => Finset.sum_congr rfl fun _ _ => by ring]
    exact FiniteGram.atom _
  | add _ _ h k =>
    simp only [arrayForm,Pi.add_apply,mul_add,Finset.sum_add_distrib] at *
    exact h.add k

def evalSlot (i : I) : Option (I → J) → Option J := Option.map (fun f => f i)

variable [Fintype I] [Fintype J] [DecidableEq J]

def prodJets (a : ℝ) (v : I → J → C(X,ℝ)) : Blocks X (Option (I → J)) :=
  ∏ i, fun r s => atomWeight a (v i) * jetTerm a (v i) (evalSlot i r) (evalSlot i s)

theorem prodJets_gram {a : ℝ} (ha : 0 < a) (v : I → J → C(X,ℝ)) :
    ArrayGram (prodJets a v) :=
  array_prod _ fun i => array_reindex (jet_gram ha (v i)) (evalSlot i)

def wordWeight (a : ℝ) (v : I → J → C(X,ℝ)) : PairFn X := ∏ i, atomWeight a (v i)

def rawValue (v : I → J → C(X,ℝ)) (x : X) (i : I) (j : J) := v i j x

def monoValue (v : I → J → ℝ) (r : I → J) := ∏ i, v i (r i)

theorem prodJets_rows (a : ℝ) (v : I → J → C(X,ℝ)) (x y : X) (r : I → J) :
    prodJets a v none none (x,y) = wordWeight a v (x,y) ∧
    prodJets a v (some r) none (x,y) = wordWeight a v (x,y) * monoValue (rawValue v y) r ∧
    prodJets a v none (some r) (x,y) = wordWeight a v (x,y) * monoValue (rawValue v x) r := by
  simp [prodJets,wordWeight,evalSlot,jetTerm,monoValue,rawValue,Finset.prod_apply,
    ContinuousMap.prod_apply,Finset.prod_mul_distrib]

#print axioms form_gram
#print axioms prodJets_gram
#print axioms prodJets_rows
end
end GapChain.Thermal
