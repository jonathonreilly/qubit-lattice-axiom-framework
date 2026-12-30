import Stars

namespace GapChain.ShortSteps
open Wilson
noncomputable section

variable {n : Sides}

/-- Local sign model on the same periodic link set as the Wilson
integral. The interaction is the product at a vertex. -/
def starAction (u : Spins n) : ℝ := ∑ x : Site n, 6*(1-incident u x)

def starZ (β : ℝ) (n : Sides) : ℝ :=
  (∑ u : Spins n, Real.exp (-β*starAction u)) / 2^Fintype.card (Link n)

def contribution (β : ℝ) (s : Finset (Site n)) : ℝ :=
  oddBase β ^ s.card * evenBase β ^ (Finset.univ \ s).card * spinSum s

theorem star_expand (β : ℝ) (n : Sides) :
    ∑ u : Spins n, Real.exp (-β*starAction u) =
      ∑ s ∈ (Finset.univ : Finset (Site n)).powerset, contribution β s := by
  simp only [starAction, Finset.mul_sum, Real.exp_sum, local_weight, Finset.prod_add]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun s _ => ?_
  unfold contribution spinSum
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun u _ => ?_
  rw [Finset.prod_mul_distrib, Finset.prod_const, Finset.prod_const]
  ring

/-- After summing over the independent signs only two terms survive.
This realizes the parity law without imposing a global constraint
on the link variables. -/
theorem star_eq (β : ℝ) (hV : 0 < Fintype.card (Site n)) :
    starZ β n = parityZ β (Fintype.card (Site n)) := by
  let s := (Finset.univ : Finset (Site n))
  have hn : (∅ : Finset (Site n)) ≠ s := by
    intro he
    have ht := congrArg Finset.card he
    simp only [s, Finset.card_empty, Finset.card_univ] at ht
    exact hV.ne ht
  have hsub : ({∅,s} : Finset (Finset (Site n))) ⊆ s.powerset := by
    intro t _
    exact Finset.mem_powerset.mpr (Finset.subset_univ _)
  have hsum : (∑ t ∈ ({∅,s} : Finset (Finset (Site n))), contribution β t) =
      ∑ t ∈ s.powerset, contribution β t := by
    apply Finset.sum_subset hsub
    intro t _ ht
    have he : t ≠ ∅ := fun h => ht (by simp [h])
    have hu : t ≠ s := fun h => ht (by simp [h])
    unfold contribution
    rw [proper_zero he hu,mul_zero]
  unfold starZ
  rw [star_expand, ← hsum, Finset.sum_pair hn]
  unfold contribution s parityZ
  rw [empty_spins,all_spins]
  simp only [Finset.card_empty,pow_zero,one_mul,Finset.sdiff_empty,Finset.sdiff_self,
    Finset.card_univ,mul_one]
  rw [← add_mul,mul_div_cancel_right₀ _ (by positivity)]

#print axioms star_expand
#print axioms star_eq
end
end GapChain.ShortSteps
