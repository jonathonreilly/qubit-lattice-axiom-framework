import RadiusAverages
import WilsonPlaneGram

/-! Product Haar can take any fixed list of links from
one field and the rest from an independent field. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace LinkMirror
open Overlap.Two

variable (P : Site N → Fin 4 → Prop)

open scoped Classical in
def mix (U V : Field G N) : Field G N :=
  fun x i => if P x i then U x i else V x i

omit [NeZero N] in
theorem mix_cont : Continuous (Function.uncurry (mix P)) := by
  apply continuous_pi
  intro x
  apply continuous_pi
  intro i
  simp only [Function.uncurry,mix]
  split <;> fun_prop

theorem mix_pres : MeasurePreserving (Function.uncurry (mix P))
    ((base G N).prod (base G N)) (base G N) := by
  have : Measure.IsHaarMeasure (haar G) := by unfold haar; infer_instance
  have : Measure.IsHaarMeasure (base G N) := by unfold base; infer_instance
  let m : Field G N × Field G N →* Field G N :=
    ⟨⟨Function.uncurry (mix P),by funext x i; simp [Function.uncurry,mix]⟩,by
      rintro ⟨U,V⟩ ⟨A,D⟩
      funext x i
      by_cases h : P x i <;> simp [mix,h]⟩
  have c : Continuous m := mix_cont P
  exact MonoidHom.measurePreserving c (fun U => ⟨(U,U),by
    change mix P U U = U
    funext x i
    simp [mix]⟩) (by simp)

theorem mix_int {F : Field G N → ℝ} (c : Continuous F) :
    (∫ U, F U ∂base G N) = ∫ V, ∫ U, F (mix P U V) ∂base G N ∂base G N := by
  have h := mix_pres P
  have a := c.comp (mix_cont P)
  rw [← h.map_eq, integral_map h.measurable.aemeasurable c.aestronglyMeasurable]
  rw [h.map_eq]
  exact integral_prod_symm _ (a.integrable_of_hasCompactSupport
    (HasCompactSupport.of_compactSpace _))

#print axioms mix_cont
#print axioms mix_pres
#print axioms mix_int
end LinkMirror
end ObliqueWilson.Time.Staple.Radius
