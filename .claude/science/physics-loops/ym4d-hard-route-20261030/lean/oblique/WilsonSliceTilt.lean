import WilsonSlicePeel

/-!
A tilt at a retained vertex. The change of the prediction is the
conditional covariance with the local likelihood ratio, divided
by the conditional expectation of that ratio.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Tilt
open Fold Wave Information Response Response.Screen
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N] (β : ℝ) (A : Region N) (p : Face N) (i : Move)

def mean := A.given ct β (src ct N)
def size := energyOf β (mean β A)
def density := A.given ct β (rel β p (reverse i))
def cov := A.given ct β (rel β p (reverse i) * src ct N) - density β A p i * mean β A

theorem reads : A.reads (mean β A) := project_kept _ _ _ _ _

theorem weight_change (U : Field G N) :
    weight β U * rel β p (reverse i) U = weight β (rot β p i U) := by
  simp only [rel,ContinuousMap.coe_mk,reverse_twice]
  exact mul_div_cancel₀ _ (Real.exp_pos _).ne'

theorem positive (U : Field G N) : 0 < density β A p i U := by
  exact div_pos (marginal_pos A.d A.k ((weight_cont ct β).mul
    (rel β p (reverse i)).continuous)
    (fun _ => mul_pos (Real.exp_pos _) (rel_pos _ _ _ _)) U) (A.pos ct β U)

variable (visible : A.has p.val.1)
include visible

omit [NeZero N] in
theorem commute (U V : Field G N) : rot β p i (A.join U V) = A.join (rot β p i U) V := by
  funext x
  by_cases k : A.has x
  · have e : A.join (rot β p i U) V x = rot β p i U x := if_pos k
    rw [e]
    funext a
    exact congrArg (fun u : Fin 4 → Overlap.Two.SU =>
      moves (choose β) p i.1.castSucc i.2 i.2 x a * u a)
      (show A.join U V x = U x from if_pos k)
  · have n : x ≠ p.val.1 := by rintro rfl; contradiction
    have e : A.join U V x = rot β p i (A.join U V) x :=
      unchanged (choose β) p i.1.castSucc i.2 i.2 _ x n
    rw [← e]
    unfold Region.has at k
    simp [Region.join,sew,k]

theorem mean_density (U : Field G N) :
    density β A p i U = A.density ct β (rot β p i U) / A.density ct β U := by
  change (∫ V, weight β (A.join U V) * rel β p (reverse i) (A.join U V) ∂base G N) /
    A.density ct β U = _
  simp only [weight_change,commute β A p i visible]
  rfl

theorem response (out : outside p (src ct N)) (U : Field G N) :
    cov β A p i U = density β A p i U * (mean β A (rot β p i U) - mean β A U) := by
  rw [cov,ContinuousMap.sub_apply,ContinuousMap.mul_apply,mul_sub]
  congr 1
  let T := rot β p i U
  have e (V : Field G N) :
      weight β (A.join U V) * (rel β p (reverse i) (A.join U V) * src ct N (A.join U V)) =
        weight β (A.join T V) * src ct N (A.join T V) := by
    rw [← mul_assoc,weight_change,show A.join T V = _ from (commute β A p i visible U V).symm]
    exact congrArg (_ * ·) (out _ _ (unchanged (choose β) p i.1.castSucc i.2 i.2 _))
  rw [mean_density β A p i visible]
  change (∫ V, weight β (A.join U V) * (rel β p (reverse i) (A.join U V) *
      src ct N (A.join U V)) ∂base G N) / A.density ct β U =
    A.density ct β T / A.density ct β U *
      ((∫ V, weight β (A.join T V) * src ct N (A.join T V) ∂base G N) / A.density ct β T)
  simp only [e]
  have := A.pos ct β T
  have := A.pos ct β U
  field_simp

#print axioms positive
#print axioms mean_density
#print axioms response
end ObliqueWilson.Time.Tilt
