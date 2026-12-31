import WilsonPlaneNested
import WilsonPlaneTransverse

/-! Translate the two-wall ratio using its positive square.
No choice of a spatial gauge enters. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.LocalTrial
open Fold Wave Information Information.Junction Information.Patch Overlap.Two
open Response Cylinder
attribute [local instance] Response.countable Response.prob Cylinder.suCompact

variable {N : ℕ} [NeZero N]

variable (β : ℝ)

theorem project_shift (z : Site N) (A B : Region N)
    (h : ∀ y, A.has y ↔ B.has (z+y)) (f : Obs G N) (U : Field G N) :
    A.given ct β f (Fold.move z U) = B.given ct β (Patch.pull z f) U := by
  change (∫ V, weight β (A.join (Fold.move z U) V) * f (A.join (Fold.move z U) V) ∂base G N)
    / A.density ct β (Fold.move z U) =
    (∫ V, weight β (B.join U V) * f (Fold.move z (B.join U V)) ∂base G N) / B.density ct β U
  rw [move_density ct β z h,← base_move z
    (fun V => weight β (A.join (Fold.move z U) V) * f (A.join (Fold.move z U) V))]
  apply congrArg (fun v => v / B.density ct β U)
  apply integral_congr_ae
  filter_upwards with V
  have a : A.join (Fold.move z U) (Fold.move z V) = Fold.move z (B.join U V) := by
    funext y
    have e := h y
    unfold Region.has at e
    simp only [Region.join,sew,e,Fold.move]
  rw [a,weight,weight,translate_action]

variable (L : Slab N) (l : L.a = 5) (op : L.opposed) (r : Fin 4 → G.Carrier)

include op in
theorem ratio_squared (x : Site N) (h : (both L).has x) (U : Field G N) :
    0 < wallRatio ct β r x L U ∧
    (both L).given ct β (Junction.relative ct β r x) U = (wallRatio ct β r x L U)^2 := by
  refine ⟨div_pos (Split.path_pos L.depth β ct true _) (Split.path_pos L.depth β ct true _),?_⟩
  rw [relative_product ct β r x L,joint_ratio ct β r x L h op (su_symm 2 (by decide))
    (su_cyclic 2 (by decide)),ContinuousMap.mul_apply,sq]

include op in
theorem translated_ratio (z x : Site N) (hz : z 2 = 0) (hx : (both L).has x) :
    Patch.pull z (wallRatio ct β r x L) = wallRatio ct β r (z+x) L := by
  have a (y : Site N) : (both L).has y ↔ (both L).has (z+y) := by
    simp only [at_both,Pi.add_apply,hz,zero_add]
  have e : Patch.pull z (Junction.relative ct β r x) = Junction.relative ct β r (z+x) := by
    ext U
    exact move_relative ct β r z x U
  ext U
  obtain ⟨p,b⟩ := ratio_squared β L op r x hx (Fold.move z U)
  obtain ⟨v,c⟩ := ratio_squared β L op r (z+x) ((a x).mp hx) U
  rw [project_shift β z _ _ a,e,c] at b
  exact (sq_eq_sq₀ p.le v.le).mp b.symm

#print axioms project_shift
#print axioms translated_ratio
end ObliqueWilson.Time.LocalTrial
