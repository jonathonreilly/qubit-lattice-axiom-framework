import WilsonSliceSusParity

/-!
For either parity the sum of autocorrelations is at most the
even sum, itself a susceptibility per site on the even lattice.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Columns
open Fold Wave Response
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)

variable {B : ℕ} (per : N = 2*B) (j : Fin 4)

def pile (B : ℕ) (j : Fin 4) : Module.End ℝ (Obs G N) :=
  ∑ d ∈ range B, slide j (2*(d:ZMod N))

def chi (B : ℕ) (j : Fin 4) (f : Obs G N) := Q β (pile B j f) / B

omit [NeZero N] in
theorem as_sum (f : Obs G N) : pile B j f = ∑ d ∈ range B, slide j (2*(d:ZMod N)) f := by
  simp only [pile,LinearMap.sum_apply]

include per
omit [NeZero N] in
theorem periodic_pile (f : Obs G N) (k : ℕ) :
    slide j (2*(k:ZMod N)) (pile B j f) = pile B j f := by
  have a := periodic per (fun u => slide j u f) 0 k
  simp only [block,zero_add,slide_add] at a
  simpa only [as_sum,map_sum] using a

theorem averaged (f : Obs G N) (u : ZMod N) :
    (B : ℝ) * (∑ d ∈ range B, cross β j f f (u+2*d)) =
      bil β (pile B j f) (slide j u (pile B j f)) := by
  have k : (∑ d ∈ range B, cross β j f f (u+2*d)) =
      bil β f (slide j u (pile B j f)) := by simp only [cross,as_sum,map_sum,slide_add]
  have l (d : ℕ) :
      bil β (slide j (2*(d:ZMod N)) f) (slide j u (pile B j f)) = bil β f (slide j u (pile B j f)) := by
    have e : slide j (2*(d:ZMod N)) (slide j u (pile B j f)) = slide j u (pile B j f) := by
      rw [← slide_add,add_comm,slide_add,periodic_pile per]
    exact (congrArg (bil β (slide j (2*(d:ZMod N)) f)) e).symm.trans (invariant β _ _ _)
  rw [k]
  generalize hh : slide j u (pile B j f) = h at *
  rw [as_sum,bil_sum]
  simp only [l,sum_const,card_range,nsmul_eq_mul]

theorem upper (f : Obs G N) (u : ZMod N) :
    (∑ d ∈ range B, cross β j f f (u+2*d)) ≤ chi β B j f := by
  have bp : (0:ℝ) < B := by exact_mod_cast (show 0 < B by have := NeZero.pos N; omega)
  rw [chi,le_div_iff₀' bp,averaged β per]
  have e := contact β j u (pile B j f) (pile B j f)
  unfold cross at e
  linarith only [e]

theorem total (f : Obs G N) :
    (∑ d ∈ range B, cross β j f f (2*d)) = chi β B j f := by
  have bp : (0:ℝ) < B := by exact_mod_cast (show 0 < B by have := NeZero.pos N; omega)
  rw [chi,eq_div_iff bp.ne',mul_comm]
  simpa only [Q,zero_add,slide_zero] using averaged β per j f 0

#print axioms periodic_pile
#print axioms upper
#print axioms total

end ObliqueWilson.Time.Columns
