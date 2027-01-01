import RadiusNoiseMoves

/-! The 36 preimages are charged to one common event, with an error less than one unit of the outside probability. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Noise
open Overlap.Two Tangent Spatial.Spin Information.Junction

variable {d : Step} {K S : Set (Field G N)} (hn : 4 ≤ N) (bp : 0 ≤ β)
  (dy : 0 < d.y) (fit : 80 * β * d.y^2 ≤ 1)
  (mk : MeasurableSet K) (inv : Outside K) (ms : MeasurableSet S) (sub : S ⊆ K)

include hn bp dy fit mk inv ms sub

theorem moved_cost (k : Choice) :
    (law G N β).real (move d k ⁻¹' S) ≤ 810000000 * (law G N β).real S +
      19/1000 * (law G N β).real K := by
  obtain ⟨i,j,s,t⟩ := k
  let D := turn d j (upper N) t ⁻¹' S
  have r : D ⊆ K :=
    (Set.preimage_mono sub).trans_eq (both_inv hn inv d j t).2
  have a := preimage β d i 0 bp dy fit (by omega) s (t:=100) (by norm_num)
    ((turn_cont d j (upper N) t).measurable ms) mk r (fun b => (both_inv hn inv d i b).1)
  have b := preimage β d j (upper N) bp dy fit (by omega) t (t:=100000) (by norm_num)
    ms mk sub (fun c => (both_inv hn inv d j c).2)
  have e : move (N:=N) d (i,j,s,t) = turn d j (upper N) t ∘ turn d i 0 s :=
    funext fun U => move_pair hn U (spin d i s) (spin d j t)
  rw [e,Set.preimage_comp]
  linarith only [a,b]

theorem covered (all : K ⊆ ⋃ k : Choice, move d k ⁻¹' S) :
    (law G N β).real K ≤ 100000000000 * (law G N β).real S := by
  have h := (measureReal_mono (μ:=law G N β) all).trans
    ((measureReal_iUnion_fintype_le _).trans
      (sum_le_sum (fun i _ => moved_cost β hn bp dy fit mk inv ms sub i)))
  rw [sum_const,card_univ,nsmul_eq_mul,show Fintype.card Choice = 36 by simp [Choice]] at h
  push_cast at h
  linarith only [h,measureReal_nonneg (μ:=law G N β) (s:=S)]

#print axioms moved_cost
#print axioms covered
end Noise
end ObliqueWilson.Time.Staple.Radius
