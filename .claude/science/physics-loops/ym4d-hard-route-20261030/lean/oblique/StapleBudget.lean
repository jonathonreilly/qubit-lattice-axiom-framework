import StapleProduct

/-! For a reference of inverse polynomial size, a logarithmic
sum of return losses suffices. Unused steps contribute zero. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Response Columns Shear
attribute [local instance] Response.countable Response.prob
namespace Triple
open Strip
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

open _root_.ObliqueWilson.Time.Staple.Binary
def loss (I : Finset ℕ) (K : ℕ → ℝ) (i : ℕ) : ℝ :=
  if i ∈ I then 1/(16*(K i)^2) else 0

def remain (I : Finset ℕ) (K : ℕ → ℝ) (i : ℕ) := 1 - loss I K i

variable {I : Finset ℕ} {K : ℕ → ℝ}

theorem nonneg (h : ∀ i ∈ I, 1 ≤ K i) (i : ℕ) : 0 ≤ remain I K i := by
  by_cases a : i ∈ I
  · unfold remain loss
    rw [if_pos a]
    exact (range_factor (h i a)).1.le
  simp [remain,loss,a]

theorem budget {s d : ℕ} (hs : 0 < s) (h : ∀ i ∈ I, 1 ≤ K i)
    (b : (d:ℝ) * Real.log s ≤ ∑ i ∈ range s, loss I K i) :
    (s:ℝ)^d * (∏ i ∈ range s, remain I K i) ≤ 1 := by
  have a := prod_le_prod (s:=range s) (fun i _ => Triple.nonneg h i)
    (fun i _ => show remain I K i ≤ Real.exp (-loss I K i) by
      rw [remain,sub_eq_neg_add]
      exact Real.add_one_le_exp _)
  rw [← Real.exp_sum,sum_neg_distrib] at a
  have w := mul_le_mul_of_nonneg_left a (show 0 ≤ (s:ℝ)^d by positivity)
  have e : (s:ℝ)^d = Real.exp (d * Real.log s) := by
    rw [Real.exp_nat_mul,Real.exp_log (by positivity : (0:ℝ) < s)]
  refine w.trans ?_
  rw [e,← Real.exp_add,Real.exp_le_one_iff]
  linarith only [b]

theorem from_events {a b j : ℕ} {H : Finset ℕ} {k : ℝ} (p : 1 ≤ k)
    (h : ∀ i ∈ H, i = a ∨ i = b)
    (cmp : Decisions β (planes N {a,b}) (planes N (insert j H)) (planes N H) k) :
    test (N:=N) β a b j H (Binary.factor k) := by
  intro g kg
  refine Binary.conditional β (Binary.compare β cmp) kg p ?_ ?_
  · intro i m
    rw [Strip.has,mem_insert,mem_singleton]
    exact h _ ((Strip.has _ _).mp m)
  · intro i m
    exact (Strip.has _ _).mpr (mem_insert_of_mem ((Strip.has _ _).mp m))

theorem skip (a b j : ℕ) (H : Finset ℕ) : test (N:=N) β a b j H 1 := by
  intro g _
  rw [one_mul]
  exact sub_le_sub (Strip.ceiling β _ g) le_rfl

#print axioms budget
#print axioms from_events
#print axioms skip

end Triple
end ObliqueWilson.Time.Staple
