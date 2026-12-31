import WilsonSliceSpatial

/-! Reflect a path while retaining only spatial boundary links. -/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Time.Transfer
open Fold Wave Split Information

variable {G : GaugeModel} {N : ℕ} [NeZero N]
  (I J : Slab N) (r : ZMod N)

theorem transverse (x : Site N) {i : Fin 4} (h : i ≠ 2) :
    I.depth.r (x+Pi.single i 1) = I.depth.r x := by
  change I.level _ = I.level _
  simp [Ne.symm h]

theorem whole_face (p : Face N) (up : Bool) :
    whole I.depth up p ↔ side up (I.depth.r p.val.1) ∧
      ((p.val.2.1 = 2 ∨ p.val.2.2 = 2) →
        side up (I.depth.r (p.val.1 + Pi.single 2 1))) := by
  obtain ⟨⟨x,i,j⟩,h⟩ := p
  by_cases a : i = 2 <;> by_cases b : j = 2
  · simp [whole,a,b]
  · simp [whole,a,b,transverse I x b]; tauto
  · simp [whole,a,b,transverse I x a]
  · simp [whole,a,b,transverse I x a,transverse I x b]

variable {up down : Bool}

theorem whole_reverse
    (h : ∀ x, side up (I.depth.r x) ↔ side down (J.depth.r (rev r x)))
    (p : Face N) : whole I.depth up p ↔ whole J.depth down (face r p) := by
  rw [whole_face,whole_face,h]
  by_cases e : p.val.2.1 = 2 ∨ p.val.2.2 = 2
  · simp only [face,e,↓reduceIte,h,along,sub_add_cancel,true_implies]
    exact and_comm
  · simp [face,e]

variable (a : ∀ x, side up (I.depth.r x) ↔ side down (J.depth.r (rev r x)))
  (b : ∀ x, side (!up) (I.depth.r x) ↔ side (!down) (J.depth.r (rev r x)))
  (s : SymmTrace G) (cy : Cyclic G) (β : ℝ)
include a b

theorem fraction_reverse (p : Face N) :
    fraction I.depth up p = fraction J.depth down (face r p) := by
  have i := whole_reverse I J r a p
  have j := whole_reverse I J r b p
  by_cases l : whole I.depth up p
  · by_cases m : whole I.depth (!up) p
    · simp [fraction,l,m,i.mp l,j.mp m]
    · simp [fraction,l,m,i.mp l,mt j.mpr m]
  · simp [fraction,l,mt i.mpr l]

include s cy

theorem piece_reverse (U : Field G N) :
    piece I.depth β up (Time.reflect r U) = piece J.depth β down U := by
  unfold piece
  congr 2
  let e : Equiv.Perm (Face N) := ⟨face r,face r,face_twice r,face_twice r⟩
  simp_rw [energy_rev r s cy,fraction_reverse I J r a b]
  exact Equiv.sum_comp e (fun p => fraction J.depth down p * energy G U p)

variable [SecondCountableTopology G.Carrier] (ct : Continuous G.normalizedRealTrace)

theorem path_reverse (U : Field G N) :
    path I.depth β ct up (Time.reflect r U) = path J.depth β ct down U := by
  have w (x) : I.depth.r x = 3 ↔ J.depth.r (rev r x) = 3 := by
    have l := a x
    have m := b x
    cases up <;> cases down <;> simp [side] at l m <;> omega
  have c (V) : fill I (Time.reflect r U) (Time.reflect r V) = Time.reflect r (fill J U V) := by
    funext x i
    by_cases e : i = 2 <;> simp [Time.reflect,perm,invert,fill,e,w x]
  have h : MeasurePreserving (Time.reflect (G := G) r) (base G N) (base G N) :=
    invert_pres.comp (perm_pres r)
  let e : Field G N ≃ᵐ Field G N :=
    ⟨⟨Time.reflect r,Time.reflect r,invol r,invol r⟩,h.measurable,h.measurable⟩
  have hp : MeasurePreserving e (base G N) (base G N) := h
  rw [integrate_time ct cy,integrate_time ct cy,
    ← hp.integral_comp' (fun V => piece I.depth β up (fill I (Time.reflect r U) V))]
  simp only [e,MeasurableEquiv.coe_mk,Equiv.coe_fn_mk,c,piece_reverse I J r a b s cy β]

#print axioms whole_reverse
#print axioms piece_reverse
#print axioms path_reverse
end ObliqueWilson.Time.Transfer
