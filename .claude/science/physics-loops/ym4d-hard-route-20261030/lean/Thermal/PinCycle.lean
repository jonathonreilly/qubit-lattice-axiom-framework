import Thermal.PinGrid
import Thermal.MarkedSlice
import Thermal.MarkedLayer

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
open Kernel Wilson.Periodic
variable {R : Box} {β : ℝ} {n t : ℕ}

def pinArc (β : ℝ) (n k : ℕ) (i : Fin (n+2)) (H : PairFn (Slice R))
    (u : Fin (n+2) → Slice R) :=
  spine β n u * cylinder β R k (u (Fin.last _),u 0) * H (u i,u (Fin.last _))

theorem pin_arc_cont (β : ℝ) (n k : ℕ) (i : Fin (n+2)) (H : PairFn (Slice R)) :
    Continuous (pinArc β n k i H) :=
  ((spine_cont β n).mul (by fun_prop)).mul (by fun_prop)

theorem pin_arc_step (β : ℝ) (n k : ℕ) (i : Fin (n+2)) (H : PairFn (Slice R))
    (u : Fin (n+2) → Slice R) :
    (∫ x, pinArc β (n+1) k i.succ H (Fin.cons x u) ∂sliceHaar R) =
      pinArc β n (k+1) i H u := by
  have he (x : Slice R) : spine β (n+1) (Fin.cons x u) =
      transferKernel β R (x,u 0) * spine β n u := by
    unfold spine
    rw [Fin.prod_univ_succ]
    rfl
  have hf (x : Slice R) : pinArc β (n+1) k i.succ H (Fin.cons x u) =
      spine β n u * (cylinder β R k (u (Fin.last _),x) * transferKernel β R (x,u 0)) *
        H (u i,u (Fin.last _)) := by
    unfold pinArc
    rw [he]
    change transferKernel β R (x,u 0) * spine β n u * cylinder β R k (u (Fin.last _),x) *
      H (u i,u (Fin.last _)) = _
    ring
  simp only [hf,integral_mul_const,integral_const_mul]
  rw [pinArc,cylinder_succ]

theorem pin_arc_shorten (β : ℝ) (n k : ℕ) (i : Fin (n+2)) (H : PairFn (Slice R)) :
    (∫ u, pinArc β (n+1) k i.succ H u ∂copies (sliceHaar R) (n+3)) =
      ∫ u, pinArc β n (k+1) i H u ∂copies (sliceHaar R) (n+2) := by
  have mp := prepend_preserving (μ := sliceHaar R) (n+2)
  have hi := mp.integrable_comp_of_integrable (ribbon_int (pin_arc_cont β (n+1) k i.succ H))
  rw [← mp.integral_comp']
  refine Eq.trans (integral_prod_symm _ hi) ?_
  refine integral_congr_ae (ae_of_all _ fun u => ?_)
  simp only [prepend_apply]
  exact pin_arc_step β n k i H u

def pinMid (n j : ℕ) : Fin (n+j+2) := ⟨j,by omega⟩

theorem pin_arc_split (hb : 0 ≤ β) (n j k : ℕ) (H : PairFn (Slice R)) :
    (∫ u, pinArc β (n+j) k (pinMid n j) H u ∂copies (sliceHaar R) (n+j+2)) =
    ∫ z, cylinder β R n z * (cylinder β R (k+j) z.swap * H z) ∂boundaryLaw R := by
  induction j generalizing k with
  | zero =>
    refine Eq.trans ?_ ((marked_pair hb n (cylinder β R k * reverseEnds H)).trans ?_)
    · refine integral_congr_ae (ae_of_all _ fun u => ?_)
      change spine β n u * cylinder β R k (u (Fin.last _),u 0) * H (u 0,u (Fin.last _)) =
        spine β n u * (cylinder β R k (u (Fin.last _),u 0) * H (u 0,u (Fin.last _)))
      rw [mul_assoc]
    rfl
  | succ j ih =>
    rw [show k+j.succ = k+1+j by omega]
    exact (pin_arc_shorten β (n+j) k (pinMid n j) H).trans (ih (k+1))

#print axioms pin_arc_cont
#print axioms pin_arc_step
#print axioms pin_arc_shorten
#print axioms pin_arc_split
end
end GapChain.Thermal
