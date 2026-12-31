import WilsonPlaneSlab

/-! Charge the four plaquette orientations and all their translates.
Each fixed corner of a fixed orientation is used at most once. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.SlabEnergy
open Fold Information

variable {N : ℕ} [NeZero N] {G : GaugeModel} (U : Field G N)
  (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1) {a L : ℕ}
  (l : 2 ≤ a) (h : a+L < N)
include tr

theorem translated (i j : Fin 4) (ij : i < j) (d : Site N)
    (fit : ∀ x ∈ slab N a L, x-d ∈ slab N a (L+1)) :
    (∑ x : ↥(slab N a L), energy G U ⟨(x.val-d,i,j),ij⟩) ≤ bill (slab N a (L+1)) U := by
  let f : ↥(slab N a L) → Face N := fun x => ⟨(x.val-d,i,j),ij⟩
  have m : univ.image f ⊆ faces (slab N a (L+1)) := by
    intro p hp
    obtain ⟨x,_,rfl⟩ := mem_image.mp hp
    exact (member _).mpr (fit x.val x.property)
  have e : Function.Injective f := by
    intro x y z
    exact Subtype.ext (sub_left_inj.mp (congrArg (fun t => t.val.1) z : x.val-d = y.val-d))
  have b := sum_le_sum_of_subset_of_nonneg (f:=energy G U) m (fun p _ _ => (limits U tr p).1)
  rw [sum_image e.injOn] at b
  exact b

include l h in
theorem corners (i j : Fin 4) (ij : i < j) (ni : 2 ≠ i) :
    (∑ x : ↥(slab N a L), atCorner G x.val i j ij U) ≤ bill (slab N a (L+1)) U := by
  have f (x : Site N) (hx : x ∈ slab N a L) : x ∈ slab N a (L+1) := by
    rw [mem] at hx ⊢
    omega
  have b (x : Site N) (hx : x ∈ slab N a L) : x-Pi.single i 1 ∈ slab N a L := by
    simpa [mem,lag,Pi.single_eq_of_ne ni] using hx
  have c (x : Site N) (hx : x ∈ slab N a L) : x-Pi.single j 1 ∈ slab N a (L+1) := by
    have t := forward (x-Pi.single j 1) j (by omega)
    rw [sub_add_cancel] at t
    rw [mem] at hx ⊢
    omega
  have p := translated U tr i j ij (a:=a) (L:=L) 0 (by simpa using f)
  have q := translated U tr i j ij (a:=a) (L:=L) (Pi.single i 1) (fun x hx => f _ (b x hx))
  have z := translated U tr i j ij (a:=a) (L:=L) (Pi.single j 1) c
  have d := translated U tr i j ij (a:=a) (L:=L) (Pi.single i 1+Pi.single j 1)
    (fun x hx => by rw [← sub_sub]; exact c _ (b x hx))
  simp only [sub_zero] at p
  simp only [← sub_sub] at d
  simp only [atCorner,← sum_div,sum_add_distrib]
  linarith only [p,q,z,d]

omit [NeZero N] in
theorem mark_energy (x : Site N) :
    mark G x U * mark G x U ≤ 4 * (sides G x false U + sides G x true U) := by
  have b (z : Bool) : 0 ≤ sides G x z U ∧ sides G x z U ≤ 4 := by
    have t := tilt_bounds G tr x z U
    unfold tilt at t
    constructor <;> linarith
  obtain ⟨p,u⟩ := b false
  obtain ⟨q,v⟩ := b true
  unfold mark
  nlinarith

include l h in
theorem all_marks :
    (∑ x : ↥(slab N a L), mark G x.val U * mark G x.val U) ≤ 16 * bill (slab N a (L+1)) U := by
  refine (sum_le_sum fun x _ => mark_energy U tr x.val).trans ?_
  simp only [sides,Bool.false_eq_true,↓reduceIte,← mul_sum,sum_add_distrib]
  linarith only [corners U tr l h 0 2 (by decide) (by decide),corners U tr l h 0 3 (by decide) (by decide),
    corners U tr l h 1 2 (by decide) (by decide),corners U tr l h 1 3 (by decide) (by decide)]

#print axioms translated
#print axioms corners
#print axioms all_marks
end ObliqueWilson.Time.SlabEnergy
