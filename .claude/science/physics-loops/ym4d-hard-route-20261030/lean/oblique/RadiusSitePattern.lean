import RadiusSiteCell

/-! Each label names one selected slice. Copy the selection from that slice at every time when the label string is constant. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Board
open Columns
variable {B : ℕ}

variable (j : Fin 4) (m : Site N → Bool) (c : ℝ)

def pattern (r t : ZMod N) (U : Field G N) :=
  ∑ x ∈ sitesAt N j, if m (Pi.single j r+x) then siteCell j x c t U - 3500 else 0

def frozen (r : ZMod N) (x : Site N) := m (Function.update x j r)

theorem pattern_fits (per : N = 2*B) (r : ZMod N) :
    Fits B (pattern j m c r) := by
  have p := fun x hx => site_fits j x c per hx
  constructor
  · intro t
    apply continuous_finsetSum
    intro x hx
    split_ifs
    · exact ((p x hx).cont t).sub continuous_const
    exact continuous_const
  · intro t u U
    exact sum_congr rfl fun x hx => by rw [(p x hx).slide]
  · intro t U
    exact sum_congr rfl fun x hx => by rw [(p x hx).refl]
  intro k hk U V e
  exact sum_congr rfl fun x hx => by rw [(p x hx).read _ hk U V e]

theorem above_bill (cp : 0 ≤ c) (U : Field G N) :
    bill m c (field j U) ≤ logField (pattern j m c) id U := by
  rw [bill,← plane_sum j]
  apply sum_le_sum
  intro t _
  unfold pattern
  apply sum_le_sum
  intro x _
  simp only [id_eq]
  split_ifs
  · exact sub_le_sub (site_le j x c cp t U) le_rfl
  exact le_rfl

theorem freeze_at {x : Site N} (e : x ∈ sitesAt N j) (r t : ZMod N) :
    frozen j m r (Pi.single j t+x) = m (Pi.single j r+x) := by
  apply congrArg m
  funext i
  by_cases h : i = j
  · simp [h,zero_plane j x e]
  simp [h]

theorem repeated (r : ZMod N) (U : Field G N) :
    logField (pattern j m c) (fun _ => r) U = bill (frozen j m r) (2*c) (field j U) := by
  rw [bill,← plane_sum j]
  unfold logField pattern
  conv_lhs => rw [sum_comm]
  conv_rhs => rw [sum_comm]
  refine sum_congr rfl fun x hx => ?_
  simp only [freeze_at j m hx]
  by_cases h : m (Pi.single j r+x)
  · simp only [if_pos h,sum_sub_distrib,site_sum]
  simp only [if_neg h,sum_const_zero]

#print axioms pattern_fits
#print axioms above_bill
#print axioms freeze_at
#print axioms repeated
end Board
end ObliqueWilson.Time.Staple.Radius
