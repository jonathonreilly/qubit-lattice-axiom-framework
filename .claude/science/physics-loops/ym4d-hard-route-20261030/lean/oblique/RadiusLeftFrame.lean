import RadiusLatticeCoefficient

/-! The left rotations preserve product Haar. Package continuity and the common integral for iteration. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Tube
open Overlap.Two Tangent Spatial.Spin

variable {F : Field G N → ℝ} {m : ℝ}
structure Mean (m : ℝ) (F : Field G N → ℝ) : Prop where
  cont : Continuous F
  value : (∫ U, F U ∂base G N) = m

theorem Mean.rotate (c : Continuous F) (i j k u t : SU) :
    Mean (∫ U, F U ∂base G N) (fun U => F (twist U i j k u t)) := by
  let R := turns N i j k u t
  have h : (fun U => twist U i j k u t) = vary (G:=G) R 1 := by
    funext U x a
    simp only [vary,Fold.gauge,Pi.one_apply,one_mul,inv_one,mul_one]
    rfl
  refine ⟨c.comp (h.symm ▸ (vary_cont (G:=G) R 1)),?_⟩
  have e := vary_int (G:=G) R 1 F
  rw [← h] at e
  exact e

theorem Mean.close {X : SU → Field G N → ℝ} (a : ∀ t, Mean m (X t)) :
    Mean m (fun U => spinAvg (fun t => X t U)) := by
  let b (i : Fin 4) (U : Field G N) := X (axes i true) U + X (axes i false) U
  have c (i) : Continuous (b i) :=
    (a (axes i true)).cont.add (a (axes i false)).cont
  have h (t) : Integrable (X t) (base G N) :=
    (a t).cont.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have e (i) : (∫ U, b i U ∂base G N) = m + m := by
    unfold b
    rw [integral_add (h _) (h _),(a _).value,(a _).value]
  refine ⟨(continuous_finsetSum univ (fun i _ => c i)).div_const 8,?_⟩
  change (∫ U, (∑ i, b i U) / 8 ∂base G N) = m
  rw [integral_div,integral_finsetSum _ (fun i _ =>
    (c i).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _))]
  simp_rw [e]
  rw [Fin.sum_univ_four]
  ring

theorem average_int (c : Continuous F) :
    (∫ U, average F U ∂base G N) = ∫ U, F U ∂base G N := by
  suffices Mean (∫ U, F U ∂base G N) (average F) from this.value
  unfold average
  iterate 5
    apply Mean.close
    intro
  exact Mean.rotate c _ _ _ _ _

#print axioms Mean.rotate
#print axioms Mean.close
#print axioms average_int
end Tube
end ObliqueWilson.Time.Staple.Radius
