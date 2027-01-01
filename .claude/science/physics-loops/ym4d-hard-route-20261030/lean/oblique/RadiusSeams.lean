import RadiusSplicing

/-! Fix just the temporal links across the two cuts.
The gauge at a target takes the value of its incoming
link. The sources and targets are disjoint for B ≥ 2. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace LinkMirror
open Overlap.Two

variable {B : ℕ}

def seam (B : ℕ) (x : Site N) := (x 2).val + 1 = B ∨ (x 2).val + 1 = N
def keep (B : ℕ) (x : Site N) (i : Fin 4) := ¬(i = 2 ∧ seam B x)
def fixLinks (B : ℕ) (U : Field G N) := mix (keep B) U 1

open scoped Classical in
def targets (B : ℕ) (V : Field G N) (y : Site N) : G.Carrier :=
  let x := y - Pi.single 2 1
  if seam B x then V x 2 else 1

theorem disjoint (per : N = 2*B) (size : 2 ≤ B) (x : Site N) (h : seam B x) :
    ¬ seam B (x - Pi.single 2 1) := by
  have t : 0 < (x 2).val := by unfold seam at h; omega
  have z : (1 : ZMod N).val = 1 := by
    simpa only [Nat.cast_one] using ZMod.val_natCast_of_lt (n:=N) (show 1 < N by omega)
  simp only [seam,Pi.sub_apply,Pi.single_eq_same,ZMod.val_sub (a:=x 2)
    (b:=1) (by omega),z]
  unfold seam at h
  omega

theorem fix_gauge (per : N = 2*B) (size : 2 ≤ B) (U V : Field G N) :
    Fold.gauge (targets B V) (mix (keep B) U V) =
      fixLinks B (Fold.gauge (targets B V) U) := by
  funext x i
  by_cases a : keep B x i
  · simp only [Fold.gauge,mix,fixLinks,if_pos a]
  obtain ⟨e,h⟩ := not_not.mp a
  subst i
  have off : targets B V x = 1 := if_neg (disjoint per size x h)
  have on' : targets B V (x + Pi.single 2 1) = V x 2 := by simp [targets,h]
  simp only [Fold.gauge,mix,fixLinks,if_neg a,off,on',one_mul,mul_inv_cancel,Pi.one_apply]

theorem fix_int (per : N = 2*B) (size : 2 ≤ B) {F : Field G N → ℝ}
    (c : Continuous F) (inv : ∀ g U, F (Fold.gauge g U) = F U) :
    (∫ U, F U ∂base G N) = ∫ U, F (fixLinks B U) ∂base G N := by
  have e (V : Field G N) : (∫ U, F (mix (keep B) U V) ∂base G N) =
      ∫ U, F (fixLinks B U) ∂base G N := by
    rw [← vary_int 1 (targets B V) (fun U => F (fixLinks B U))]
    apply integral_congr_ae
    filter_upwards with U
    have a : vary 1 (targets B V) U = Fold.gauge (targets B V) U := by
      simp [vary]
    rw [a,← fix_gauge per size,inv]
  rw [mix_int (keep B) c]
  simp only [e,integral_const,probReal_univ,one_smul]

#print axioms disjoint
#print axioms fix_gauge
#print axioms fix_int
end LinkMirror
end ObliqueWilson.Time.Staple.Radius
