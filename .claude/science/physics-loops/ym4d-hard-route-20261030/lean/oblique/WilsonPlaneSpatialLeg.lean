import WilsonPlaneContract

/-! The magnetic factors live on the smallest nontrivial patch. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Tangent
open Fold Wave Information Information.Junction Information.Patch Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N]

variable (L : Slab N) (l : L.a = 5) {s : ℕ} (sp : 1 ≤ s)
  (i : Fin 4) (hi : i < 2) (j : Fin 3)

include l sp in
theorem spatial_reads : (patch N s).reads (spatialComponent j i N hi) := by
  let x : Site N := Time.point 5
  have h : (x 2).val = 5 := point_time L l
  intro U V
  let W := (patch N s).join U V
  have a (y : Site N) (z : y ∈ Local.dst x) (t : (y 2).val = 5) : W y = U y :=
    if_pos (same_plane sp y (mem_biUnion.mpr ⟨x,mem_insert_self _ _,z⟩) t)
  have b (k : Fin 4) (e : 2 ≠ k) : W (x+Pi.single k 1) = U (x+Pi.single k 1) :=
    a _ (mem_insert_of_mem (mem_image_of_mem _ (mem_univ k)))
      (by simp only [Pi.add_apply,Pi.single_eq_of_ne e,add_zero,h])
  change coord (Response.loop (magnetic i N hi) W) j.succ =
    coord (Response.loop (magnetic i N hi) U) j.succ
  have z := a x (mem_insert_self _ _) h
  have y := b i hi.ne'
  have w := b 3 (by decide)
  unfold x at z y w
  simp only [Response.loop,magnetic,z,y,w]

include l in
theorem residue_factor {g : Obs G N} (hg : (patch N s).reads g) (β : ℝ) (f : Obs G N) :
    residue β L s (f*g) = residue β L s f * g := by
  have b := (patch N s).reads_mono _ (contained s L l) hg
  rw [residue_apply,residue_apply,Junction.pull ct β _ _ g b,Junction.pull ct β _ _ g hg,sub_mul]

include l sp in
theorem product_bound (β w : ℝ) :
    energyOf β (residue β L s (w • (component j i N hi * spatialComponent j i N hi))) ≤
      energyOf β (residue β L s (w • component j i N hi)) := by
  rw [← smul_mul_assoc,residue_factor L l (spatial_reads L l sp i hi j)]
  have e : ∀ U, |spatialComponent j i N hi U| ≤ 1 :=
    fun U => Response.bound (Response.loop (magnetic i N hi) U) j.succ
  simpa only [one_pow,one_mul] using Junction.multiply ct β
    (residue β L s (w • component j i N hi)) _ e

#print axioms spatial_reads
#print axioms residue_factor
#print axioms product_bound
end ObliqueWilson.Time.Tangent
