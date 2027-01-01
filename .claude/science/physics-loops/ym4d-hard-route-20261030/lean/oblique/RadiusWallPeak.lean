import RadiusWallWindow

/-! A single central sign change after aligning a bounded neighborhood attains the required trace pattern. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Surface
open Overlap.Two Ward LinkMirror

open Spatial.Links Tube
def central (N : ℕ) : Field G N := changeOne 0 0 Seam.minus

omit [NeZero N]
variable (U : Field G N) (hn : 4 ≤ N) (i : Fin 4) (a : i ≠ 0)

include hn a
theorem trace_peak (s t : Bool) :
    traceAt i s t (central N * U) =
      if t then -traceAt i s t U else traceAt i s t U := by
  have q : offset (N:=N) i s ≠ 0 := by
    cases s <;> simp [offset,Pi.single_neg,show (Pi.single i 1 : Site N) ≠ 0 from unit_ne hn i]
  have r : (offset i s - Pi.single 0 1 : Site N) ≠ 0 := by
    intro k
    have h := congrFun (sub_eq_zero.mp k) i
    apply z1 hn
    cases s <;> simpa [offset,a] using h
  have d : -(Pi.single 0 1 : Site N) ≠ 0 := neg_ne_zero.mpr (unit_ne hn 0)
  let X := Shear.edge U 0 i s * Shear.edge U (offset i s) 0 t *
    (Shear.edge U (offset 0 t) i s)⁻¹
  have w : plaquette (central N * U) i 0 s t =
      X * (Shear.edge (central N * U) 0 0 t)⁻¹ := by
    simp only [plaquette,X,Shear.edge,Pi.mul_apply,central,changeOne,q,r,a,
      false_and,and_false,↓reduceIte,one_mul]
  unfold traceAt
  rw [w]
  change _ = if t then -τ (X * (Shear.edge U 0 0 t)⁻¹) else τ (X * (Shear.edge U 0 0 t)⁻¹)
  cases t
  · simp [Shear.edge,central,changeOne,d]
  have e : Shear.edge (central N * U) 0 0 true = Seam.minus * U 0 0 := by
    simp [Shear.edge,central,changeOne]
  rw [e]
  have k := Seam.center_inverse X (U 0 0) 1
  rw [mul_one,mul_one] at k
  exact k

omit a in
theorem align {u : ℝ} (h : ∀ x ∈ window N, ∀ k, Line.defect (U x k) ≤ u) :
    8-128*u ≤ contrast (central N * U) := by
  have r (i : Fin 4) (b : i = 1 ∨ i = 3) (s : Bool) :
      2-32*u ≤ splitAt i s (central N * U) := by
    have a : i ≠ 0 := by rcases b with rfl|rfl <;> decide
    simp only [splitAt,trace_peak U hn i a,Bool.false_eq_true,↓reduceIte]
    linarith only [close_face i b U s true h,close_face i b U s false h]
  unfold contrast
  linarith only [r 1 (Or.inl rfl) true,r 1 (Or.inl rfl) false,
    r 3 (Or.inr rfl) true,r 3 (Or.inr rfl) false]

#print axioms trace_peak
#print axioms align
end Surface
end ObliqueWilson.Time.Staple.Radius
