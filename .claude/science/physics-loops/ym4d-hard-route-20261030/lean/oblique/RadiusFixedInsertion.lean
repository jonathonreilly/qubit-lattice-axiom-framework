import RadiusTripleCut

/-! Gauge fixing the temporal cuts preserves the four-face insertion and its normalizing mass. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Seam
open LinkMirror Overlap.Two

open Local Tube
variable {B : ℕ} (per : N = 2*B) (size : 4 ≤ B)

omit [NeZero N] in
theorem put_faces (U : Field G N) :
    insertion U = traceFace (ground N) U *
      traceFace (vertical 0 (show (0:Fin 4) < 2 by decide)) U *
      traceFace (vertical (axisAt N 0) (show (1:Fin 4) < 2 by decide)) U *
      traceFace (vertical (axisAt N 1) (show (0:Fin 4) < 2 by decide)) U * source U := by
  rw [ground_trace,insertion,temporal_trace _ _ 0 (by decide),
    temporal_trace _ _ 1 (by decide),temporal_trace _ _ 0 (by decide)]
  rfl

omit [NeZero N] in
theorem invariant_faces (g : Site N → G.Carrier) (U : Field G N) :
    insertion (Fold.gauge g U) = insertion U := by
  have h : source (Fold.gauge g U) = source U := by
    unfold source
    rw [← Shear.gauge_invariant (fun y => g (axisAt N 2+y)) (above U)]
    apply congrArg (clover N)
    funext x i
    simp [above,Fold.move,Fold.gauge,add_assoc]
  simp only [put_faces,h,traceFace,gauge_face (su_cyclic 2 (by decide))]

include per size
theorem fixed_faces (U : Field G N) : insertion (fixLinks B U) = insertion U := by
  have a (p : Face N) (z : p.val.1 2 = 0) : traceFace p (fixLinks B U) = traceFace p U := by
    have r : ¬crosses B p := by
      intro w
      have k := w.2
      unfold LinkMirror.seam at k
      rw [z,ZMod.val_zero] at k
      omega
    have h := internal (p:=p) (by rw [z,ZMod.val_zero]; omega) r
    simp only [traceFace,ignored per h U]
  rw [put_faces,put_faces U,ignored per (source_upper per size).h U,
    a _ rfl,a _ rfl,a _ (by simp [vertical,axisAt]),a _ (by simp [vertical,axisAt])]

theorem fixed_lead (small : |β| ≤ 1/100000000) :
    (∫ U, fixedDensity β B U * insertion U ∂base G N) ≤ -1/8192 * Split.Z G N β := by
  have k := negative β (show 4 ≤ N by omega) small
  have r := fix_int (F:=fun U => weight β U * insertion U) per (show 2 ≤ B by omega) ((weight_cont ct β).mul insertion_cont)
    (by intro g U; simp only [weight,action,gauge_face (su_cyclic 2 (by decide)),invariant_faces])
  rw [law_int ct,r] at k
  simp_rw [fixed_faces per size] at k
  exact (div_le_iff₀ (Information.Z_pos G ct N β)).mp k


#print axioms put_faces
#print axioms invariant_faces
#print axioms fixed_faces
#print axioms fixed_lead
end Seam
end ObliqueWilson.Time.Staple.Radius
