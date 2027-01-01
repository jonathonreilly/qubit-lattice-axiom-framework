import RadiusLinkSquare

/-! Each power of the coupling gives a nonnegative
integral. Multiplying by a coordinate on each side reduces
the degree by one. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace LinkMirror
open Overlap.Two

variable {B : ℕ} {ι : Type} [Fintype ι]
  (X : ι → Field G N → ℝ) (cx : ∀ i, Continuous (X i))
  (hx : ∀ i, reads B (X i)) {F : Field G N → ℝ}

def coupling (U : Field G N) := ∑ i, X i U * X i (J U)

include cx
omit [NeZero N] in
theorem coupling_cont : Continuous (coupling X) :=
  continuous_finsetSum _ fun i _ => (cx i).mul ((cx i).comp J_cont)

include hx
theorem power_integral (per : N = 2*B) (c : Continuous F) (h : reads B F) (n : ℕ) :
    0 ≤ ∫ U, coupling X U ^ n * (F U * F (J U)) ∂base G N := by
  induction n generalizing F with
  | zero =>
    simp only [pow_zero,one_mul,squared per h c]
    exact sq_nonneg _
  | succ n ih =>
    let Z := fun i U => X i U * F U
    let A := fun i U => coupling X U ^ n * (Z i U * Z i (J U))
    have cz (i) : Continuous (Z i) := (cx i).mul c
    have d (i) : Continuous (A i) :=
      ((coupling_cont X cx).pow n).mul ((cz i).mul ((cz i).comp J_cont))
    have e (U) : coupling X U ^ (n+1) * (F U * F (J U)) = ∑ i, A i U := by
      rw [pow_succ,show coupling X U = ∑ i, X i U * X i (J U) from rfl,
        mul_sum,sum_mul]
      apply sum_congr rfl
      intro i _
      unfold A coupling Z
      ring
    simp_rw [e]
    rw [integral_finsetSum _ (fun i _ => (d i).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _))]
    exact sum_nonneg fun i _ => ih (cz i) (prod_reads (hx i) h)

#print axioms coupling_cont
#print axioms power_integral
end LinkMirror
end ObliqueWilson.Time.Staple.Radius
