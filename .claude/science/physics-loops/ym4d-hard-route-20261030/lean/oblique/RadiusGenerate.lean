import RadiusDouble

/-! Every SU(2) element is a product of 2^(n+1) members of
the calibrated trace class when 4^n is at least twice the
calibration scale. All signs and directions are permitted. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Matrix
namespace ObliqueWilson.Time.Staple.Radius.Spatial.Spin
open Response Overlap.Two

theorem generate (β : ℝ) {n : ℕ} (high : 2 * Response.scale β ≤ 4^n) (t : SU) :
    reach (Response.choose β).x (n+1) t := by
  let x := (Response.choose β).x
  have lo : 0 ≤ x := (Response.choose β).pos
  have p := Response.scale_pos β
  have h : 1-x = 1/Response.scale β := by change 1-(1-1/Response.scale β)=_; ring
  have hi : x < 1 := by linarith only [h,one_div_pos.mpr p]
  have e : 1 ≤ (4:ℝ)^n*((1-x)/(1+x)) := by
    rw [h]
    field_simp
    linarith only [high,mul_lt_mul_of_pos_left hi p]
  have z : level ((4:ℝ)^n*((1-x)/(1+x))) = 0 :=
    max_eq_left (div_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr e)
      (by linarith only [e]))
  have m : -1 ≤ τ t := (abs_le.mp (su_bound 2 (by decide) t)).1
  obtain ⟨a,b,l,u,d⟩ := pair (x:=0) le_rfl zero_lt_one t (by linarith only [m])
  exact ⟨a,b,doubling lo hi n a (l.trans z.symm),doubling lo hi n b (u.trans z.symm),d⟩

theorem length (β : ℝ) : ∃ n : ℕ, (4:ℝ)^(n+1) < 32 * Response.scale β ∧
    ∀ t : SU, reach (Response.choose β).x (n+1) t := by
  have p : ∃ n : ℕ, 2*Response.scale β ≤ (4:ℝ)^n := by
    obtain ⟨n,h⟩ := pow_unbounded_of_one_lt (2*Response.scale β) (by norm_num : (1:ℝ) < 4)
    exact ⟨n,h.le⟩
  refine ⟨Nat.find p,?_,generate β (Nat.find_spec p)⟩
  have w := Nat.find_spec p
  cases e : Nat.find p with
  | zero =>
    rw [e,pow_zero] at w
    linarith only [w,Response.scale_ge β]
  | succ n =>
    have u := not_le.mp (Nat.find_min p (show n < Nat.find p by omega))
    rw [pow_succ,pow_succ]
    linarith only [u]

#print axioms generate
#print axioms length
end ObliqueWilson.Time.Staple.Radius.Spatial.Spin
