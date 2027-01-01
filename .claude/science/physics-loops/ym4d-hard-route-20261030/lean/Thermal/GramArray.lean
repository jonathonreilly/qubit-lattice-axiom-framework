import Thermal.GaussianShift

/-! A family of kernels with common features, one per index.
Closure uses uniform convergence in the two continuous arguments. -/

namespace GapChain.Thermal
open Kernel Filter Topology
noncomputable section
variable {X I J : Type*} [TopologicalSpace X]

abbrev Blocks (X I : Type*) [TopologicalSpace X] := I → I → PairFn X

def blockAtom (f : I → C(X,ℝ)) : Blocks X I :=
  fun i j => ⟨fun z => f i z.1 * f j z.2,by fun_prop⟩

inductive ArraySum : Blocks X I → Prop
  | zero : ArraySum 0
  | atom (f : I → C(X,ℝ)) : ArraySum (blockAtom f)
  | add {A B} : ArraySum A → ArraySum B → ArraySum (A + B)

def ArrayGram (A : Blocks X I) := A ∈ closure {B | ArraySum B}

theorem array_atom (f : I → C(X,ℝ)) : ArrayGram (blockAtom f) :=
  subset_closure (ArraySum.atom f)

theorem array_limit {A : Blocks X I} {α : Type*} {l : Filter α} [l.NeBot]
    (B : α → Blocks X I) (hB : ∀ᶠ x in l, ArrayGram (B x))
    (h : ∀ i j, Tendsto (fun x => B x i j) l (𝓝 (A i j))) :
    ArrayGram A :=
  isClosed_closure.mem_of_tendsto (tendsto_pi_nhds.mpr fun i =>
    tendsto_pi_nhds.mpr (h i)) hB

theorem array_map {A : Blocks X I} (hA : ArrayGram A)
    (F : Blocks X I → Blocks X J) (hc : Continuous F)
    (hz : F 0 = 0) (hadd : ∀ a b, F (a+b) = F a + F b)
    (ha : ∀ f, ∃ g, F (blockAtom f) = blockAtom g) : ArrayGram (F A) := by
  refine (isClosed_closure.preimage hc).closure_subset_iff.mpr ?_ hA
  intro B hb
  apply subset_closure
  change ArraySum (F B)
  change ArraySum B at hb
  induction hb with
  | zero => rw [hz]; exact ArraySum.zero
  | atom f =>
    obtain ⟨g,h⟩ := ha f
    rw [h]
    exact ArraySum.atom _
  | add _ _ h k => rw [hadd]; exact h.add k

theorem array_reindex {A : Blocks X I} (hA : ArrayGram A) (f : J → I) :
    ArrayGram (fun i j => A (f i) (f j)) := by
  exact array_map hA (fun B i j => B (f i) (f j)) (by fun_prop) rfl
    (fun _ _ => rfl) fun u => ⟨u ∘ f,rfl⟩

theorem array_mul [CompactSpace X] {A B : Blocks X I} (hA : ArrayGram A) (hB : ArrayGram B) :
    ArrayGram (A*B) := by
  have hc : Continuous (fun p : Blocks X I × Blocks X I => p.1*p.2) := by fun_prop
  have hh : (A,B) ∈ closure ({C | ArraySum C} ×ˢ {D : Blocks X I | ArraySum D}) := by
    rw [closure_prod_eq]
    exact ⟨hA,hB⟩
  refine (isClosed_closure.preimage hc).closure_subset_iff.mpr ?_ hh
  rintro ⟨C,D⟩ ⟨hC,hD⟩
  apply subset_closure
  change ArraySum (C*D)
  change ArraySum C at hC
  change ArraySum D at hD
  induction hC with
  | zero => rw [zero_mul]; exact ArraySum.zero
  | add _ _ h k => rw [add_mul]; exact h.add k
  | atom f =>
    induction hD with
    | zero => rw [mul_zero]; exact ArraySum.zero
    | add _ _ h k => rw [mul_add]; exact h.add k
    | atom g =>
      rw [show blockAtom f * blockAtom g = blockAtom (f*g) by
        funext i j
        ext z
        simp only [Pi.mul_apply,ContinuousMap.mul_apply,blockAtom,ContinuousMap.coe_mk]
        ring]
      exact ArraySum.atom _

#print axioms array_atom
#print axioms array_limit
#print axioms array_map
#print axioms array_reindex
#print axioms array_mul
end
end GapChain.Thermal
