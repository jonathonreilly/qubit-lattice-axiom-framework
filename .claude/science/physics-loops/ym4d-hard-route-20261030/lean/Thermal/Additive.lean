import Thermal.Interaction

/-! Remove arbitrary one-link terms before estimating a
conditional two-link interaction. -/

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}
variable {k p a b : PairFn (Slice R)}

theorem weighted_add (k u v : PairFn (Slice R)) :
    weighted k (u+v) = weighted k u + weighted k v := by
  have hi (w : PairFn (Slice R)) : Integrable (fun z => k z^2*w z) (boundaryLaw R) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  simp only [weighted,ContinuousMap.add_apply,mul_add,integral_add (hi _) (hi _)]

theorem weighted_match (f e : Edge R) (hk : StrictAmp k)
    (ha : FixedAt e a) (hb : FirstFixed f b) :
    weighted k (a+b) = weighted (recoupled f e k hk) (a+b) := by
  rw [weighted_add,weighted_add,← weighted_erase e k ha,← weighted_front f k hb,
    ← weighted_erase e (recoupled f e k hk) ha,← weighted_front f (recoupled f e k hk) hb,
    recoupled_end,recoupled_front]

theorem pair_energy (f e : Edge R) (hk : StrictAmp k)
    (ha : FixedAt e a) (hb : FirstFixed f b) :
    pairCost f e k ≤ errorEnergy k (recoupled f e k hk) hk (a+b) := by
  rw [pair_exact f e hk]
  apply interaction_bound hk (recoupled_pos f e hk)
  let u := a - ampLog (hidden e k) (hidden_pos e hk) + ContinuousMap.const _ (1/2)
  let v := b - ampLog (front f k) (front_pos f hk) +
    ampLog (hidden e (front f k)) (hidden_pos e (front_pos f hk))
  have he : a + b - ampLog (recoupled f e k hk) (recoupled_pos f e hk) +
      ContinuousMap.const _ (1/2) = u + v := by
    ext z
    simp only [u,v,ContinuousMap.add_apply,ContinuousMap.sub_apply,ampLog,recoupled,
      ContinuousMap.coe_mk,Real.log_div (mul_pos (hidden_pos e hk z) (front_pos f hk z)).ne'
        (hidden_pos e (front_pos f hk) z).ne',
      Real.log_mul (hidden_pos e hk z).ne' (front_pos f hk z).ne']
    ring
  rw [he]
  apply weighted_match
  · intro g z
    simp only [u,ContinuousMap.add_apply,ContinuousMap.sub_apply,ampLog,ContinuousMap.coe_mk,
      ContinuousMap.const_apply,ha g z,hidden_fixed e _ g z]
  · intro g z
    have ht : b (put f g z).swap = b z.swap := hb g z
    have hu : front f k (put f g z).swap = front f k z.swap := front_fixed f k g z
    have hv : hidden e (front f k) (put f g z).swap = hidden e (front f k) z.swap :=
      first_stays f e (front_fixed f k) g z
    simp only [v,reverseEnds,ContinuousMap.add_apply,ContinuousMap.sub_apply,ampLog,
      ContinuousMap.coe_mk,ht,hu,hv]

#print axioms weighted_add
#print axioms weighted_match
#print axioms pair_energy
end
end GapChain.Thermal
