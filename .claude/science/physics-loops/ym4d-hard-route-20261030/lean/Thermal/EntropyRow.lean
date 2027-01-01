import Thermal.EntropyPositive
import Thermal.RealPair

/-! Eliminate a full final slice. The remaining row factor gives
a product of exactly the original mass. -/

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}
variable {k : PairFn (Slice R)} {q : C(Slice R, ℝ)}

theorem last_pos (hq : ∀ y, 0 < q y) : StrictAmp (lastWeight q) :=
  fun z => hq z.2

theorem weighted_split (u q : C(Slice R, ℝ)) :
    weighted (lastWeight q) ((firstWeight u)^2) = ‖trial u‖^2 * ‖trial q‖^2 := by
  rw [trial_norm,trial_norm,← integral_prod_mul]
  exact integral_congr_ae (ae_of_all _ fun z => by
    simp only [lastWeight,firstWeight,ContinuousMap.coe_mk,ContinuousMap.pow_apply,mul_comm])

theorem exact_row {s : List (Edge R)} (hs : ∀ e, e ∈ s) (hk : StrictAmp k)
    (hq : ∀ y, 0 < q y) :
    ∃ (u : C(Slice R, ℝ)) (hu : StrictAmp (firstWeight u)),
      ‖trial u‖^2 * ‖trial q‖^2 = costMass k ∧
      chainCost s k (lastWeight q) =
        information k (lastWeight q) - weighted k (ampLog (firstWeight u) hu) := by
  let a := hideAll s k
  let b := hideAll s (lastWeight q)
  have hp : StrictAmp b := hide_positive s (last_pos hq)
  let u : C(Slice R, ℝ) := ⟨fun x => a (x,1) / b (x,1),Continuous.div
    (by fun_prop) (by fun_prop) (fun x => (hp (x,1)).ne')⟩
  have hu : StrictAmp (firstWeight u) :=
    fun z => div_pos (hide_positive s hk (z.1,1)) (hp _)
  have he : ∀ z, a z = firstWeight u z * b z := by
    rintro ⟨x,y⟩
    change hideAll s k (x,y) = a (x,1) / b (x,1) * hideAll s (lastWeight q) (x,y)
    rw [hide_row hs k x y,hide_row hs _ x y,div_mul_cancel₀ _ (hp _).ne']
  obtain ⟨hi,hm⟩ := cost_matches hp hu he
  have ht : weighted b ((firstWeight u)^2) =
      weighted (lastWeight q) ((firstWeight u)^2) := weighted_all s _ (u^2)
  let v : C(Slice R, ℝ) := ⟨fun x => Real.log (u x),u.continuous.log fun x => (hu (x,1)).ne'⟩
  have hw : weighted a (ampLog (firstWeight u) hu) =
      weighted k (ampLog (firstWeight u) hu) := weighted_all s _ v
  refine ⟨u,hu, (weighted_split u q).symm.trans (ht.symm.trans (hm.trans (all_mass s k))),?_⟩
  rw [chain_identity s hk (last_pos hq),hi,hw]

theorem row_factor {s : List (Edge R)} (hs : ∀ e, e ∈ s) (hk : StrictAmp k)
    (hq : ∀ y, 0 < q y) :
    ∃ u : C(Slice R, ℝ), ‖trial u‖^2 * ‖trial q‖^2 = costMass k ∧
      costMass k - chainCost s k (lastWeight q) ≤ pairingMass k (lastWeight q) (firstWeight u) := by
  obtain ⟨u,hu,hm,hh⟩ := exact_row hs hk hq
  refine ⟨u,hm,?_⟩
  rw [hh]
  linarith only [entropy_lower hk (last_pos hq) hu]

#print axioms exact_row
#print axioms last_pos
#print axioms weighted_split
#print axioms row_factor
end
end GapChain.Thermal
