import WilsonTimeBracket

/-!
Convergence of both endpoints at fixed lattice and coupling.
No uniform bound on the number of sweeps is used or inferred.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Filter Topology
namespace ObliqueWilson.Time.Slab
open Fold Wave

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (L : Slab N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
  [IsProbabilityMeasure (law G N β)]

theorem width_cost :
    ∃ d : ℝ, 0 < d ∧ d ≤ 1 ∧ ∀ n,
      d * L.width ct β n ≤ L.top ct β n - L.top ct β (n+1) := by
  obtain ⟨d,p,b,h⟩ := comparable ct β N
  refine ⟨d,p,b,fun n => ?_⟩
  let := probability (N := N) G ct 0
  let f := L.run ct β n
  let D := L.binary (n+1)
  let K := L.mask (n+1)
  let g := project D K ct β f
  have e := optimal ct 0 D K f g (project_kept D K ct β f)
  have a := h _ _ e
  rw [show energyOf β (f-g) = _ from loss ct β D K f] at a
  exact a

theorem shrink :
    ∃ d : ℝ, 0 < d ∧ d ≤ 1 ∧ ∀ n, d * L.width ct β n ≤
      (1-d)^n * (L.top ct β 0 - powerAt L.depth β G 3) := by
  obtain ⟨d,p,b,h⟩ := L.width_cost ct β
  let C := powerAt L.depth β G 3
  have e (n) : L.top ct β n - C ≤ (1-d)^n * (L.top ct β 0 - C) := by
    induction n with
    | zero => simp
    | succ n ih =>
      rw [pow_succ',mul_assoc]
      apply le_trans _ (mul_le_mul_of_nonneg_left ih (sub_nonneg.mpr b))
      have a : d * (L.top ct β n - C) ≤ _ :=
        mul_le_mul_of_nonneg_left (L.sandwich ct β n).2 p.le
      linarith only [a,h n]
  refine ⟨d,p,b,fun n => (h n).trans (le_trans ?_ (e n))⟩
  exact sub_le_sub le_rfl (sub_nonneg.mp (L.sandwich ct β (n+1)).1)

theorem vanishing : Tendsto (L.width ct β) atTop (𝓝 0) := by
  obtain ⟨d,p,b,h⟩ := L.shrink ct β
  let B := L.top ct β 0 - powerAt L.depth β G 3
  have a : Tendsto (fun n : ℕ => (1-d)^n * B / d) atTop (𝓝 0) := by
    simpa only [zero_mul,zero_div] using
      ((tendsto_pow_atTop_nhds_zero_of_lt_one (sub_nonneg.mpr b)
        (sub_lt_self (1:ℝ) p)).mul_const B).div_const d
  apply tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds a
  · intro n
    exact (L.sandwich ct β n).1.trans (L.sandwich ct β n).2
  · intro n
    exact (le_div_iff₀' p).mpr (h n)

#print axioms width_cost
#print axioms shrink
#print axioms vanishing
end ObliqueWilson.Time.Slab
