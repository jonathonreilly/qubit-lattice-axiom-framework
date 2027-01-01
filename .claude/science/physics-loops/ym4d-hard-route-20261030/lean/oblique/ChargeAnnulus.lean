import ChargeWeight

/-! Boundary growth in the lower half and boundary suppression in the
upper half give exponential decay at −i. -/
noncomputable section
open Filter Topology Complex
namespace StressCharge.Annulus

def region : Set ℂ := {z | ‖z‖ ∈ Set.Ioo (1/8:ℝ) 8}

theorem closed_bounds {z : ℂ} (h : z ∈ closure region) :
    1/8 ≤ ‖z‖ ∧ ‖z‖ ≤ 8 := by
  have e : IsClosed {w : ℂ | ‖w‖ ∈ Set.Icc (1/8:ℝ) 8} :=
    isClosed_Icc.preimage continuous_norm
  have inc : region ⊆ {w : ℂ | ‖w‖ ∈ Set.Icc (1/8:ℝ) 8} :=
    fun _ p => ⟨p.1.le,p.2.le⟩
  exact closure_minimal inc e h

theorem boundary {z : ℂ} (h : z ∈ frontier region) : ‖z‖ = 8 ∨ ‖z‖ = 1/8 := by
  have e : IsOpen region := isOpen_Ioo.preimage continuous_norm
  have u := closed_bounds h.1
  by_contra! q
  apply h.2
  rw [e.interior_eq]
  exact ⟨lt_of_le_of_ne u.1 (Ne.symm q.2),lt_of_le_of_ne u.2 q.1⟩

def multiplier (s : ℝ) (z : ℂ) := Complex.exp (↑s * weight z)

theorem holomorphic (s : ℝ) : DifferentiableOn ℂ (multiplier s) (closure region) := by
  intro z hz
  have nz : z ≠ 0 := norm_pos_iff.mp (lt_of_lt_of_le (by norm_num) (closed_bounds hz).1)
  apply DifferentiableAt.differentiableWithinAt
  unfold multiplier weight
  fun_prop (disch := exact nz)

theorem gain {f : ℂ → ℂ} {K s : ℝ} (p : 0 ≤ K) (hs : 0 ≤ s)
    (hd : DiffContOnCl ℂ f region)
    (h : ∀ z : ℂ, ‖z‖ = 8 ∨ ‖z‖ = 1/8 →
      ‖f z‖ ≤ K * Real.exp (s * rate (angle z))) :
    ‖f (-I)‖ ≤ K * Real.exp (-(s * (11/20))) := by
  have bd : Bornology.IsBounded region :=
    (Metric.isBounded_ball (x := (0:ℂ)) (r := 8)).subset
      (fun z hz => by rw [Metric.mem_ball,dist_zero_right]; exact hz.2)
  have hm := (holomorphic s).diffContOnCl
  have d : DiffContOnCl ℂ (fun z => f z * multiplier s z) region :=
    ⟨hd.1.mul hm.1,hd.2.mul hm.2⟩
  have g : ∀ z ∈ frontier region, ‖f z * multiplier s z‖ ≤ K := by
    intro z hz
    rw [norm_mul,multiplier,Complex.norm_exp,Complex.re_ofReal_mul]
    apply (mul_le_mul_of_nonneg_right (h z (boundary hz)) (Real.exp_pos _).le).trans
    rw [mul_assoc,← Real.exp_add,← mul_add]
    exact mul_le_of_le_one_right p (Real.exp_le_one_iff.mpr
      (mul_nonpos_of_nonneg_of_nonpos hs (safe z (boundary hz))))
  have v := Complex.norm_le_of_forall_mem_frontier_norm_le bd d g
    (z := -I) (subset_closure (by norm_num [region]))
  rw [norm_mul,multiplier,Complex.norm_exp,Complex.re_ofReal_mul,center] at v
  rw [Real.exp_neg,← div_eq_mul_inv,le_div_iff₀ (Real.exp_pos _)]
  exact v

#print axioms boundary
#print axioms holomorphic
#print axioms gain
end StressCharge.Annulus
