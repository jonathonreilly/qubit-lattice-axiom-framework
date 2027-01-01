import Thermal.SwapBound

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section

variable {R : Box}

variable {k : PairFn (Slice R)}

/-- Relative mass after integrating both marked values. -/
def copyShare (f e : Edge R) (hk : StrictAmp k) (q : PairFn (Slice R)) :
    PairFn (Slice R) :=
  ⟨fun z => hidden e (front f q) z ^ 2 / hidden e (front f k) z ^ 2,
    ((hidden e (front f q)).continuous.pow 2).div ((hidden e (front f k)).continuous.pow 2)
      (fun z => (sq_pos_of_pos (hidden_pos e (front_pos f hk) z)).ne')⟩

theorem share_mass (f e : Edge R) (hk : StrictAmp k) (q : PairFn (Slice R)) :
    weighted (hidden e k) (copyShare f e hk q) = costMass q := by
  have hb : FirstFixed f (copyShare f e hk q) := by
    intro g z
    have he (p : PairFn (Slice R)) :
        hidden e (front f p) (put f g z).swap = hidden e (front f p) z.swap :=
      first_stays f e (front_fixed f p) g z
    simp only [copyShare,reverseEnds,ContinuousMap.coe_mk,he]
  have hm (p : PairFn (Slice R)) : costMass (front f p) = costMass p := by
    rw [← weighted_one,← weighted_one p]
    exact weighted_front f p (fun _ _ => rfl)
  rw [← weighted_front f (hidden e k) hb,front_hidden f e hk,
    ← hm q,← hidden_mass e (front f q)]
  exact integral_congr_ae (ae_of_all _ fun z => mul_div_cancel₀ _
    (sq_pos_of_pos (hidden_pos e (front_pos f hk) z)).ne')

#print axioms share_mass
end
end GapChain.Thermal
