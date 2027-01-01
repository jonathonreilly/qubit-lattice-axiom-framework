import RadiusMaximum

/-! An explicit finite-volume rate for the static test.
Use any set of sites outside of which the function is
already determined by its pin. The constant depends on that
set rather than the number of sites in the full lattice. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Spatial
open Response.Screen
open Sweep

namespace Links
open Overlap.Two
variable {a j : ℕ} {v : Obs G N}

def plane (N : ℕ) [NeZero N] (j : ℕ) :=
  (univ : Finset (Site N)).filter fun x => (x 2).val = j

def perSite (N : ℕ) [NeZero N] (j : ℕ) := (chargeFor β (plane N j))⁻¹

theorem positive : 0 < perSite β N j := inv_pos.mpr (chargeFor_pos β _)

variable (ne : a ≠ j) (m : neutral j v) (h : spatialTest a j v) (hn : 2 ≤ N)
include ne m h hn

theorem detect (D : Finset (Site N)) (d : ∀ x ∈ D, (x 2).val = j)
    (b : (planes N {a}).reads (avg D v)) :
    ∃ w : Trial N, w.pinned a j ∧
      spread β a v ≤ chargeFor β D * (2*w.gain β v - w.cost β) := by
  obtain ⟨w,p,_,t⟩ := Links.compare β h hn ne m
  exact ⟨w,p,(Strip.optimal β _ v _ b).trans (t D d)⟩

theorem full :
    ∃ w : Trial N, w.pinned a j ∧
      perSite β N j * spread β a v ≤ 2*w.gain β v - w.cost β := by
  let D := plane N j
  have b : (planes N {a}).reads (avg D v) := by
    apply retained D h
    · intro x u
      exact (Strip.has _ _).mpr (mem_singleton.mpr u)
    intro x u k
    exact (k (mem_filter.mpr ⟨mem_univ _,u⟩)).elim
  obtain ⟨w,p,e⟩ := detect β ne m h hn D (fun x k => (mem_filter.mp k).2) b
  exact ⟨w,p,(inv_mul_le_iff₀ (chargeFor_pos β D)).mpr e⟩

omit m h in
theorem finite {δ : ℝ} (nn : 0 ≤ δ) : Strength β N a j (perSite β N j) δ := by
  intro v u k _ _
  obtain ⟨w,p,t⟩ := full β ne u k hn
  exact ⟨w,p,(mul_le_mul_of_nonneg_left (sub_le_self _ nn) (positive β).le).trans t⟩

#print axioms positive
#print axioms detect
#print axioms full
#print axioms finite
end Links
end Spatial
end ObliqueWilson.Time.Staple.Radius
