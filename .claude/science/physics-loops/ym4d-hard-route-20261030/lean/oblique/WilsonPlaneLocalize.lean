import WilsonPlaneLeg

/-! The correction which removes the spatial contribution
only uses the nearest neighbours in the shared plane. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Tangent
open Fold Wave Information Information.Junction Information.Patch Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N]

variable (i : Fin 4) (hi : i < 2) (L : Slab N) (l : L.a = 5)

omit [NeZero N] in
theorem point_time (L : Slab N) (l : L.a = 5) :
    ((Time.point 5 : Site N) 2).val = 5 := by
  have := L.span
  have := L.right
  simp only [Time.point,Pi.single_eq_same,ZMod.val_natCast_of_lt (by omega : 5 < N)]

theorem same_plane {s : ℕ} (sp : 1 ≤ s) (y : Site N)
    (a : y ∈ Local.nbr (Time.point 5)) (b : (y 2).val = 5) : (patch N s).has y := by
  rw [patch_at]
  refine ⟨b,?_⟩
  obtain ⟨z,h,k⟩ := mem_biUnion.mp a
  intro j hj
  have eq : (Time.point 5 : Site N) j = 0 := Pi.single_eq_of_ne hj _
  have e : ∃ v : ℕ, v ≤ s ∧ z j = -(v:ZMod N) := by
    rcases mem_insert.mp h with rfl|h
    · exact ⟨0,by omega,by simp only [eq,Nat.cast_zero,neg_zero]⟩
    obtain ⟨u,_,rfl⟩ := mem_image.mp h
    by_cases a : j=u
    · subst u; exact ⟨1,sp,by simp only [Pi.sub_apply,eq,Pi.single_eq_same,Nat.cast_one,zero_sub]⟩
    exact ⟨0,by omega,by simp only [Pi.sub_apply,eq,Pi.single_eq_of_ne a,Nat.cast_zero,sub_zero,neg_zero]⟩
  obtain ⟨v,t,d⟩ := e
  rcases mem_insert.mp k with rfl|k
  · exact ⟨0,v,by omega,t,by simp [d]⟩
  obtain ⟨u,_,rfl⟩ := mem_image.mp k
  by_cases a : j=u
  · subst u
    exact ⟨1,v,sp,t,by rw [Pi.add_apply,d,Pi.single_eq_same,Nat.cast_one]; abel⟩
  exact ⟨0,v,by omega,t,by simp [a,d]⟩

include l in
theorem corrected (r : SU) (β : ℝ) {s : ℕ} (sp : 1 ≤ s) :
    (patch N s).reads (Temporal.correction L (Time.point 5) hi r β) := by
  let x : Site N := Time.point 5
  let R := patch N s
  have h : (x 2).val = 5 := point_time L l
  intro U V
  suffices a : Temporal.rest L x hi r (R.join U V) = Temporal.rest L x hi r U from
    congrArg (fun z => Real.exp (-β*z)) a
  apply sum_congr rfl
  intro p hp
  by_cases a : Temporal.hit x i p
  · by_cases b : Split.whole L.depth true p
    · by_cases c : p.val.1 ∈ Local.src x
      · have t := Temporal.spatial L x hi l h (mem_erase.mp hp).1 a b
        rcases p with ⟨⟨y,j,k⟩,jk⟩
        have e (z : Site N) (hz : z ∈ Local.dst y) (tz : (z 2).val = 5) :
            R.join U V z = U z :=
          if_pos (same_plane sp z (mem_biUnion.mpr ⟨y,c,hz⟩) tz)
        have e1 := e y (mem_insert_self _ _) t.1
        have e2 := e _ (mem_insert_of_mem (mem_image_of_mem _ (mem_univ j))) t.2.1
        have e3 := e _ (mem_insert_of_mem (mem_image_of_mem _ (mem_univ k))) t.2.2
        simp only [Temporal.effect,YangMills.Wilson.energy,changeLinks,e1,e2,e3]
      simp only [Temporal.effect,Local.far_face x p c (Junction.fixed (Temporal.leg i r) x (R.join U V)),
        Local.far_face x p c (Junction.fixed (Temporal.leg i r) x U),sub_self,mul_zero]
    simp [Temporal.effect,Split.fraction,b]
  simp only [Temporal.effect,Temporal.unchanged x _ a,sub_self,mul_zero]

#print axioms same_plane
#print axioms corrected
end ObliqueWilson.Time.Tangent
