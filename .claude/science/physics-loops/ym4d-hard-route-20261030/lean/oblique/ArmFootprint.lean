import ArmCriterion
import WilsonBandMix

/-! The shear clover reads at most 125 sites. Time reflection
gives exact centering after an arbitrary shift. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

namespace Mixing
open ObliqueWilson.Local

omit [NeZero N] in
theorem reads_patch {U V : Field G N} (same : ∀ j ∈ Local.patch N, U j = V j) :
    clover N U = clover N V := by
  let z := (0 : Site N)
  let S := (Local.src z).biUnion Local.src
  have base : z ∈ Local.src z := mem_insert_self _ _
  have inner (x : Site N) (h : x ∈ Local.src z) : x ∈ S :=
    mem_biUnion.mpr ⟨x,h,mem_insert_self _ _⟩
  have stay (x : Site N) (h : x ∈ S) : U x = V x :=
    same _ (mem_biUnion.mpr ⟨x,h,mem_insert_self _ _⟩)
  have plus (a : Fin 4) (x : Site N) (h : x ∈ S) :
      U (x + Pi.single a 1) = V (x + Pi.single a 1) :=
    same _ (mem_biUnion.mpr ⟨x,h,mem_insert_of_mem (mem_image_of_mem _ (mem_univ a))⟩)
  have eq (a b : Fin 4) (s t : Bool) :
      edge U (offset a s) b t = edge V (offset a s) b t := by
    have h := step_src z a
    have k := step_src z b
    have m : z - Pi.single a 1 - Pi.single b 1 ∈ S :=
      mem_biUnion.mpr ⟨_,h,step_src _ b⟩
    have p := plus a z (inner z base)
    have q := plus a _ (inner _ k)
    rw [show z - Pi.single b 1 + Pi.single a 1 = z + Pi.single a 1 - Pi.single b 1
      by abel] at q
    have u := stay _ (inner _ h)
    have v := stay _ m
    simp only [z,zero_add,zero_sub] at u v p q
    cases s <;> cases t <;> simp [edge,offset,Pi.single_neg,u,v,p,q]
  have eq₀ (a : Fin 4) (s : Bool) : edge U 0 a s = edge V 0 a s := by
    rw [edge,edge,stay _ (inner _ base),stay _ (inner _ (step_src z a))]
  have e (a b : Fin 4) (s t : Bool) :
      plaquette U a b s t = plaquette V a b s t := by simp only [plaquette,eq,eq₀]
  change term U 1 + term U 3 = term V 1 + term V 3
  simp only [term,e]

omit [NeZero N] in
theorem start : Osc (⇑(clover N)) Local.source := by
  constructor
  · intro i
    unfold Local.source
    split <;> norm_num
  intro i U V h
  unfold Local.source
  split
  · exact (abs_sub _ _).trans ((add_le_add (bounded U) (bounded V)).trans (by norm_num))
  next off =>
    rw [reads_patch (U:=U) (V:=V) fun j hj => h j (by rintro rfl; contradiction),
      sub_self,abs_zero]

theorem centered {f : Obs G N} (h : f ∈ oddSlab) (r : ZMod N) :
    ∫ U, slide 2 r f U ∂law G N β = 0 := by
  have t := integral_rev (0:ZMod N) ct (su_symm 2 (by decide)) (su_cyclic 2 (by decide)) β f
  change (∫ U, theta 0 f U ∂law G N β) = _ at t
  rw [h.2 0,mul_zero,slide_zero] at t
  simp only [ContinuousMap.neg_apply,integral_neg] at t
  exact (translate_int (Pi.single 2 r) ct β f).trans (by linarith only [t])

#print axioms reads_patch
#print axioms start
#print axioms centered
end Mixing
end Arm
end ObliqueWilson.Time.Shear.Ward
