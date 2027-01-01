import ArmGram

/-! Spatial reflections preserve the three-plane support and
the quadratic form from reflection in time. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

variable (i : Fin 4) (a : i ≠ 2)

def turnBack : Module.End ℝ (Obs G N) where
  toFun f := ⟨fun U => f (Ward.mirror i U),
    f.continuous.comp ((field_cont i).comp (Wall.rev_cont.comp (field_cont i)))⟩
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

omit [NeZero N] in
theorem mirror_link (U : Field G N) (x : Site N) (k : Fin 4) :
    Ward.mirror i U x k = if k = i then (U (flip i x - Pi.single i 1) k)⁻¹
      else U (flip i x) k := by
  have e : swap i k = 2 ↔ k = i := by
    rw [← swap_self i,(swap i).injective.eq_iff]
  have d (y : Site N) : Columns.site i (y-Pi.single 2 1) =
      Columns.site i y - Pi.single i 1 := by
    change Columns.site i y - Columns.site i (Pi.single 2 1) = _
    rw [site_single,swap_two]
  simp only [Ward.mirror,Columns.field,Time.reflect,invert,perm,e,swap_swap]
  split_ifs
  · rw [d]; rfl
  · rfl

omit [NeZero N] in
theorem mirror_twice (f : Obs G N) : turnBack i (turnBack i f) = f := by
  ext U
  change f (Ward.mirror i (Ward.mirror i U)) = _
  simp [Ward.mirror]

theorem switched (h f : Obs G N) :
    bil β h (turnBack i f) = bil β (turnBack i h) f := by
  have e : bil β (turnBack i h) (turnBack i (turnBack i f)) = bil β h (turnBack i f) :=
    mirror_int β i (fun U => turnBack i f U * h U)
  rwa [mirror_twice,eq_comm] at e

include a
omit [NeZero N] in
theorem mirror_time (x : Site N) : flip i x 2 = x 2 := by
  simp [flip,Columns.site,rev,a]

omit [NeZero N] in
theorem mirror_near {f : Obs G N} (h : near f) : near (turnBack i f) := by
  intro U V e
  apply h (Ward.mirror i U) (Ward.mirror i V)
  intro x hx
  have p := e (flip i x) (by rwa [mirror_time i a])
  have r := e (flip i x - Pi.single i 1) (by simpa [mirror_time i a,Ne.symm a] using hx)
  funext k
  simp only [mirror_link,p,r]

omit [NeZero N] in
theorem mirror_slide (z : ZMod N) (f : Obs G N) :
    turnBack i (slide 2 z f) = slide 2 z (turnBack i f) := by
  have e : flip i (Pi.single 2 z) = Pi.single 2 z := by
    change Columns.site i (rev 0 (Columns.site i (Pi.single 2 z))) = _
    rw [site_single,swap_two,show rev 0 (Pi.single i z) = Pi.single i z by
      funext k; by_cases h : k = 2 <;> simp [rev,h,Ne.symm a],site_single,swap_self]
  ext U
  change f (Fold.move _ (Ward.mirror i U)) = f (Ward.mirror i (Fold.move _ U))
  rw [mirror_move,e]

omit [NeZero N] in
theorem mirror_theta (f : Obs G N) :
    theta 0 (turnBack i f) = turnBack i (theta 0 f) := by
  ext U
  change f (Ward.mirror i (Time.reflect 0 U)) = f (Time.reflect 0 (Ward.mirror i U))
  apply congrArg f
  funext x k
  have p : flip i (rev 0 x) = rev 0 (flip i x) := by
    funext j
    by_cases b : j = 2
    · rw [b,mirror_time i a]; simp [rev,mirror_time i a]
    by_cases c : swap i j = 2 <;> simp [flip,Columns.site,rev,b,c,a]
  have r : flip i (rev 0 x-Pi.single 2 1) = rev 0 (flip i x) - Pi.single 2 1 := by
    rw [← p]
    funext j
    by_cases b : j = 2
    · simp [b,mirror_time i a]
    by_cases c : swap i j = 2 <;> simp [flip,Columns.site,rev,b,c,a]
  by_cases v : k = 2
  · simp [mirror_link,Time.reflect,invert,perm,v,Ne.symm a,r]
  by_cases w : k = i <;> simp [mirror_link,Time.reflect,invert,perm,v,w,a,p,Time.across_sub _ _ a]

theorem mirror_gram (t : ℕ) (f : Obs G N) : gram β t (turnBack i f) = gram β t f := by
  rw [gram,← mirror_slide i a,mirror_theta i a,← switched,mirror_twice]
  rfl

#print axioms mirror_near
#print axioms mirror_theta
#print axioms mirror_gram
end Arm
end ObliqueWilson.Time.Shear.Ward
