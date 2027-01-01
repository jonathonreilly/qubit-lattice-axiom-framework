import RadiusPinTransfer

/-! A field observable which has the same mixed response as one clover must reach a fixed size in Wilson units under one of 36 moves. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Pin
open Overlap.Two Tangent Spatial.Spin Information.Junction Columns

open Tube

def tracks (F : Obs G N) (a : ℝ) :=
  ∀ (U : Field G N) (p q : Bool → G.Carrier), change U p q F = a * change U p q (clover N)

def tryPair (d : Step) (k : Noise.Choice) (U : Field G N) :=
  twoLinks U (spin d k.1 k.2.2.1) (spin d k.2.1 k.2.2.2)

def visible (L : ℝ) (F : Obs G N) := {U | 1/3840 ≤ L * |F U|}

omit [NeZero N]

theorem frame_sum (hn : 5 ≤ N) (F : Obs G N) (h : tracks F 1) (d : Step) (U : Field G N) :
    (d.y^2/4)^2 ≤ ∑ i, ∑ j, (change U (spin d i) (spin d j) F)^2 := by
  have a (i j : Fin 3) : change U (spin d i) (spin d j) F =
      -(d.y^2/4) * contraction (Noise.frame (electric U) (U 0 1)⁻¹ i.succ)
        (Noise.frame (magnetic U) (U (-axisAt N 1) 1) j.succ) :=
    (h U (spin d i) (spin d j)).trans ((one_mul _).trans (picked U hn d i j))
  simp_rw [a,mul_pow,neg_sq,← mul_sum]
  exact le_mul_of_one_le_right (sq_nonneg _) (Noise.nine (electric U) (U 0 1)⁻¹
    (magnetic U) (U (-axisAt N 1) 1))

theorem detect (hn : 5 ≤ N) {L : ℝ} (lp : 1 ≤ L) {d : Step} (eq : 80 * L * d.y^2 = 1)
    (F : Obs G N) (h : tracks F 1) (U : Field G N) :
    ∃ k : Noise.Choice, tryPair d k U ∈ visible L F := by
  by_contra! miss
  have w (i j : Fin 3) :
      (change U (spin d i) (spin d j) F)^2 < (4*(d.y^2/48))^2 := by
    apply Noise.small_delta
    intro s t
    apply lt_of_mul_lt_mul_left _ (by linarith only [lp] : 0 ≤ L)
    have c : L * |F (twoLinks U (spin d i s) (spin d j t))| < 1/3840 :=
      lt_of_not_ge (miss (i,j,s,t))
    linarith only [c,eq]
  have a := sum_lt_sum_of_nonempty (s:=univ) univ_nonempty
    (fun i _ => sum_lt_sum_of_nonempty (s:=univ) univ_nonempty (fun j _ => w i j))
  have e := (frame_sum hn F h d U).trans_lt a
  norm_num [nsmul_eq_mul] at e
  linarith only [e]

#print axioms frame_sum
#print axioms detect
end Pin
end ObliqueWilson.Time.Staple.Radius
