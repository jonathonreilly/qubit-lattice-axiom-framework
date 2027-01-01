import RadiusStripPlane

/-! Use the permutation of axes on both sides of the line estimate, with no restriction on plaquette orientation. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Board
open Columns
variable {B : ℕ}

variable (j : Fin 4)

theorem turn_lm (f : Field G N → ℝ) :
    lm β (fun U => f (field j U)) = lm β f :=
  congrArg Real.log (rename_int β j (fun U => Real.exp (f U)))

omit [NeZero N] in
theorem turn_tile (p : Face N) (t : ZMod N) (U : Field G N) :
    tile (renamed j p) t U = energy G (field j U) (addSite (Pi.single j t) p) := by
  rw [rename_energy,tile]
  apply congrArg (YangMills.Wilson.energy G U)
  apply Subtype.ext
  simp only [renamed,shiftAt,addSite,site_add,site_single,swap_self]

theorem axis_bound {ι : Type} (s : Finset ι) (p : ι → Face N) (c : ℝ)
    (per : N = 2*B) (h : ∀ i ∈ s, (p i).val.1 j = 0) (cp : 0 ≤ c) :
    (N:ℝ) * lm β (fun U => c * ∑ i ∈ s, energy G U (p i)) ≤
      lm β (fun U => (2*c) * ∑ t : ZMod N, ∑ i ∈ s,
        energy G U (addSite (Pi.single j t) (p i))) := by
  have a (i) (hi : i ∈ s) : (renamed j (p i)).val.1 2 = 0 := by
    simp only [renamed,Columns.site,swap_two,h i hi]
  have t := plane_bound β s (fun i => renamed j (p i)) c per a cp
  rw [← turn_lm β j (fun U => c * ∑ i ∈ s, energy G U (p i)),
      ← turn_lm β j (fun U => (2*c) * ∑ t : ZMod N, ∑ i ∈ s,
        energy G U (addSite (Pi.single j t) (p i)))]
  simp only [turn_tile] at t
  simpa only [rename_energy] using t

#print axioms turn_lm
#print axioms turn_tile
#print axioms axis_bound
end Board
end ObliqueWilson.Time.Staple.Radius
