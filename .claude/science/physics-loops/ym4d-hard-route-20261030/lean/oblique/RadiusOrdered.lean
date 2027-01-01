import RadiusReadout

/-! An ordering of the tested sites suffices. More generally,
each pair needs one direction in which the test omits the
other site. No total ordering of the observations is required. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Spatial
open Response.Screen
variable (p : Face N) (i : Move)

structure Schedule (N : ℕ) [NeZero N] (j : ℕ) where
  D : Finset (Face N)
  sep : Response.spaced D
  plane : ∀ p ∈ D, (p.val.1 2).val = j
  move : Face N → Move
  A : Face N → Region N
  B : Face N → Region N
  sub : ∀ p ∈ D, (B p).sub (A p)
  omitSelf : ∀ p ∈ D, ¬ (B p).has p.val.1
  apart : ∀ p ∈ D, ∀ q ∈ D, p ≠ q → ¬(A p).has q.val.1 ∨ ¬(A q).has p.val.1

namespace Schedule
variable {j : ℕ} (s : Schedule N j)

def total (v : Obs G N) :=
  ∑ p ∈ s.D, Q β (signal β p (s.move p) (s.A p) (s.B p) v)

def supported (a : ℕ) := ∀ p ∈ s.D, (s.A p).sub (Sweep.wallsAt N a j)

def make (h : Face N → Obs G N) : Trial N := ⟨s.D,s.sep,s.move,h⟩

theorem diagonal_sum (h : Face N → Obs G N) (r : ∀ p ∈ s.D, (s.A p).reads (h p)) :
    (s.make h).cost β = ∑ p ∈ s.D, diagonal β p (s.move p) (h p) := by
  apply sum_congr rfl
  intro p hp
  rw [sum_eq_single_of_mem p hp]
  · simp [Trial.entry,make]
  intro q hq ne
  have a (p q : Face N) (hp : p ∈ s.D) (u : ¬ (s.A p).has q.val.1) :
      Screen.jump β q (s.move q) (h p) = 0 :=
    exterior β q _ (outside_kept q _ _ (r p hp) (Bool.eq_false_iff.mpr u))
  rw [Trial.entry,if_neg (Ne.symm ne)]
  simp only [make]
  rcases s.apart p hp q hq (Ne.symm ne) with l|l
  · rw [a p q hp l,Columns.sym,map_zero]
  rw [a q p hq l,map_zero]

theorem trial (v : Obs G N) {ε : ℝ} (ep : 0 < ε) :
    ∃ h : Face N → Obs G N, (∀ p ∈ s.D, (s.A p).reads (h p)) ∧
      s.total β v ≤ 6 * (2*(s.make h).gain β v - (s.make h).cost β) + ε := by
  let δ := ε/((s.D.card:ℝ)+1)
  have dp : 0 < δ := by unfold δ; positivity
  have eq : ((s.D.card:ℝ)+1)*δ = ε := mul_div_cancel₀ _ (by positivity)
  have a := fun p hp => readout β p (s.move p) (s.sub p hp) (s.omitSelf p hp) v dp
  choose! h r t using a
  refine ⟨h,r,?_⟩
  have u := sum_le_sum (s:=s.D) t
  rw [sum_add_distrib,sum_const,nsmul_eq_mul,← mul_sum,sum_sub_distrib,← mul_sum] at u
  rw [s.diagonal_sum β h r]
  simp only [total,Trial.gain,make]
  linarith only [u,dp,eq]

theorem lower (hn : 2 ≤ N) (v : Obs G N) :
    s.total β v ≤ 6 * Sweep.innovation β j v := by
  by_contra! bad
  obtain ⟨h,_,b⟩ := s.trial β v (half_pos (sub_pos.mpr bad))
  have k := (s.make h).lower β hn s.plane v
  linarith only [b,k,bad]

end Schedule

#print axioms Schedule.diagonal_sum
#print axioms Schedule.trial
#print axioms Schedule.lower
end Spatial
end ObliqueWilson.Time.Staple.Radius
