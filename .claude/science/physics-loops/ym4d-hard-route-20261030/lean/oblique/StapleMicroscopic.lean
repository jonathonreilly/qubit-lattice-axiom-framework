import StapleWalls

/-! An elementary reverse test. A non-negligible correlation at
lag ten provides a lower bound at all larger even lags before
the second wall. It needs no transfer matrix spectrum. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Response Columns Shear
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

variable {B r : ℕ} (per : N = 2*B) (low : 5 ≤ r) (high : r+4 ≤ B)

include per low high in
theorem retention (K : ℕ)
    (first : 4 ≤ (2:ℝ)^K * V β (clover N) 10) :
    4 ≤ (2:ℝ)^(K*(r-4)) * V β (clover N) (2*r) := by
  have lo : 4 ≤ r := by omega
  let u (i : ℕ) := V β (clover N) (2*(4+i))
  let x (i : ℕ) := predictAt β per lo high (clover N) (4+i)
  let c := (2:ℝ)^K
  have cp : 0 < c := by unfold c; positivity
  have init : u 0 ≤ 4 := by
    have s := walls β per (show 4 ≤ 4 by decide) (by omega) (N:=N) odd
    unfold u
    rw [← s]
    refine le_trans ?_ (Shear.moment β N)
    apply min_square (law G N β)
    exact (project_test _ _ _ _ _ _ (project_kept _ _ _ _ _)).symm
  have log_cvx (i : ℕ) (a : i+6 ≤ r) : u (i+1)^2 ≤ u i * u (i+2) := by
    have t : bil β (x i) (x (i+2))^2 ≤ Q β (x i) * Q β (x (i+2)) :=
      Orbit.cs β _ _
    unfold x at t
    rw [Shear.gram β per lo high odd (by omega) (by omega) (by omega) (by omega),
      Shear.diagonal β per lo high odd (by omega) (by omega),
      Shear.diagonal β per lo high odd (by omega) (by omega),
      show 4+i+(4+(i+2)) = 2*(4+(i+1)) by omega] at t
    exact t
  have pos (i : ℕ) (a : i+4 ≤ r) : 0 ≤ u i := by
    unfold u
    rw [← Shear.diagonal β per lo high odd (by omega) (by omega)]
    exact Columns.nonneg _ _
  have run (i : ℕ) (a : i+5 ≤ r) :
      4 ≤ c^(i+1) * u (i+1) ∧ u i ≤ c * u (i+1) := by
    induction i with
    | zero =>
      rw [pow_one]
      exact ⟨first,init.trans first⟩
    | succ i ih =>
      obtain ⟨v,w⟩ := ih (by omega)
      have p := pos_of_mul_pos_right (lt_of_lt_of_le (by norm_num : (0:ℝ) < 4) v)
        (by positivity)
      have z : u (i+1) ≤ c * u (i+2) := by
        apply le_of_mul_le_mul_left _ p
        rw [← sq]
        exact (log_cvx i a).trans ((mul_le_mul_of_nonneg_right w (pos _ (by omega))).trans_eq
          (by ring))
      refine ⟨v.trans ?_,z⟩
      rw [pow_succ c (i+1),mul_assoc]
      exact mul_le_mul_of_nonneg_left z (by positivity)
  have v := (run (r-5) (by omega)).1
  unfold u c at v
  rwa [show r-5+1 = r-4 by omega,show 4+(r-4)=r by omega,← pow_mul] at v

#print axioms retention
end ObliqueWilson.Time.Staple
