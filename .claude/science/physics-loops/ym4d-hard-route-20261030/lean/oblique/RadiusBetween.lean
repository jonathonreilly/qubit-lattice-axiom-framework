import RadiusSeams

/-! Reflection about the two cuts. On temporal links
the origin shifts by a further time step. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace LinkMirror
open Overlap.Two

def flipSite (x : Site N) := Time.rev 0 x - Pi.single 2 1
def J (U : Field G N) := Time.reflect 0 (Fold.move (-(Pi.single 2 1)) U)

omit [NeZero N] in
theorem at_link (U : Field G N) (x : Site N) (i : Fin 4) :
    J U x i = if i = 2 then (U (flipSite x - Pi.single 2 1) i)⁻¹
      else U (flipSite x) i := by
  by_cases h : i = 2
  · simp only [J,Time.reflect,invert,perm,h,↓reduceIte,Fold.move,flipSite,sub_eq_add_neg]
    rw [add_comm (-Pi.single 2 1)]
  simp only [J,Time.reflect,invert,perm,h,↓reduceIte,Fold.move,flipSite,sub_eq_add_neg]
  rw [add_comm]

theorem time_val (x : Site N) : (flipSite x 2).val = N-1-(x 2).val := by
  simp [flipSite,Time.rev,Shear.Wall.val_back]

theorem back_val (x : Site N) :
    ((flipSite x - Pi.single 2 1 : Site N) 2).val =
      if (x 2).val + 1 = N then N-1 else N-2-(x 2).val := by
  have h := (x 2).val_lt
  by_cases e : (x 2).val + 1 = N
  · have z : flipSite x 2 = 0 := by
      have a : (flipSite x 2).val = 0 := by rw [time_val]; omega
      simpa using a
    rw [if_pos e,Pi.sub_apply,Pi.single_eq_same,z,zero_sub]
    simpa using (Shear.Wall.val_back (0:ZMod N))
  rw [if_neg e,Pi.sub_apply,Pi.single_eq_same]
  have z : (1 : ZMod N).val = 1 := by
    simpa only [Nat.cast_one] using ZMod.val_natCast_of_lt (n:=N) (show 1 < N by omega)
  rw [ZMod.val_sub (by rw [time_val,z]; omega),time_val,z]
  omega

omit [NeZero N] in
theorem J_cont : Continuous (J (N:=N)) :=
  Shear.Wall.rev_cont.comp (move_cont _)

theorem J_int {F : Field G N → ℝ} (c : Continuous F) :
    (∫ U, F (J U) ∂base G N) = ∫ U, F U ∂base G N := by
  have h : MeasurePreserving J (base G N) (base G N) :=
    (invert_pres.comp (perm_pres 0)).comp (move_pres _)
  exact (integral_map h.measurable.aemeasurable c.aestronglyMeasurable).symm.trans
    (by rw [h.map_eq])

#print axioms at_link
#print axioms time_val
#print axioms back_val
#print axioms J_int
end LinkMirror
end ObliqueWilson.Time.Staple.Radius
