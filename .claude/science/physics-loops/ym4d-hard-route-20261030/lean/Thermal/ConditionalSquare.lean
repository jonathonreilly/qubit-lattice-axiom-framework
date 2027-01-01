import Thermal.SquareErase
import Thermal.Recouple

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section

variable {R : Box} {k p : PairFn (Slice R)}

def reweight (e : Edge R) (k p : PairFn (Slice R)) (hp : StrictAmp p) :
    PairFn (Slice R) :=
  ⟨fun z => hidden e k z * p z / hidden e p z,
    ((hidden e k).continuous.mul p.continuous).div (hidden e p).continuous
      (fun z => (hidden_pos e hp z).ne')⟩

theorem reweight_pos (e : Edge R) (hk : StrictAmp k) (hp : StrictAmp p) :
    StrictAmp (reweight e k p hp) :=
  fun z => div_pos (mul_pos (hidden_pos e hk z) (hp z)) (hidden_pos e hp z)

theorem reweight_same (e : Edge R) (hk : StrictAmp k) : reweight e k k hk = k := by
  ext z
  exact mul_div_cancel_left₀ (k z) (hidden_pos e hk z).ne'

theorem reweight_front (f e : Edge R) (hk : StrictAmp k) (hp : StrictAmp p)
    (hf : finalOnly p) :
    front f (reweight e k p hp) = reweight e (front f k) p hp := by
  let w : PairFn (Slice R) := ⟨fun z => p z / hidden e p z,
    p.continuous.div (hidden e p).continuous (fun z => (hidden_pos e hp z).ne')⟩
  have hw : StrictAmp w := fun z => div_pos (hp z) (hidden_pos e hp z)
  have hu (a : PairFn (Slice R)) : reweight e a p hp = w * hidden e a := by
    ext z
    simp only [reweight,w,ContinuousMap.mul_apply,ContinuousMap.coe_mk]
    ring
  have ht : finalOnly (hidden e p) := hide_final [e] hf
  have hg : FirstFixed f w := by
    intro g z
    change p ((put f g z).2,z.1) / hidden e p ((put f g z).2,z.1) =
      p (z.2,z.1) / hidden e p (z.2,z.1)
    rw [hf,ht,hf z.2,ht z.2]
  have he : front f (w*hidden e k) = w * front f (hidden e k) :=
    congrArg reverseEnds (pull_fixed f (reverse_pos (hidden_pos e hk)) (reverse_pos hw) hg)
  rw [hu,hu,he,front_hidden f e hk]

theorem triangle_flip (k p : PairFn (Slice R)) :
    triangleCost (reverseEnds k) (reverseEnds p) = triangleCost k p :=
  integral_prod_swap (fun z => triangleValue (k z) (p z))

theorem error_flip (k p : PairFn (Slice R)) :
    amplitudeError (reverseEnds k) (reverseEnds p) = amplitudeError k p :=
  integral_prod_swap (fun z => (k z - p z)^2)

theorem square_front (f e : Edge R) (hk : StrictAmp k) (hp : StrictAmp p) (hf : finalOnly p) :
    triangleCost k (reweight e k p hp) ≤
      triangleCost (front f k) (reweight e (front f k) p hp) +
        4 * amplitudeError k (recoupled f e k hk) := by
  have he := reweight_front f e hk hp hf
  have ht : triangleCost (front f k) (front f (reweight e k p hp)) =
      triangleCost (hidden f (reverseEnds k)) (hidden f (reverseEnds (reweight e k p hp))) :=
    triangle_flip (hidden f (reverseEnds k)) (hidden f (reverseEnds (reweight e k p hp)))
  rw [← he,ht,← triangle_flip k,← error_flip k]
  refine triangle_step f (reverse_pos hk) (reverse_pos (reweight_pos e hk hp)) ?_
  intro z
  change recoupled f e k hk z.swap = front f k z.swap * reweight e k p hp z.swap /
    front f (reweight e k p hp) z.swap
  rw [he]
  simp only [recoupled,reweight,ContinuousMap.coe_mk]
  have ha := hp z.swap
  have hb := hidden_pos e hp z.swap
  have hc := hidden_pos e (front_pos f hk) z.swap
  field_simp

#print axioms reweight_pos
#print axioms reweight_same
#print axioms reweight_front
#print axioms triangle_flip
#print axioms error_flip
#print axioms square_front
end
end GapChain.Thermal
