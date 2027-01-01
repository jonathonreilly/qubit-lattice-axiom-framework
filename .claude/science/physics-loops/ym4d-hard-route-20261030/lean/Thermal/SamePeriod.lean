import Thermal.Refresh

/-! A general positive transfer can have arbitrarily small
pressure and arbitrarily large information at period four.
There are no spatial plaquettes in this example. -/

namespace GapChain.Thermal
noncomputable section
open Matrix
variable {d : ℕ} {x a : ℝ}

def fourInfo (T : Matrix (Fin (d+1)) (Fin (d+1)) ℝ) :=
  ∑ i, ∑ j, refreshLaw T i j * Real.log (refreshLaw T i j /
    ((∑ l, refreshLaw T i l) * (∑ l, refreshLaw T l j)))

def fourPressure (T : Matrix (Fin (d+1)) (Fin (d+1)) ℝ) :=
  2 * Real.log (T^4).trace - Real.log (T^8).trace

theorem refresh_other (d : ℕ) (x : ℝ) (i : Fin (d+1)) :
    (∑ j, refreshLaw (refresh d x) j i) = 1/((d:ℝ)+1) := by
  rw [← refresh_marginal d x i]
  apply Finset.sum_congr rfl
  intro j _
  rw [refreshLaw,refreshLaw,refresh_sq]
  have hh : refresh d (x^2) j i = refresh d (x^2) i j :=
    congrArg (fun M => M i j) (refresh_symm d (x^2))
  rw [hh]

