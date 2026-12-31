import WilsonPlaneApproximation

/-! Each failed uniform estimate permits a fixed step with prescribed
coefficient magnitude. The initial squared norm pays for every step. -/
noncomputable section
open Finset
namespace ObliqueWilson.Time.TraceApprox
open Overlap.Two Response

variable (β : ℝ) {ε : ℝ} (bp : 0 < β) (ep : 0 < ε)

def initial := Real.exp β + Real.exp β / β

include ep in
theorem descent (r : ℝ) (h : ε < |r|) :
    ∃ c : ℝ, c^2 = (ε / Real.exp β)^2 ∧
      ε^2 / Real.exp β ≤ 2*c*r - c^2*Real.exp β := by
  have e : (ε / Real.exp β)^2 * Real.exp β = ε^2 / Real.exp β := by field_simp
  have k : ε^2 / Real.exp β = ε / Real.exp β * ε := by field_simp
  have p : 0 ≤ ε / Real.exp β := by positivity
  rcases lt_abs.mp h with a|a
  · exact ⟨_,rfl,by linarith only [e,k,mul_le_mul_of_nonneg_left a.le p]⟩
  refine ⟨-(ε / Real.exp β),neg_sq _,?_⟩
  rw [neg_sq]
  linarith only [e,k,mul_le_mul_of_nonneg_left a.le p]

include bp ep in
theorem greedy :
    ∃ (ι : Type) (_ : Fintype ι) (v : ι → SU) (c : ι → ℝ),
      (∀ y, |target β y - reading β v c y| ≤ ε) ∧
      ((∑ j, c j^2) * Fintype.card ι) * ε^2 ≤ (initial β)^2 := by
  classical
  by_contra fail
  have step (n : ℕ) : ∃ (ι : Type) (_ : Fintype ι) (v : ι → SU) (c : ι → ℝ),
      Fintype.card ι = n ∧ (∀ j, c j ^ 2 = (ε / Real.exp β)^2) ∧
      distance β v c + n * (ε^2 / Real.exp β) ≤ initial β := by
    induction n with
    | zero =>
      refine ⟨Fin 0,inferInstance,fun _ => 1,fun _ => 0,rfl,fun i => Fin.elim0 i,?_⟩
      simp [distance,initial]
    | succ n ih =>
      obtain ⟨ι,a,v,c,card,cost,b⟩ := ih
      have bad : ¬∀ y, |target β y - reading β v c y| ≤ ε := by
        intro good
        refine fail ⟨ι,a,v,c,good,?_⟩
        have s := le_trans (le_add_of_nonneg_left (nonnegative β v c bp)) b
        simp only [cost,sum_const,card_univ,nsmul_eq_mul,card]
        rw [show n * (ε / Real.exp β)^2 * n * ε^2 = (n * (ε^2 / Real.exp β))^2 by ring]
        exact pow_le_pow_left₀ (by positivity) s _
      push Not at bad
      obtain ⟨y,hy⟩ := bad
      obtain ⟨z,s,k⟩ := descent β ep _ hy
      refine ⟨Option ι,inferInstance,extend v y,extend c z,by simp [card],?_,?_⟩
      · rintro (_|i)
        · exact s
        exact cost i
      rw [increment,Nat.cast_succ]
      linarith only [b,k]
  obtain ⟨n,b⟩ := exists_nat_gt (initial β / (ε^2 / Real.exp β))
  obtain ⟨ι,a,v,c,_,_,s⟩ := step n
  exact (not_le.mpr ((div_lt_iff₀ (by positivity)).mp b))
    ((le_add_of_nonneg_left (nonnegative β v c bp)).trans s)

#print axioms descent
#print axioms greedy
end ObliqueWilson.Time.TraceApprox
