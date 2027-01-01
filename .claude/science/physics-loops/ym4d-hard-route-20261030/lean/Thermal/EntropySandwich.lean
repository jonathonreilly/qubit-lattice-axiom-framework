import Thermal.TimeSplit

/-! Classical information of the squared transfer kernel compared
to thermal traces. The constants do not depend on the box or β. -/

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}
open Wilson.Assembly
variable {β : ℝ} {t : ℕ}

theorem thermal_overlap (hb : 0 < β) (hv : R.Valid) (hn : 3 ≤ 2*(t+1))
    {u q : C(Slice R,ℝ)}
    (hm : ‖trial u‖^2 * ‖trial q‖^2 = costMass (cylinder β R t)) :
    Real.sqrt (1+((torusData β hb).spectrum R).thermal (2*(t+1))) *
      pairingMass (cylinder β R t) (lastWeight q) (firstWeight u) ≤
      costMass (cylinder β R t) := by
  have hh := ((torusData β hb).spectrum R).thermal_nonneg (2*(t+1))
  refine (mul_le_mul_of_nonneg_left (cylinder_bound β t u q) (Real.sqrt_nonneg _)).trans ?_
  apply le_of_sq_le_sq _ (cost_pos (cylinder_strict β R t)).le
  rw [mul_pow,Real.sq_sqrt (by linarith),mul_pow,mul_pow,← pow_mul,Nat.mul_comm (t+1),
    mul_assoc _ (‖trial u‖^2),hm]
  have he := mass_thermal hb hv hn
  linarith only [congrArg (· * costMass (cylinder β R t)) he]

theorem entropy_floor (hb : 0 < β) (hv : R.Valid) (hn : 3 ≤ 2*(t+1))
    {s : List (Edge R)} (hs : ∀ e, e ∈ s) :
    costMass (cylinder β R t) *
      Real.log (1 + ((torusData β hb).spectrum R).thermal (2*(t+1))) ≤
        2 * mutualCost s (cylinder β R t) := by
  let k := cylinder β R t
  have hk := cylinder_strict β R t
  obtain ⟨u,hu,hm,he⟩ := exact_row hs hk (marginal_pos hk)
  have hh := ((torusData β hb).spectrum R).thermal_nonneg (2*(t+1))
  have hc : 0 < Real.sqrt (1+((torusData β hb).spectrum R).thermal (2*(t+1))) :=
    Real.sqrt_pos.mpr (by linarith)
  have hx := entropy_lower hk (last_pos (marginal_pos hk)) (positive_scale hc hu)
  rw [pairing_scale,log_scale k hc hu,Real.log_sqrt (by linarith)] at hx
  rw [mutualCost,he]
  unfold k at *
  linarith only [hx,thermal_overlap hb hv hn hm]

theorem entropy_roof (hb : 0 < β) (R : Box) (s : List (Edge R)) (t u : ℕ) :
    2 * mutualCost s (cylinder β R (t+u+1)) ≤
      costMass (cylinder β R (t+u+1)) * (Real.log (Z β (2*(t+1)) R) +
        Real.log (Z β (2*(u+1)) R) - Real.log (Z β (2*(t+u+1+1)) R)) := by
  have hk := cylinder_strict β R (t+u+1)
  have hp := cylinder_strict β R t
  have hq := cylinder_strict β R u
  have he (z) : cylinder β R (t+u+1) z ≤ firstWeight (marginal (reverseEnds (cylinder β R t))) z *
      lastWeight (marginal (cylinder β R u)) z := by
    rw [split_cylinder]
    exact convolve_bound hp hq z.1 z.2
  have hm := product_norm (cylinder β R t) (cylinder β R u)
  have hh := chain_domination s hk (last_pos (marginal_pos hq))
    (u := marginal (reverseEnds (cylinder β R t))) (fun z => marginal_pos (reverse_pos hp) z.1)
    he (hm.symm ▸ mul_pos (cost_pos hp) (cost_pos hq))
  rw [hm,Real.log_mul (cost_pos hp).ne' (cost_pos hq).ne',cost_eq_Z hb _ t,cost_eq_Z hb _ u,
    cost_eq_Z hb _ (t+u+1)] at hh
  rw [cost_eq_Z hb]
  exact (mul_le_mul_of_nonneg_left (mutual_le s hk (marginal_pos hq)) (by norm_num : (0:ℝ) ≤ 2)).trans hh

#print axioms thermal_overlap
#print axioms entropy_floor
#print axioms entropy_roof
end
end GapChain.Thermal
