import RadiusAnyRate

/-! The site reflection already gives a positive form one time unit from the wall. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace ReturnPath
open Local

variable {B i j : ℕ} (per : N = 2*B) (h : f ∈ oddSlab)

theorem site_entry (h : f ∈ oddSlab) (i j : ℕ) :
    bil β (theta 0 (slide 2 (i:ZMod N) f)) (slide 2 (j:ZMod N) f) = V β f (i+j) := by
  have e (r : ZMod N) : theta 0 (slide 2 r f) = slide 2 (-r) (theta 0 f) := by
    ext U
    apply congrArg f
    funext x k
    have z : Time.rev 0 (Pi.single 2 r + x) = Pi.single 2 (-r) + Time.rev 0 x := by
      funext l
      by_cases a : l = 2 <;> simp [Time.rev,a,add_comm]
    by_cases a : k = 2 <;> simp [Fold.move,Time.reflect,invert,perm,z,a,add_sub_assoc]
  rw [e,h.2,mul_zero,slide_zero,map_neg,Columns.sym,map_neg,Columns.sym,slide_pair,V]
  congr 2
  push_cast
  ring

include per h

theorem even_pos (lo : 1 ≤ i) (hi : i+3 ≤ B) : 0 ≤ V β f (2*i) := by
  rw [two_mul,← site_entry β h]
  have u : Wall.reads B (slide 2 (i:ZMod N) f) := fun U W e =>
    LinkMirror.moved_reads per h.1 lo hi U W (fun x k a => e x k (Or.inl a.1))
  exact Wall.positive β per u (slide 2 (i:ZMod N) f).continuous

theorem even_mid (li : 1 ≤ i) (ui : i+3 ≤ B) (lj : 1 ≤ j) (uj : j+3 ≤ B) :
    V β f (i+j)^2 ≤ V β f (2*i) * V β f (2*j) := by
  rw [mul_comm]
  apply Orbit.quad (even_pos β per h lj uj)
  intro z
  let a := slide 2 (i:ZMod N) f
  let b := slide 2 (j:ZMod N) f
  have u : Wall.reads B (a - z • b) := by
    intro U W e
    have d : ∀ x k, LinkMirror.active B x k → U x k = W x k :=
      fun x k l => e x k (Or.inl l.1)
    simp only [a,b,ContinuousMap.sub_apply,ContinuousMap.smul_apply,
      LinkMirror.moved_reads per h.1 li ui U W d,LinkMirror.moved_reads per h.1 lj uj U W d]
  have m : 0 ≤ bil β (theta 0 a - z • theta 0 b) (a - z • b) :=
    Wall.positive β per u (a - z • b).continuous
  rw [map_sub,map_smul,Columns.sym β _ a,Columns.sym β _ b,map_sub,map_sub,map_smul,
    map_smul] at m
  simp only [smul_eq_mul,a,b,Columns.sym β (slide 2 _ f) (theta 0 _),site_entry β h,add_comm j i,
    ← two_mul] at m
  linarith only [m]

#print axioms site_entry
#print axioms even_pos
#print axioms even_mid
end ReturnPath
end ObliqueWilson.Time.Staple.Radius
