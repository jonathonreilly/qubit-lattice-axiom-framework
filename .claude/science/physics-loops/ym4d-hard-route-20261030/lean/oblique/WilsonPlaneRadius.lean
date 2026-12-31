import WilsonPlaneBackdrop

/-! The same spatial patch suffices for every translated cut.
Coordinates in the patch use representatives from −s through s. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Patch
open Fold Wave Split Strip Junction

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)

def withinRange (s : ℕ) (y : Site N) :=
  ∀ i, i ≠ 2 → ∃ a b : ℕ, a ≤ s ∧ b ≤ s ∧ y i = (a:ZMod N) - (b:ZMod N)

omit [NeZero N] in
theorem flip_range (s : ℕ) (y : Site N) :
    withinRange s (mirror y) ↔ withinRange s y := by
  have a (x : Site N) (h : withinRange s x) : withinRange s (mirror x) :=
    fun i d => h (axis i) (fun k => d (axis.injective (show axis i = axis 2 from k)))
  exact ⟨fun h => by simpa only [mirror_mirror] using a _ h,a _⟩

def patch (N s : ℕ) [NeZero N] : Region N :=
  mask (fun y => (y 2).val = 5 ∧ withinRange s y)
    (fun y => by rw [flip_range]; rfl)

theorem patch_at (s : ℕ) (y : Site N) :
    (patch N s).has y ↔ (y 2).val = 5 ∧ withinRange s y := by
  simp only [patch,in_mask]

theorem contained (s : ℕ) (L : Slab N) (l : L.a = 5) : (patch N s).sub (both L) := by
  intro y h
  exact (at_both L y).mpr (Or.inl (((patch_at _ _).mp h).1.trans l.symm))

theorem back {s j : ℕ} {x : Site N} (big : 6 < N) (c : central s x)
    (t : (x 2).val = time j) (y : Site N) (a : (seam N s j).E.has y) :
    (patch N s).has (-(x-Time.point 5)+y) := by
  rw [middle_at] at a
  rw [patch_at]
  constructor
  · have e : y 2 = x 2 := ZMod.val_injective _ (a.2.trans t.symm)
    rw [Pi.add_apply,Pi.neg_apply,Pi.sub_apply,e,neg_sub,sub_add_cancel]
    simp only [Time.point,Pi.single_eq_same,ZMod.val_natCast_of_lt (by omega : 5 < N)]
  intro i hi
  refine ⟨(y i).val,(x i).val,(a.1 i).2,(c i).2.le,?_⟩
  simp only [Pi.add_apply,Pi.neg_apply,Pi.sub_apply,Time.point,Pi.single_eq_of_ne hi,
    sub_zero,ZMod.natCast_zmod_val]
  abel

#print axioms patch_at
#print axioms back
end ObliqueWilson.Time.Information.Patch
