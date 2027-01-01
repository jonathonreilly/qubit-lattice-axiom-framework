import RadiusJensen

/-! Choose a single trial for the largest rotation response on
the moving plane. An empty trial covers the empty plane. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Spatial
open Response.Screen
open Sweep

namespace Links
open Overlap.Two
variable {a j : ℕ} {v : Obs G N}

variable (h : spatialTest a j v) (hn : 2 ≤ N)
include h hn

theorem best :
    ∃ w : Trial N, w.pinned a j ∧ 0 ≤ 2*w.gain β v - w.cost β ∧
      response β v j (fee β * (2*w.gain β v - w.cost β)) := by
  let I := (univ : Finset (Face N × Move)).filter fun t => (t.1.val.1 2).val = j
  let u := fun t : Face N × Move => Q β (Screen.jump β t.1 t.2 v)
  have mem (p : Face N) (i : Move) (e : (p.val.1 2).val = j) : (p,i) ∈ I :=
    mem_filter.mpr ⟨mem_univ _,e⟩
  by_cases b : I.Nonempty
  · obtain ⟨⟨p,i⟩,k,m⟩ := exists_max_image I u b
    obtain ⟨w,t,z⟩ := offer β p i hn h (mem_filter.mp k).2
    have l : 0 ≤ 2*w.gain β v - w.cost β :=
      nonneg_of_mul_nonneg_right ((Columns.nonneg β _).trans z) (fee_pos β)
    exact ⟨w,t,l,fun q e r => (m _ (mem q r e)).trans z⟩
  let w : Trial N := ⟨∅,by simp [Response.spaced],fun _ => (0,true),fun _ => 0⟩
  refine ⟨w,by simp [Trial.pinned,Trial.onPlane,w],by simp [Trial.gain,Trial.cost,w],?_⟩
  exact fun p t i => (b ⟨(p,i),mem _ _ t⟩).elim

def chargeFor (D : Finset (Site N)) :=
  (4*((D.card:ℝ)+1))^2 * (budget β D * fee β)

omit h hn [NeZero N] in
theorem chargeFor_pos (D : Finset (Site N)) : 0 < chargeFor β D :=
  mul_pos (by positivity) (mul_pos (budget_pos β) (fee_pos β))

theorem compare (ne : a ≠ j) (g : neutral j v) :
    ∃ w : Trial N, w.pinned a j ∧ 0 ≤ 2*w.gain β v - w.cost β ∧
      ∀ D : Finset (Site N), (∀ x ∈ D, (x 2).val = j) →
        Q β (v - avg D v) ≤ chargeFor β D * (2*w.gain β v - w.cost β) := by
  obtain ⟨w,b,nn,r⟩ := best β h hn
  refine ⟨w,b,nn,fun D d => average β D v ?_⟩
  intro R s
  have t := travel β ne g h d (mul_nonneg (fee_pos β).le nn) r R s
  rw [chargeFor,mul_assoc,mul_assoc]
  exact t.trans (mul_le_mul_of_nonneg_right
    (pow_le_pow_left₀ (by positivity) (by linarith) _)
    (mul_nonneg (budget_pos β).le (mul_nonneg (fee_pos β).le nn)))

#print axioms best
#print axioms chargeFor_pos
#print axioms compare
end Links
end Spatial
end ObliqueWilson.Time.Staple.Radius
