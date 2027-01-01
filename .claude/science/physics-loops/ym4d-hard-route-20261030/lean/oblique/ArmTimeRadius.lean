import ArmFootprint

/-! Exponential comparison weights depend only on the time
coordinate. They dominate one on the three target slices. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

namespace Mixing
open ObliqueWilson.Local

def temporal (N : ℕ) [NeZero N] : Depth N where
  r x := radius (x 2)
  stable _ := rfl
  origin := by simp [radius]
  near x a := by
    rcases Slab.inc x a with h|h <;> rw [h]
    · omega
    · exact radius_step _
  face x a b := by
    have p := radius_step (x 2)
    rcases Slab.inc x a with ha|ha <;> rcases Slab.inc x b with hb|hb <;>
      rw [ha,hb] <;> omega

theorem length {t : ℕ} (ok : 2*t ≤ N) :
    (temporal N).r (Time.point t) = t := by
  have := NeZero.pos N
  change radius ((Pi.single 2 (t:ZMod N) : Site N) 2) = t
  rw [Pi.single_eq_same,radius,ZMod.val_natCast,Nat.mod_eq_of_lt (by omega)]
  omega

theorem keep {f : Obs G N} (h : f ∈ oddSlab) (t : ℕ) (i : Site N)
    (small : Local.price (temporal N) (Time.point t) i < 1)
    (U V : Field G N) : slide 2 (t:ZMod N) f (put i U V) = slide 2 (t:ZMod N) f U := by
  have u := price_inside _ _ _ small
  have k : radius (i 2) + 2 < radius (t:ZMod N) := by
    simpa [temporal,Time.point] using u
  apply h.1
  intro x hx
  change put i U V (Time.point t + x) = U (Time.point t + x)
  apply if_neg
  intro e
  rw [← e,Time.point,Pi.add_apply,Pi.single_eq_same] at k
  rcases hx with a|a|a <;> rw [a] at k
  · have q := radius_step ((t:ZMod N) + -1)
    rw [neg_add_cancel_right] at q
    omega
  · rw [add_zero] at k
    omega
  · have := radius_step (t:ZMod N)
    omega

#print axioms temporal
#print axioms length
#print axioms keep
end Mixing
end Arm
end ObliqueWilson.Time.Shear.Ward
