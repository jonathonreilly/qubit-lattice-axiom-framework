import WilsonSliceBenefit

/-!
Remove a site together with its image under interchange of the
two transverse axes. This keeps every intermediate region admissible.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Tilt
open Fold Wave Information Response Response.Screen
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} (A : Region N) (p : Face N)

def remain (x : Site N) := A.has x ∧ x ≠ p.val.1 ∧ mirror x ≠ p.val.1

theorem stable (x : Site N) : A.has (mirror x) ↔ A.has x := by simp [Region.has,A.d.stable]

theorem symmetric (x : Site N) : remain A p (mirror x) ↔ remain A p x := by
  simp only [remain,stable,mirror_mirror]
  exact and_congr_right fun _ => and_comm

open scoped Classical in
def erase : Region N where
  d :=
    { r := fun x => if remain A p x ↔ remain A p 0 then 0 else 1
      stable := by intro x; simp only [symmetric]
      origin := by simp
      near := by intros; split_ifs <;> omega
      face := by intros; split_ifs <;> omega }
  k i := decide ((i = 0) ↔ remain A p 0)

theorem membership (x : Site N) : (erase A p).has x ↔ remain A p x := by
  simp only [erase,Region.has,decide_eq_true_eq]
  split_ifs <;> simp_all
  tauto

theorem shrinks : (erase A p).sub A := fun x hx => ((membership A p x).mp hx).1
theorem hidden : ¬ (erase A p).has p.val.1 := by simp [membership,remain]

theorem retained (B : Region N) (s : B.sub A) (h : ¬ B.has p.val.1) : B.sub (erase A p) := by
  intro x hx
  refine (membership A p x).mpr ⟨s x hx,?_,?_⟩
  · exact fun z => h (z ▸ hx)
  · intro z
    have e := (stable B x).mpr hx
    exact h (z ▸ e)

variable [NeZero N] (β : ℝ) (i : Move)

open scoped Classical in
def fraction : ℝ :=
  if A.has p.val.1 then payoff β A p i / size β A else 0

theorem monotone (B : Region N) (s : B.sub A) : size β B ≤ size β A := by
  have a : 0 ≤ energyOf β (mean β A - mean β B) := (Wave.square _).pos _
  rw [loss β A B s] at a
  exact sub_nonneg.mp a

theorem decay (out : outside p (src ct N)) :
    size β (erase A p) ≤ Real.exp (-fraction A p β i) * size β A := by
  have a := energy_nn β A
  have e := monotone A β _ (shrinks A p)
  rcases a.eq_or_lt with z|z
  · rw [← z,mul_zero]
    exact e.trans z.ge
  by_cases v : A.has p.val.1
  · refine le_trans ?_ (mul_le_mul_of_nonneg_right (Real.add_one_le_exp _) a)
    rw [add_mul,neg_mul,fraction,if_pos v,div_mul_cancel₀ _ z.ne',one_mul]
    linarith only [gain β A _ p i v (shrinks A p) (hidden A p) out]
  · simpa [fraction,v] using e

#print axioms retained
#print axioms decay
end ObliqueWilson.Time.Tilt
