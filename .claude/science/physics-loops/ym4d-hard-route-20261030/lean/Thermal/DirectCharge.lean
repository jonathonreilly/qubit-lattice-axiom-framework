import Thermal.SwapEnvelope

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section

variable {R : Box}

variable {k w : PairFn (Slice R)} {f e : Edge R}

def directCover (f e : Edge R) (k w : PairFn (Slice R)) : Prop :=
  ∀ z h t g,
    forwardPart (copyProduct f e k z h t g) (copyProduct f e k z t h g) ≤
      copyProduct f e k z h t g ^ 2 * (w (put e h z) + w (swappedInput f e z t g))

theorem direct_charge (hk : StrictAmp k) (hw : ∀ z, 0 ≤ w z) (hc : directCover f e k w) :
    swapCharge f e k ≤ 2 * weighted k w := by
  let q : PairFn (Slice R) := ⟨fun z => k z * √(w z),k.continuous.mul w.continuous.sqrt⟩
  have he (z) : q z ^ 2 = k z ^ 2 * w z := by
    simp only [q,ContinuousMap.coe_mk,mul_pow,Real.sq_sqrt (hw z)]
  have hm : costMass q = weighted k w := integral_congr_ae (ae_of_all _ he)
  rw [← hm]
  apply cover_charge hk
  intro z h t g
  refine (hc z h t g).trans_eq ?_
  rw [he,he,copyProduct,mul_pow]
  ring

theorem direct_weight (k : PairFn (Slice R)) (u v : List (Edge R))
    (hf : ∀ i ∈ u, FirstFixed i w) (he : ∀ i ∈ v, FixedAt i w) :
    weighted (twoEnds k u v) w = weighted k w := by
  have hn (s : List (Edge R)) (p r : PairFn (Slice R)) (h : ∀ i ∈ s, FixedAt i r) :
      weighted (hideAll s p) r = weighted p r := by
    induction s generalizing p with
    | nil => rfl
    | cons j s ih =>
      rw [hideAll,ih _ (fun i hi => h i (List.mem_cons_of_mem _ hi))]
      exact weighted_erase _ _ (h j (List.mem_cons_self ..))
  rw [twoEnds,omitFirst,← weighted_flip,reverse_twice,hn _ _ _ hf,weighted_flip,hn _ _ _ he]

#print axioms direct_charge
#print axioms direct_weight
end
end GapChain.Thermal
