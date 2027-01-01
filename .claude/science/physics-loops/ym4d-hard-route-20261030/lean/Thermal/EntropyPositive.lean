import Thermal.EntropyBound

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}
variable {k q : PairFn (Slice R)}

theorem weighted_one (k : PairFn (Slice R)) : weighted k 1 = costMass k := by
  simp only [weighted,costMass,mass2,ContinuousMap.one_apply,mul_one,boundaryLaw]

theorem hidden_mass (e : Edge R) (k : PairFn (Slice R)) :
    costMass (hidden e k) = costMass k := by
  rw [← weighted_one,← weighted_one k]
  exact weighted_erase e k (fun _ _ => rfl)

theorem all_mass (s : List (Edge R)) (k : PairFn (Slice R)) :
    costMass (hideAll s k) = costMass k := by
  induction s generalizing k with
  | nil => rfl
  | cons e s ih => rw [hideAll,ih,hidden_mass]

theorem link_nonneg (e : Edge R) (hk : StrictAmp k) (hq : StrictAmp q) :
    0 ≤ linkInformation e k q := by
  let w : PairFn (Slice R) := ⟨fun z => hidden e k z / hidden e q z,
    (hidden e k).continuous.div (hidden e q).continuous (fun z => (hidden_pos e hq z).ne')⟩
  have hw : StrictAmp w := fun z => div_pos (hidden_pos e hk z) (hidden_pos e hq z)
  have hf : FixedAt e w := by
    intro g z
    simp only [w,ContinuousMap.coe_mk,hidden_fixed _ _ g z]
  obtain ⟨hi,hm⟩ := cost_matches (k := hidden e k) (hidden_pos e hq) hw
    (fun z => (div_mul_cancel₀ _ (hidden_pos e hq z).ne').symm)
  rw [weighted_erase e k (show FixedAt e (ampLog w hw) by
    intro g z; simp only [ampLog,ContinuousMap.coe_mk,hf g z])] at hi
  rw [weighted_erase e q (show FixedAt e (w^2) by
    intro g z; simp only [ContinuousMap.pow_apply,hf g z]),hidden_mass] at hm
  rw [erase_step e hk hq,hi]
  refine le_trans ?_ (entropy_lower hk hq hw)
  linarith only [hm,pairing_le k q w]

theorem chain_nonneg (s : List (Edge R)) (hk : StrictAmp k) (hq : StrictAmp q) :
    0 ≤ chainCost s k q := by
  induction s generalizing k q with
  | nil => exact le_rfl
  | cons e s ih =>
    exact add_nonneg (link_nonneg e hk hq) (ih (hidden_pos e hk) (hidden_pos e hq))

#print axioms weighted_one
#print axioms hidden_mass
#print axioms all_mass
#print axioms link_nonneg
#print axioms chain_nonneg
end
end GapChain.Thermal
