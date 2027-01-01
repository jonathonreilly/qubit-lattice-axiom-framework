import Thermal.MarkedTime

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section

variable {R : Box}

variable {N : Sides} [∀ i, NeZero (N i)]

def translateLinks (v : Site N) : Config N ≃ᵐ Config N :=
  (MeasurableEquiv.piCongrLeft (fun _ => SU2)
    ((Equiv.addLeft v).prodCongr (Equiv.refl Dir))).symm

theorem translate_law (v : Site N) :
    MeasurePreserving (translateLinks v) (haar N) (haar N) :=
  (measurePreserving_piCongrLeft (fun _ => linkHaar)
    ((Equiv.addLeft v).prodCongr (Equiv.refl Dir))).symm _

theorem translate_transport (v : Site N) (U : Config N) (x : Site N) (i j : Dir) :
    transport (translateLinks v U) x i j = transport U (v+x) i j := by
  have h (d : Dir) : v + step x d = step (v+x) d := by
    funext k
    by_cases hk : k = d <;> simp [step,hk,finRotate_apply,add_assoc]
  have he (y : Site N) (d : Dir) : translateLinks v U (y,d) = U (v+y,d) := rfl
  simp only [transport,he,h]

theorem translate_density (β : ℝ) (v : Site N) (U : Config N) :
    density β (translateLinks v U) = density β U := by
  have h := ((Equiv.addLeft v).prodCongr (Equiv.refl OrderedPlane)).sum_comp
    (fun p : Face N => 1 - faceTrace U p)
  change (∑ p : Face N, (1 - halfTrace (transport U (v+p.1) p.2.val.1 p.2.val.2))) =
    ∑ p : Face N, (1 - halfTrace (transport U p.1 p.2.val.1 p.2.val.2)) at h
  simp only [density,action,faceTrace,translate_transport,h]

theorem translate_face (β : ℝ) (x y : Site N) (i j : Dir) :
    (∫ U, density β U * faceSecond β x i j U ∂haar N) =
      ∫ U, density β U * faceSecond β y i j U ∂haar N := by
  rw [← (translate_law (y-x)).integral_comp' (fun U => density β U * faceSecond β x i j U)]
  simp only [translate_density,faceSecond,translate_transport,sub_add_cancel]

#print axioms translate_law
#print axioms translate_transport
#print axioms translate_density
#print axioms translate_face
end
end GapChain.Thermal
