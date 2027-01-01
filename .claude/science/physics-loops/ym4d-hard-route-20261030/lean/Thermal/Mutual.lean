import Thermal.Marginal

/-! Exact splitting with the true final marginal. No search for
a reference amplitude is required, even for a partial list. -/

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}
variable {k p q : PairFn (Slice R)}

theorem split_information (hk : StrictAmp k) (hp : StrictAmp p) (hq : StrictAmp q)
    (he : SameEnd k p) (hf : finalOnly p) (hg : finalOnly q) :
    information k q = information k p + information p q := by
  let w : PairFn (Slice R) := ⟨_,continuous_dist hp hq⟩
  have hw : finalOnly w := by
    intro x y
    simp only [w,ContinuousMap.coe_mk,logDist,hf x y,hg x y]
  have hm : information p q = weighted k w := (he w hw).symm
  have hi : Integrable (fun z => k z^2 * logDist k p z) (boundaryLaw R) :=
    ((k.continuous.pow 2).mul (continuous_dist hk hp)).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  have hj : Integrable (fun z => k z^2 * w z) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  rw [hm,information,information,weighted,← integral_add hi hj]
  refine integral_congr_ae (ae_of_all _ fun z => ?_)
  simp only [w,ContinuousMap.coe_mk,logDist]
  ring

def mutualCost (s : List (Edge R)) (k : PairFn (Slice R)) :=
  chainCost s k (lastWeight (marginal k))

theorem split_chain (s : List (Edge R)) (hk : StrictAmp k) (hq : StrictAmp q)
    (hg : finalOnly q) :
    chainCost s k q = mutualCost s k + chainCost s (lastWeight (marginal k)) q := by
  have hp := last_pos (marginal_pos hk)
  have hf : finalOnly (lastWeight (marginal k)) := fun _ _ => rfl
  rw [mutualCost,chain_identity s hk hq,chain_identity s hk hp,chain_identity s hp hq,
    split_information hk hp hq (marginal_end k) hf hg,
    split_information (hide_positive s hk) (hide_positive s hp) (hide_positive s hq)
      (hide_end s (marginal_end k)) (hide_final s hf) (hide_final s hg)]
  ring

theorem mutual_le (s : List (Edge R)) (hk : StrictAmp k) {u : C(Slice R, ℝ)}
    (hu : ∀ y, 0 < u y) : mutualCost s k ≤ chainCost s k (lastWeight u) := by
  rw [split_chain s hk (last_pos hu) (fun _ _ => rfl)]
  exact le_add_of_nonneg_right (chain_nonneg s (last_pos (marginal_pos hk)) (last_pos hu))

def linkCost (k : PairFn (Slice R)) (s : List (Edge R)) (e : Edge R) :=
  linkInformation e (hideAll s k) (hideAll s (lastWeight (marginal k)))

theorem linkCost_nonneg (hk : StrictAmp k) (s : List (Edge R)) (e : Edge R) :
    0 ≤ linkCost k s e :=
  link_nonneg e (hide_positive s hk) (hide_positive s (last_pos (marginal_pos hk)))

theorem mutual_step (hk : StrictAmp k) (s : List (Edge R)) (e : Edge R) :
    mutualCost (s ++ [e]) k = mutualCost s k + linkCost k s e := by
  have hp := last_pos (marginal_pos hk)
  have he (a : PairFn (Slice R)) : hideAll (s ++ [e]) a = hidden e (hideAll s a) := by
    induction s generalizing a with
    | nil => rfl
    | cons f s ih => exact ih _
  rw [mutualCost,mutualCost,chain_identity _ hk hp,chain_identity _ hk hp,
    linkCost,erase_step e (hide_positive s hk) (hide_positive s hp),he,he]
  ring

theorem mutual_bound {D : ℝ} (hk : StrictAmp k) (h : ∀ s e, linkCost k s e ≤ D)
    (s : List (Edge R)) : mutualCost s k ≤ s.length * D := by
  induction s using List.reverseRecOn with
  | nil => simp [mutualCost,chainCost]
  | append_singleton s e ih =>
    rw [mutual_step hk]
    simp only [List.length_append,List.length_singleton,Nat.cast_add,Nat.cast_one]
    linarith only [ih,h s e]

#print axioms split_information
#print axioms split_chain
#print axioms mutual_le
#print axioms linkCost_nonneg
#print axioms mutual_step
#print axioms mutual_bound
end
end GapChain.Thermal