theorem mass_log {p q : ℝ} (hp : 0 < p) (hq : 0 < q) :
    p-q ≤ p * Real.log (p/q) := by
  have hh := mul_le_mul_of_nonneg_left (Real.one_sub_inv_le_log_of_pos (div_pos hp hq)) hp.le
  rw [inv_div,mul_sub,mul_one,mul_div_cancel₀ _ hp.ne'] at hh
  exact hh

theorem diag_price {p D : ℝ} (hp : 0 < p) (hD : 0 < D) :
    p + p * Real.log D - 1/D ≤ p * Real.log (p/((1/D)*(1/D))) := by
  have he := mass_log hp (by positivity : 0 < 1/D)
  rw [show p/((1/D)*(1/D)) = (p/(1/D))*D by field_simp,
    Real.log_mul (by positivity) hD.ne']
  linarith only [he]

theorem diagonal_test {D : ℝ} (hD : D = (d:ℝ)+1) (p : Fin (d+1) → ℝ)
    (hp : ∀ j, 0 < p j) (hm : ∑ j, p j = 1/D) (i : Fin (d+1)) :
    p i * Real.log D - 1/D ≤ ∑ j, p j * Real.log (p j / ((1/D)*(1/D))) := by
  have hd : 0 < D := by rw [hD]; positivity
  have he (j) : p j + (if i=j then p i * Real.log D - 1/D else 0) - (1/D)*(1/D) ≤
      p j * Real.log (p j / ((1/D)*(1/D))) := by
    by_cases hh : i=j
    · subst j
      rw [if_pos rfl]
      linarith only [diag_price (hp i) hd,sq_nonneg (1/D)]
    · rw [if_neg hh,add_zero]
      exact mass_log (hp j) (by positivity)
  refine le_trans ?_ (Finset.sum_le_sum (s := Finset.univ) (fun j _ => he j))
  rw [Finset.sum_sub_distrib,Finset.sum_add_distrib,hm]
  simp only [Finset.sum_ite_eq,Finset.mem_univ,if_true,Finset.sum_const,
    Finset.card_univ,Fintype.card_fin,nsmul_eq_mul,Nat.cast_add,Nat.cast_one,← hD]
  field_simp
  linarith

theorem refresh_bound (d : ℕ) (hx : 0 < x) (hu : x < 1) (ha : d*x^4 = a) :
    a/(1+a)*Real.log ((d:ℝ)+1) - 1 ≤ fourInfo (refresh d x) := by
  have hx2 := pow_pos hx 2
  have hlt := pow_lt_one₀ hx.le hu (show 2 ≠ 0 by decide)
  have hd : 0 < (d:ℝ)+1 := by positivity
  have ha' : 0 ≤ a := ha ▸ (by positivity : 0 ≤ (d:ℝ)*x^4)
  have hl : 0 ≤ Real.log ((d:ℝ)+1) := Real.log_nonneg (by simp)
  let T := refresh d x
  have hp (i j) : 0 < refreshLaw T i j := by
    unfold refreshLaw T
    rw [refresh_sq,refresh_four,refresh_trace]
    exact div_pos (pow_pos (refresh_entry hx2 hlt _ _) 2) (by positivity)
  have hn (i) : x^4/(1+a) ≤ refreshLaw T i i := by
    unfold refreshLaw T
    rw [refresh_sq,refresh_four,refresh_trace,ha]
    apply div_le_div_of_nonneg_right _ (by positivity)
    rw [show 4=2*2 by decide,pow_mul]
    apply pow_le_pow_left₀ hx2.le _ 2
    simp only [refresh,of_apply,if_true]
    exact le_add_of_nonneg_right (div_nonneg (sub_nonneg.mpr hlt.le) hd.le)
  rw [fourInfo]
  simp_rw [refresh_marginal,refresh_other]
  refine le_trans ?_ (Finset.sum_le_sum (s := Finset.univ) fun i _ =>
    (sub_le_sub (mul_le_mul_of_nonneg_right (hn i) hl) (le_refl _)).trans
      (diagonal_test rfl _ (hp i) (refresh_marginal d x i) i))
  simp only [Finset.sum_const,Finset.card_univ,Fintype.card_fin,nsmul_eq_mul,
    Nat.cast_add,Nat.cast_one]
  field_simp
  linarith only [mul_nonneg (pow_nonneg hx.le 4) hl,congrArg (· * Real.log ((d:ℝ)+1)) ha]

theorem refresh_pressure (d : ℕ) (x : ℝ) :
    fourPressure (refresh d x) ≤ 2*((d:ℝ)*x^4) := by
  rw [fourPressure,refresh_eight,refresh_four,refresh_trace,refresh_trace]
  have hl : 1 ≤ 1+(d:ℝ)*x^8 := le_add_of_nonneg_right (by positivity)
  linarith only [Real.log_nonneg hl,
    Real.log_le_sub_one_of_pos (by positivity : 0 < 1+(d:ℝ)*x^4)]

theorem same_period_failure {ε : ℝ} (hε : 0 < ε) (C : ℝ) :
    ∃ (d : ℕ) (T : Matrix (Fin (d+1)) (Fin (d+1)) ℝ),
      T.PosSemidef ∧ (∀ i j, 0 < T i j) ∧
      (∀ i, (∑ j, T i j) = 1) ∧ fourPressure T < ε ∧ C < fourInfo T := by
  let a := min (ε/4) (1/2)
  have ha : 0 < a := by unfold a; positivity
  have ha₁ : a ≤ ε/4 := min_le_left _ _
  have ha₂ : a ≤ 1/2 := min_le_right _ _
  obtain ⟨d,hd⟩ := exists_nat_gt (Real.exp ((C+1)/(a/(1+a))))
  have hd' : 0 < (d:ℝ) := (Real.exp_pos _).trans hd
  have hd₀ : 0 < d := by exact_mod_cast hd'
  have hm : 1 ≤ (d:ℝ) := by exact_mod_cast (show 1 ≤ d by omega)
  let x := Real.sqrt (Real.sqrt (a/d))
  have hx : 0 < x := by unfold x; positivity
  have he : (d:ℝ)*x^4 = a := by
    unfold x
    rw [show 4=2*2 by decide,pow_mul,Real.sq_sqrt (by positivity),Real.sq_sqrt (by positivity)]
    field_simp
  have hu : x < 1 := by
    by_contra! hh
    have hl := mul_le_mul_of_nonneg_left (one_le_pow₀ hh (n := 4)) hd'.le
    linarith
  have hl := Real.log_lt_log (Real.exp_pos _) (hd.trans (lt_add_one (d:ℝ)))
  rw [Real.log_exp,div_lt_iff₀ (by positivity)] at hl
  refine ⟨d,refresh d x,refresh_pos d hx.le,refresh_entry hx hu,?_,
    (refresh_pressure d x).trans_lt (by linarith),lt_of_lt_of_le ?_ (refresh_bound d hx hu he)⟩
  · intro i
    simp [refresh,Finset.sum_add_distrib]
    field_simp
    ring
  · linarith only [hl]

#print axioms refresh_other
#print axioms mass_log
#print axioms diag_price
#print axioms diagonal_test
#print axioms refresh_bound
#print axioms refresh_pressure
#print axioms same_period_failure
end
end GapChain.Thermal
