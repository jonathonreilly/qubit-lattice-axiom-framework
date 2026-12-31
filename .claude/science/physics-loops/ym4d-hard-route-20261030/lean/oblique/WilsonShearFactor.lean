import WilsonShearBalance

/-! At a fixed even separation, doubling the three geometric
lengths loses at most a factor of 64. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)
namespace Smear
variable {t B : ℕ}

def avg (N t : ℕ) [NeZero N] := expand (spatial N t) (clover N)

theorem avg_odd (t : ℕ) : avg N t ∈ oddSlab :=
  on_slice zero_time

theorem as_avg (T : Fin 4 → ℕ) (h : ∀ i, i ≠ 2 → T i = t) :
    field N T = avg N t := by
  have eq : law3 T = spatial N t := by
    funext x
    apply prod_congr rfl
    intro i _
    by_cases a : i = 2
    · simp [line,a]
    · rw [h i a]
  rw [field,avg,eq]

variable {s a : ℕ} (per : N = 2*B) (lo : 4 ≤ a) (hi : a+4 ≤ B)
include per lo hi in
theorem three_steps (st : s ≤ t) (le : t ≤ 2*s) :
    V β (avg N t) (2*a) ≤ V β (avg N s) (2*a) ∧
    V β (avg N s) (2*a) ≤ 64 * V β (avg N t) (2*a) := by
  rcases st.eq_or_lt with h|h
  · rw [h]
    exact ⟨le_rfl,by linarith only [pos β per lo hi (avg_odd t)]⟩
  let x : Fin 4 → ℕ := ![s,s,s,s]
  let y : Fin 4 → ℕ := ![t,s,s,s]
  let z : Fin 4 → ℕ := ![t,t,s,s]
  let u : Fin 4 → ℕ := ![t,t,s,t]
  have v := one_step β per lo hi (i:=0) (S:=x) (T:=y) (by decide)
    (by intro j hj; fin_cases j <;> first | rfl | exact (hj rfl).elim) h le
  have w := one_step β per lo hi (i:=1) (S:=y) (T:=z) (by decide)
    (by intro j hj; fin_cases j <;> first | rfl | exact (hj rfl).elim) h le
  have r := one_step β per lo hi (i:=3) (S:=z) (T:=u) (by decide)
    (by intro j hj; fin_cases j <;> first | rfl | exact (hj rfl).elim) h le
  rw [as_avg (t:=s) x (by intro j _; fin_cases j <;> rfl)] at v
  rw [as_avg (t:=t) u (by intro j hj; fin_cases j <;> first | rfl | exact (hj rfl).elim)] at r
  exact ⟨r.1.trans (w.1.trans v.1),by linarith only [v.2,w.2,r.2]⟩

#print axioms avg_odd
#print axioms as_avg
#print axioms three_steps
end Smear
end ObliqueWilson.Time.Shear
