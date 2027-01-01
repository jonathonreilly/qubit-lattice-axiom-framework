import StapleNoise

/-! Every finite volume admits strict contraction at any width
by a plane refresh. The constant here deteriorates with area. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Response Columns Shear
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}
namespace Strip
variable {s j : ℕ} {H : Finset ℕ} {q : ℝ}

theorem discard (K : Finset ℕ) (j : ℕ) (out : j ∉ K)
    (g h : Obs G N) (r : (rest N j).reads g)
    (k : (planes N (insert j K)).reads h) :
    (rest N j).avg (g-h) = g - (planes N K).avg h := by
  let A := rest N j
  let B := planes N K
  have x (U V : Field G N) : h (A.join U V) = h (B.join U V) := by
    apply Band.same_kept _ k
    intro i a
    have u : A.has i ↔ B.has i := by
      change (planes N (insert j K)).has i at a
      rw [has,mem_insert] at a
      rw [off,has]
      rcases a with e|e
      · simp [e,out]
      exact iff_of_true (by rintro z; exact out (z ▸ e)) e
    unfold Region.has at u
    simp only [Region.join,sew,u]
  ext U
  change (∫ V, (g-h) (A.join U V) ∂base G N) =
    g U - ∫ V, h (B.join U V) ∂base G N
  have c : Continuous (fun V => h (B.join U V)) :=
    h.continuous.comp ((sew_cont B.d B.k).comp (continuous_const.prodMk continuous_id))
  have v (V) : g (A.join U V) = g U := r U V
  simp only [ContinuousMap.sub_apply,v,x,integral_sub (integrable_const _) (integrable _ c),
    integral_const,probReal_univ,one_smul]

theorem finite_window (N : ℕ) [NeZero N] (s : ℕ) :
    Window β N s (1 - fraction β N) := by
  intro L j a b K _ sep g hg
  have z := L.span
  have r : (rest N j).reads g := by
    refine (edges L K).reads_mono _ ?_ hg
    intro i k
    rw [off]
    rcases (ends L K i).mp k with e|e|e
    · omega
    · omega
    have := sep _ e
    omega
  have out : j ∉ K := by intro k; have := sep _ k; omega
  let A := planes N (insert j K)
  let B := planes N K
  let v := A.given ct β g
  have k : A.reads v := project_kept _ _ _ _ _
  have e : Q β (g-v) = Q β g - Q β v :=
    difference β g v (project_test _ _ _ _ g _ k).symm
  have u := noise β j (g-v)
  rw [discard K j out g v r k,e] at u
  have m := optimal β B g (B.avg v) (B.reads_avg _)
  change Q β v - Q β (B.given ct β g) ≤ (1-fraction β N) * (Q β g - Q β (B.given ct β g))
  linarith only [u,mul_le_mul_of_nonneg_left m
    (show 0 ≤ fraction β N from (Real.exp_pos _).le)]

theorem strict (N : ℕ) [NeZero N] :
    0 ≤ 1-fraction β N ∧ 1-fraction β N < 1 := by
  unfold fraction
  exact ⟨sub_nonneg.mpr (Real.exp_le_one_iff.mpr (neg_nonpos.mpr (by positivity))),
    sub_lt_self _ (Real.exp_pos _)⟩

#print axioms discard
#print axioms finite_window
#print axioms strict
end Strip
end ObliqueWilson.Time.Staple
