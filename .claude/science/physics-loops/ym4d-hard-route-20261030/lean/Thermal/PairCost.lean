import Thermal.Front

/-! Resolve the dependence on the initial face one link at a time. -/

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}
variable {k p q : PairFn (Slice R)}

def pairCost (f e : Edge R) (k : PairFn (Slice R)) := linkInformation e k (front f k)

theorem pair_nonneg (f e : Edge R) (hk : StrictAmp k) : 0 ≤ pairCost f e k :=
  link_nonneg e hk (front_pos f hk)

theorem split_front (f : Edge R) (hk : StrictAmp k) (hq : StrictAmp q)
    (hg : finalOnly q) :
    information k q = information k (front f k) + information (front f k) q := by
  have hp := front_pos f hk
  let w : PairFn (Slice R) := ⟨_,continuous_dist hp hq⟩
  have hw : FirstFixed f w := by
    intro g z
    have hu : front f k (put f g z).swap = front f k z.swap := front_fixed f k g z
    have hv : q (put f g z).swap = q z.swap := (hg ((put f g z).2) z.1).trans (hg z.2 z.1).symm
    simp only [reverseEnds,w,ContinuousMap.coe_mk,logDist,hu,hv]
  have hm : information (front f k) q = weighted k w := weighted_front f k hw
  have hi : Integrable (fun z => k z^2 * logDist k (front f k) z) (boundaryLaw R) :=
    ((k.continuous.pow 2).mul (continuous_dist hk hp)).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  have hj : Integrable (fun z => k z^2 * w z) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  rw [hm,information,information,weighted,← integral_add hi hj]
  refine integral_congr_ae (ae_of_all _ fun z => ?_)
  simp only [w,ContinuousMap.coe_mk,logDist]
  ring

theorem pair_step (f e : Edge R) (hk : StrictAmp k) (hq : StrictAmp q)
    (hg : finalOnly q) :
    linkInformation e k q = pairCost f e k + linkInformation e (front f k) q := by
  have hp := front_pos f hk
  rw [pairCost,erase_step e hk hq,erase_step e hk hp,erase_step e hp hq,
    split_front f hk hq hg,split_front f (hidden_pos e hk) (hidden_pos e hq)
      (hide_final [e] hg),front_hidden f e hk]
  ring

theorem link_minimal (e : Edge R) (hk : StrictAmp k) (hp : StrictAmp p) (hq : StrictAmp q)
    (he : SameEnd k p) (hf : finalOnly p) (hg : finalOnly q) :
    linkInformation e k p ≤ linkInformation e k q := by
  have hh := link_nonneg e hp hq
  rw [erase_step e hp hq] at hh
  rw [erase_step e hk hp,erase_step e hk hq,split_information hk hp hq he hf hg,
    split_information (hidden_pos e hk) (hidden_pos e hp) (hidden_pos e hq)
      (erase_end e he) (hide_final [e] hf) (hide_final [e] hg)]
  linarith only [hh]

def omitFirst (s : List (Edge R)) (k : PairFn (Slice R)) := reverseEnds (hideAll s (reverseEnds k))

theorem omitFirst_pos (s : List (Edge R)) (hk : StrictAmp k) : StrictAmp (omitFirst s k) :=
  reverse_pos (hide_positive s (reverse_pos hk))

theorem omitFirst_mass (s : List (Edge R)) (k : PairFn (Slice R)) :
    costMass (omitFirst s k) = costMass k := by
  have he (w : PairFn (Slice R)) : costMass (reverseEnds w) = costMass w :=
    integral_prod_swap (fun z => w z^2)
  rw [omitFirst,he,all_mass,he]

theorem omitFirst_final {s : List (Edge R)} (hs : ∀ f, f ∈ s) (k : PairFn (Slice R)) :
    finalOnly (omitFirst s k) := fun x y => hide_row hs (reverseEnds k) y x

theorem pair_prefix_bound {d : ℝ} (s : List (Edge R)) (e : Edge R) (hk : StrictAmp k)
    (hq : StrictAmp q) (hg : finalOnly q)
    (h : ∀ u f v, s = u ++ f :: v → pairCost f e (omitFirst u k) ≤ d) :
    linkInformation e k q ≤ s.length * d + linkInformation e (omitFirst s k) q := by
  induction s generalizing k with
  | nil => simp [omitFirst,hideAll,reverse_twice]
  | cons f s ih =>
    have hl := h [] f s rfl
    change pairCost f e k ≤ d at hl
    have hu := ih (front_pos f hk) (fun u i v hv => h (f :: u) i v (by simp [hv]))
    rw [pair_step f e hk hq hg,List.length_cons,Nat.cast_add,Nat.cast_one]
    change _ ≤ _ + linkInformation e (omitFirst s (front f k)) q
    linarith only [hl,hu]

#print axioms pair_nonneg
#print axioms split_front
#print axioms pair_step
#print axioms link_minimal
#print axioms omitFirst_pos
#print axioms omitFirst_mass
#print axioms omitFirst_final
#print axioms pair_prefix_bound
end
end GapChain.Thermal
