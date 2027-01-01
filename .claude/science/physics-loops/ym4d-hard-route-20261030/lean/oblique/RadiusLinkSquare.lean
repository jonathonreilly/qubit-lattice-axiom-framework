import RadiusBetween

/-! Each observable uses only links internal to
one half. Its reflected copy uses disjoint links. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace LinkMirror
open Overlap.Two

variable {B : ℕ} {F H : Field G N → ℝ}

def active (B : ℕ) (x : Site N) (i : Fin 4) :=
  (x 2).val < B ∧ (i = 2 → (x 2).val+1 < B)

def reads (B : ℕ) (F : Field G N → ℝ) :=
  ∀ U V, (∀ x i, active B x i → U x i = V x i) → F U = F V

omit [NeZero N] in
theorem prod_reads (h : reads B F) (k : reads B H) :
    reads B (fun U => F U * H U) := fun U V e => by simp only [h U V e,k U V e]

theorem outside (per : N = 2*B) {x : Site N} {i : Fin 4} (a : active B x i) (U V : Field G N)
    (e : ∀ y j, ¬active B y j → U y j = V y j) : J U x i = J V x i := by
  rw [at_link,at_link]
  split
  next k =>
    have := a.2 k
    rw [e _ _ (by unfold active; rw [back_val]; split <;> omega)]
  next =>
    have := a.1
    exact e _ _ (by unfold active; rw [time_val]; omega)

theorem squared (per : N = 2*B) (h : reads B F) (c : Continuous F) :
    (∫ U, F U * F (J U) ∂base G N) = (∫ U, F U ∂base G N)^2 := by
  have a (U V : Field G N) : F (mix (active B) U V) = F U :=
    h _ U fun _ _ r => if_pos r
  have b (U V : Field G N) : F (J (mix (active B) U V)) = F (J V) :=
    h _ _ fun _ _ r => outside per r _ V fun _ _ v => if_neg v
  have z : Continuous (fun U => F U * F (J U)) := c.mul (c.comp J_cont)
  rw [mix_int (active B) z]
  simp only [a,b,integral_mul_const,integral_const_mul,J_int c,sq]

omit [NeZero N] in
theorem ignored (per : N = 2*B) (h : reads B F) (U : Field G N) :
    F (fixLinks B U) = F U := by
  apply h
  intro x i a
  have k : keep B x i := by
    rintro ⟨e,b⟩
    have := a.2 e
    unfold seam at b
    omega
  exact if_pos k

#print axioms prod_reads
#print axioms outside
#print axioms squared
#print axioms ignored
end LinkMirror
end ObliqueWilson.Time.Staple.Radius
