import WilsonSliceInterior

/-!
Choose the amplitudes that optimize the diagonal quadratic form.
A vanishing price contributes zero. Keep the ordinary sum in the
bound to retain information on the interaction of adjacent moves.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Time.Shift.Interior
open Fold Wave Response
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N] {w : Shift N} {n : ℕ} (s : Interior w n) (β : ℝ) (c : ℕ → ℝ)

def amplitude (i : ℕ) :=
  let f := w.nextField β (i+1)
  (c i+c (i+1)) * (s.j i).slope β f / (s.j i).price β f

def score :=
  ∑ i ∈ range n, (c i+c (i+1))^2 * (s.j i).saving β (w.nextField β (i+1))

theorem scoring :
    s.charge β (s.amplitude β c) c = s.score β c ∧ s.bill β (s.amplitude β c) = s.score β c := by
  constructor
  · unfold charge score
    apply sum_congr rfl
    intro i _
    simp only [amplitude,Sweep.saving,div_eq_mul_inv]
    ring
  · unfold bill score
    apply sum_congr rfl
    intro i _
    simp only [amplitude,Sweep.saving]
    by_cases e : (s.j i).price β (w.nextField β (i+1)) = 0
    · simp [e]
    field_simp

theorem sharpen :
    s.score β c ^ 2 ≤ (2*s.score β c - s.ordinary β (s.amplitude β c)) *
      w.weighted β c (n+1) := by
  have l := s.estimate β (s.amplitude β c) c
  rwa [(s.scoring β c).1,(s.scoring β c).2] at l

theorem score_nn : 0 ≤ s.score β c :=
  sum_nonneg fun _ _ => mul_nonneg (sq_nonneg _) (Sweep.nonneg _ _ _)

theorem score_le :
    s.score β c ≤ 2*w.weighted β c (n+1) := by
  have a : 0 ≤ s.ordinary β (s.amplitude β c) := (Wave.square (law G N β)).pos _
  have b : 0 ≤ w.weighted β c (n+1) := by
    rw [← w.alternated]
    exact (Wave.square (law G N β)).pos _
  rcases (s.score_nn β c).eq_or_lt with e|e
  · rw [← e]
    exact mul_nonneg (by norm_num) b
  apply le_of_mul_le_mul_left _ e
  linarith only [s.sharpen β c,mul_nonneg a b]

theorem spaced_le (h : s.spaced) :
    s.score β c ≤ w.weighted β c (n+1) := by
  have a := s.sharpen β c
  rw [s.equal_cost β _ h,(s.scoring β c).2,two_mul,add_sub_cancel_right,sq] at a
  rcases (s.score_nn β c).eq_or_lt with e|e
  · rw [← e,← w.alternated]
    exact (Wave.square (law G N β)).pos _
  exact le_of_mul_le_mul_left a e

#print axioms scoring
#print axioms sharpen
#print axioms score_le
#print axioms spaced_le
end ObliqueWilson.Time.Shift.Interior
