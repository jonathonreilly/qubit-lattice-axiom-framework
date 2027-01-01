import RadiusSelectedKernel

/-! Restoring the seam gives exactly the original partition function and the lag-three clover. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Seam
open LinkMirror Overlap.Two

variable {B : ℕ} (per : N = 2*B) (size : 4 ≤ B)

def fixedDensity (β : ℝ) (B : ℕ) : Fn N := fun U => weight β (fixLinks B U)
def source (U : Field G N) := clover N (Tube.above U)

theorem restored (per : N = 2*B) (s : Slots N) :
    Seam.extend β (selected B s) (reduced β B s) = fixedDensity β B := restore β per s

include per size

theorem full_mass : total (fixedDensity (N:=N) β B) = Split.Z G N β := by
  exact (fix_int per (by omega) (weight_cont ct β)
    (by intro g U; simp only [weight,action,gauge_face (su_cyclic 2 (by decide))])).symm

omit [NeZero N] in
theorem source_upper : Upper B (source (N:=N)) := by
  have m := moved_reads per (Shear.odd (N:=N)).1 (t:=1) le_rfl size
  rw [Nat.cast_one] at m
  exact ⟨(clover N).continuous.comp (move_cont _),m⟩

theorem full_pair :
    energy (fixedDensity β B) (source (N:=N)) =
      V β (clover N) 3 * Split.Z G N β := by
  let f := Columns.slide 2 (1:ZMod N) (clover N)
  have r : reads B f := (source_upper per size).h
  have eq : (∫ U, f U * f (J U) ∂law G N β) = V β (clover N) 3 := by
    have e := LinkMirror.entry β (Shear.odd (N:=N)) 1 1
    rw [Nat.cast_one] at e
    exact e
  rw [law_int ct,density_fix β per (by omega) (moved_gauge Shear.gauge_invariant _) r] at eq
  exact (div_eq_iff (Information.Z_pos G ct N β).ne').mp eq

#print axioms restored
#print axioms full_mass
#print axioms source_upper
#print axioms full_pair
end Seam
end ObliqueWilson.Time.Staple.Radius
