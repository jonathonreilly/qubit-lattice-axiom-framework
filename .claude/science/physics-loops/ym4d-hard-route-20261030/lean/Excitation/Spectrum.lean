import TorusRedraw.Transfer

/-! A nonzero vector in the orthogonal complement survives every finite
time. If the only fixed vectors are multiples of the vacuum its norm
drops strictly on every unit interval. -/

open Filter TorusRedraw.Transfer
open scoped NNReal Topology InnerProductSpace
namespace Excitation

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    {Ω : E} {T : ℝ≥0 → E →L[ℂ] E}

theorem survives (d : Dynamics T Ω) (hc : ∀ x, Continuous (fun t => T t x))
    {x : E} (hx : x ≠ 0) (t : ℝ≥0) : T t x ≠ 0 := by
  intro h
  have halve (u : ℝ≥0) (hu : T u x = 0) : T (u / 2) x = 0 := by
    have ha : T (u / 2) (T (u / 2) x) = 0 := by rw [← d.add, add_halves, hu]
    rw [← inner_self_eq_zero (𝕜 := ℂ), d.symm, ha, inner_zero_right]
  have vanish (k : ℕ) : T (t / 2^k) x = 0 := by
    induction k with
    | zero => simpa using h
    | succ k ih => rw [pow_succ, ← div_div]; exact halve _ ih
  have lim : Tendsto (fun k : ℕ => t / 2^k) atTop (𝓝 (0:ℝ≥0)) := by
    apply NNReal.tendsto_coe.mp
    push_cast
    exact (tendsto_const_nhds (x := (t:ℝ))).div_atTop
      (tendsto_pow_atTop_atTop_of_one_lt (show (1:ℝ) < 2 by norm_num))
  have eq : T 0 x = 0 := tendsto_nhds_unique ((hc x).continuousAt.tendsto.comp lim)
    (tendsto_const_nhds.congr fun k => (vanish k).symm)
  exact hx ((d.zero x).symm.trans eq)

theorem fixed_of_equal (d : Dynamics T Ω) {x : E} (h : ‖T 1 x‖ = ‖x‖)
    (t : ℝ≥0) : T t x = x := by
  have step (a : ℝ≥0) (ha : ‖T a x‖ = ‖x‖) : T (a+a) x = x := by
    have hi : RCLike.re ⟪x,T (a+a) x⟫_ℂ = ‖x‖^2 := by
      rw [d.add, ← d.symm, inner_self_eq_norm_sq (𝕜 := ℂ), ha]
    have le := pow_le_pow_left₀ (norm_nonneg _) (d.contraction (a+a) x) 2
    have hh : ‖x - T (a+a) x‖^2 ≤ 0 := by
      rw [norm_sub_sq (𝕜 := ℂ), hi]
      linarith
    exact (sub_eq_zero.mp (norm_eq_zero.mp (by nlinarith only [hh]))).symm
  have hp (n : ℕ) : T (n • (1+1 : ℝ≥0)) x = x := by
    induction n with
    | zero => simp [d.zero]
    | succ n ih => rw [succ_nsmul, add_comm, d.add, ih, step 1 h]
  obtain ⟨n, hn⟩ := exists_nat_gt (t / 2)
  have ht : t / 2 ≤ n • (1+1 : ℝ≥0) := by
    rw [nsmul_eq_mul]
    exact hn.le.trans (le_mul_of_one_le_right (by positivity) (by simp))
  have hl := d.contraction (n • (1+1 : ℝ≥0) - t/2) (T (t/2) x)
  rw [← d.add, tsub_add_cancel_of_le ht, hp] at hl
  simpa only [add_halves] using step (t/2) (le_antisymm (d.contraction _ _) hl)


theorem visible (d : Dynamics T Ω) {ι : Type*} {A : ι → E}
    (hd : DenseRange A) (hrank : 2 ≤ Module.rank ℂ E) :
    ∃ i, TorusRedraw.Transfer.center Ω (A i) ≠ 0 := by
  by_contra! h
  have hzero (x : E) : TorusRedraw.Transfer.center Ω x = 0 := by
    apply hd.induction_on (p := fun y => TorusRedraw.Transfer.center Ω y = 0) x
    · unfold TorusRedraw.Transfer.center
      exact isClosed_eq (by fun_prop) continuous_const
    exact h
  have h1 : Module.rank ℂ E = 1 := by
    apply rank_eq_one_iff.mpr
    exact ⟨Ω, by rw [← norm_pos_iff, d.unit]; norm_num,
      fun x => ⟨⟪Ω,x⟫_ℂ, (sub_eq_zero.mp (hzero x)).symm⟩⟩
  rw [h1] at hrank
  exact Cardinal.one_lt_two.not_ge hrank

theorem drop (d : Dynamics T Ω) (hc : ∀ x, Continuous (fun t => T t x))
    {x : E} (hm : ∃ t, T t x ≠ x) (u : ℝ≥0) :
    ‖T 1 (T u x)‖ < ‖T u x‖ := by
  by_contra! h
  obtain ⟨t,ht⟩ := hm
  have eq := fixed_of_equal d (le_antisymm (d.contraction 1 (T u x)) h) t
  apply survives d hc (sub_ne_zero.mpr ht) u
  rw [map_sub, ← d.add, add_comm, d.add, eq, sub_self]

#print axioms survives
#print axioms fixed_of_equal
#print axioms visible
#print axioms drop
end Excitation
