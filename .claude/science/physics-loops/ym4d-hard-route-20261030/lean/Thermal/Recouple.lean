import Thermal.PairCost

/-! For fixed values of all remaining links replace the two-link
density by the product of its two conditional marginals. -/

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}
variable {k w : PairFn (Slice R)}

theorem pull_fixed (e : Edge R) (hk : StrictAmp k) (hw : StrictAmp w) (hf : FixedAt e w) :
    hidden e (w*k) = w * hidden e k := by
  have hp : StrictAmp (w*k) := fun z => mul_pos (hw z) (hk z)
  ext z
  rw [ContinuousMap.mul_apply]
  apply (sq_eq_sq₀ (hidden_pos e hp z).le (mul_pos (hw z) (hidden_pos e hk z)).le).mp
  rw [hidden_square,mul_pow,hidden_square,← integral_const_mul]
  exact integral_congr_ae (ae_of_all _ fun g => by simp only [ContinuousMap.mul_apply,hf g z,mul_pow])

def recoupled (f e : Edge R) (k : PairFn (Slice R)) (hk : StrictAmp k) : PairFn (Slice R) :=
  ⟨fun z => hidden e k z * front f k z / hidden e (front f k) z,
    ((hidden e k).continuous.mul (front f k).continuous).div
      (hidden e (front f k)).continuous fun z => (hidden_pos e (front_pos f hk) z).ne'⟩

theorem recoupled_pos (f e : Edge R) (hk : StrictAmp k) :
    StrictAmp (recoupled f e k hk) :=
  fun z => div_pos (mul_pos (hidden_pos e hk z) (front_pos f hk z))
    (hidden_pos e (front_pos f hk) z)

theorem recoupled_end (f e : Edge R) (hk : StrictAmp k) :
    hidden e (recoupled f e k hk) = hidden e k := by
  have hp := hidden_pos e (front_pos f hk)
  let w : PairFn (Slice R) := ⟨fun z => hidden e k z / hidden e (front f k) z,
    (hidden e k).continuous.div (hidden e (front f k)).continuous (fun z => (hp z).ne')⟩
  have hw : StrictAmp w := fun z => div_pos (hidden_pos e hk z) (hp z)
  have hf : FixedAt e w := by
    intro g z
    simp only [w,ContinuousMap.coe_mk,hidden_fixed e _ g z]
  have he : recoupled f e k hk = w * front f k := by
    ext z
    exact (div_mul_eq_mul_div _ _ _).symm
  rw [he,pull_fixed e (front_pos f hk) hw hf]
  ext z
  exact div_mul_cancel₀ _ (hp z).ne'

theorem recoupled_front (f e : Edge R) (hk : StrictAmp k) :
    front f (recoupled f e k hk) = front f k := by
  have hp := hidden_pos e (front_pos f hk)
  let w : PairFn (Slice R) := ⟨fun z => front f k z / hidden e (front f k) z,
    (front f k).continuous.div (hidden e (front f k)).continuous (fun z => (hp z).ne')⟩
  have hw : StrictAmp w := fun z => div_pos (front_pos f hk z) (hp z)
  have hf : FirstFixed f w := by
    intro g z
    have ha : front f k (put f g z).swap = front f k z.swap := front_fixed f k g z
    have hb : hidden e (front f k) (put f g z).swap = hidden e (front f k) z.swap :=
      first_stays f e (front_fixed f k) g z
    simp only [reverseEnds,w,ContinuousMap.coe_mk,ha,hb]
  have he : recoupled f e k hk = w * hidden e k := by
    ext z
    simp only [recoupled,w,ContinuousMap.coe_mk,ContinuousMap.mul_apply]
    ring
  have hu : front f (w*hidden e k) = w * front f (hidden e k) :=
    congrArg reverseEnds (pull_fixed f (reverse_pos (hidden_pos e hk)) (reverse_pos hw) hf)
  rw [he,hu,front_hidden f e hk]
  ext z
  exact div_mul_cancel₀ _ (hp z).ne'

theorem pair_exact (f e : Edge R) (hk : StrictAmp k) :
    pairCost f e k = information k (recoupled f e k hk) := by
  refine integral_congr_ae (ae_of_all _ fun z => ?_)
  simp only [logDist,recoupled,ContinuousMap.coe_mk,
    Real.log_div (mul_pos (hidden_pos e hk z) (front_pos f hk z)).ne'
      (hidden_pos e (front_pos f hk) z).ne',
    Real.log_mul (hidden_pos e hk z).ne' (front_pos f hk z).ne']
  ring

#print axioms pull_fixed
#print axioms recoupled_pos
#print axioms recoupled_end
#print axioms recoupled_front
#print axioms pair_exact
end
end GapChain.Thermal
