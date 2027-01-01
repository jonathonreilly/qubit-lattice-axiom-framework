import RadiusWallSlots

/-! The odd contrast power is a homogeneous polynomial in selected seam coordinates with a fixed coefficient bound. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Surface
open Overlap.Two Ward LinkMirror

open Seam
variable {B : ℕ} (per : N = 2*B) (size : 4 ≤ B)

include per size
theorem price_trace (i : Fin 4) (b : i = 1 ∨ i = 3) (s t : Bool) :
    Price B (selected B (slots N)) 4 cost4 (traceAt i s t) := by
  have u := selected_upper per (slots N)
  have m : i ≠ 2 := by rcases b with rfl|rfl <;> decide
  obtain ⟨w,a,c,d,e,g,r⟩ := corners (N:=N) i b s t
  have u₁ := edge_letter per size _ _ s w (by simpa using a) m
  have u₂ := edge_letter per size _ 0 t d g (by decide)
  have u₃ := (edge_letter per size _ _ s e r m).inverse
  have u₄ := (edge_letter per size _ 0 t w (by simpa using c) (by decide)).inverse
  have q := (Letter.product u (Letter.product u (Letter.product u u₁ u₂) u₃) u₄) 1 1
  simp only [one_mul,mul_one] at q
  have k : (4:ℝ)^4 * (4^4 * (4^4 * (4^4 * 4^4) * 4^4) * 4^4) = cost4 := by
    norm_num [cost4]
  rw [k] at q
  exact q

theorem price_split (i : Fin 4) (b : i = 1 ∨ i = 3) (s : Bool) :
    Price B (selected B (slots N)) 4 (4*cost4) (splitAt i s) := by
  have u := selected_upper per (slots N)
  have z := Price.mul u (price_trace per size i b s true) (scalar (-1) (by norm_num))
  have e := Price.add (price_trace per size i b s false) z
  simp only [mul_one,mul_neg,← sub_eq_add_neg] at e
  exact e.relax u (by linarith)

def fee : ℝ := 64 * cost4

omit per size in
theorem fee_pos : 0 < fee := by
  have a := cost4_pos
  unfold fee
  linarith

theorem charged (k : ℕ) :
    Price B (selected B (slots N)) (4*k) (fee^k) (fun U => contrast U ^ k) := by
  have u := selected_upper per (slots N)
  apply Price.power u
  have q (i) (b : i = 1 ∨ i = 3) :=
    Price.add (price_split per size i b true) (price_split per size i b false)
  exact (Price.add (q 1 (Or.inl rfl)) (q 3 (Or.inr rfl))).relax u (by unfold fee; linarith)

#print axioms price_trace
#print axioms price_split
#print axioms fee_pos
#print axioms charged
end Surface
end ObliqueWilson.Time.Staple.Radius
