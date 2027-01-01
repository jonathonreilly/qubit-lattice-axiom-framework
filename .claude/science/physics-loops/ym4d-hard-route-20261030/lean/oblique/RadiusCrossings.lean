import RadiusInteriors

/-! Evaluate a crossing plaquette after fixing the
temporal links. The two possible orders of the directions
give the same inner product. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace LinkMirror
open Overlap.Two

variable {B : ℕ}

def lateral (p : Face N) : Fin 4 :=
  if p.val.2.1 = 2 then p.val.2.2 else p.val.2.1

omit [NeZero N] in
theorem spatial (p : Face N) : lateral p ≠ 2 := by
  obtain ⟨⟨x,i,j⟩,h⟩ := p
  change i < j at h
  by_cases a : i = 2
  · subst i
    exact h.ne'
  simp [lateral,a]

omit [NeZero N] in
theorem next_fixed {x : Site N} (h : seam B x) {i : Fin 4} (a : i ≠ 2) (U : Field G N) :
    fixLinks B U (x + Pi.single i 1) 2 = 1 := by
  have b : seam B (x + Pi.single i 1) := by simpa [seam,Ne.symm a] using h
  simp [fixLinks,mix,keep,b]

theorem across_trace (per : N = 2*B) (p : Face N) (h : crosses B p) (U : Field G N) :
    YangMills.Wilson.energy G (fixLinks B U) p =
      1 - TraceApprox.inner (U p.val.1 (lateral p)) (U (flipSite p.val.1) (lateral p)) := by
  have z := (frozen per _ h.2 U).1
  rw [exchange per _ h.2]
  obtain ⟨⟨x,i,j⟩,k⟩ := p
  change i < j at k
  change fixLinks B U x 2 = 1 at z
  have b : seam B x := h.2
  rcases (show i = 2 ∨ j = 2 from h.1) with r|r
  · subst i
    simp only [YangMills.Wilson.energy,lateral,↓reduceIte,z,next_fixed b k.ne' U,
      inv_one,one_mul,mul_one]
    rw [su_cyclic 2 (by decide)]
    simp [fixLinks,mix,keep,k.ne']
    rfl
  subst j
  simp only [YangMills.Wilson.energy,lateral,k.ne,↓reduceIte,z,next_fixed b k.ne U,
    inv_one,mul_one]
  rw [su_cyclic 2 (by decide)]
  simp [fixLinks,mix,keep,k.ne]
  exact TraceApprox.symmetric (U (x + Pi.single 2 1) i) (U x i)

#print axioms spatial
#print axioms next_fixed
#print axioms across_trace
end LinkMirror
end ObliqueWilson.Time.Staple.Radius
