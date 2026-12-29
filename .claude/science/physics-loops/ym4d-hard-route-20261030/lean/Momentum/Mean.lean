import Window

/-! Average the two signs of an axial translation. No time data enter
the choice of the window. -/

open scoped InnerProductSpace NNReal CStarAlgebra
namespace Momentum
noncomputable section
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E] [CompleteSpace E]

def line (N : ℕ) : Finset ℤ := Finset.Ico 0 (N : ℤ)

theorem count (N : ℕ) : (line N).card = N := by simp [line]

def mean (U : ℤ → E →L[ℂ] E) (N : ℕ) : E →L[ℂ] E :=
  (((N : ℝ)⁻¹ : ℝ) : ℂ) • ∑ i ∈ line N, U i

def window (U V : ℤ → E →L[ℂ] E) (N : ℕ) : E →L[ℂ] E :=
  1 - (mean U N + mean V N)

variable {U V : ℤ → E →L[ℂ] E}

omit [CompleteSpace E] in
theorem mean_apply (U : ℤ → E →L[ℂ] E) (N : ℕ) (x : E) :
    mean U N x = (((N : ℝ)⁻¹ : ℝ) : ℂ) • ∑ i ∈ line N, U i x := by
  simp only [mean,smul_apply,sum_apply]

omit [CompleteSpace E] in
theorem mean_dual (hd : ∀ i x y, ⟪U i x,y⟫_ℂ = ⟪x,V i y⟫_ℂ) (N : ℕ) (x y : E) :
    ⟪mean U N x,y⟫_ℂ = ⟪x,mean V N y⟫_ℂ := by
  simp only [mean_apply,inner_smul_left,inner_smul_right,Complex.conj_ofReal,
    sum_inner,inner_sum,hd]

theorem symmetric_window (hd : ∀ i x y, ⟪U i x,y⟫_ℂ = ⟪x,V i y⟫_ℂ) (N : ℕ) :
    IsSelfAdjoint (window U V N) := by
  apply ContinuousLinearMap.isSelfAdjoint_iff_isSymmetric.mpr
  intro x y
  have he : ⟪mean V N x,y⟫_ℂ = ⟪x,mean U N y⟫_ℂ := by
    have eq := congrArg (starRingEnd ℂ) (mean_dual hd N y x)
    simp only [inner_conj_symm] at eq
    exact eq.symm
  change ⟪x - (mean U N x + mean V N x),y⟫_ℂ =
    ⟪x,y - (mean U N y + mean V N y)⟫_ℂ
  rw [inner_sub_left,inner_add_left,inner_sub_right,inner_add_right,he,mean_dual hd,add_comm]

omit [CompleteSpace E] in
theorem commute_window {T : E →L[ℂ] E} (hu : ∀ i, Commute (U i) T)
    (hv : ∀ i, Commute (V i) T) (N : ℕ) : Commute (window U V N) T := by
  have cm (W : ℤ → E →L[ℂ] E) (h : ∀ i, Commute (W i) T) : Commute (mean W N) T := by
    show mean W N * T = T * mean W N
    simp only [mean,smul_mul_assoc,mul_smul_comm,Finset.sum_mul,Finset.mul_sum,fun i => (h i).eq]
  exact (Commute.one_left T).sub_left ((cm U hu).add_left (cm V hv))

def costAt (N : ℕ) : ℝ := 2 + (N:ℝ)
def ratio (N : ℕ) : ℝ := 1 - 1 / (2 * costAt N)

theorem ratio_bounds (N : ℕ) : 0 < ratio N ∧ ratio N < 1 := by
  have h : 1 < 2 * costAt N := by unfold costAt; linarith [(Nat.cast_nonneg (α := ℝ) N)]
  have h' : 0 < 2 * costAt N := by linarith
  exact ⟨sub_pos.mpr ((div_lt_one h').mpr h),sub_lt_self _ (by positivity)⟩

omit [CompleteSpace E] in
theorem mean_cost {x : E} {N : ℕ} (hn : 0 < N) {d : ℝ}
    (h : ∀ i ∈ line N, ‖x‖^2 - (⟪x,U i x⟫_ℂ).re ≤ d) :
    ‖x‖^2 - (⟪x,mean U N x⟫_ℂ).re ≤ d := by
  have he := Finset.sum_le_sum h
  rw [Finset.sum_sub_distrib, Finset.sum_const, Finset.sum_const, count,
    nsmul_eq_mul,nsmul_eq_mul] at he
  rw [mean_apply,inner_smul_right,inner_sum,Complex.re_ofReal_mul,Complex.re_sum]
  have h' : (0 : ℝ) < N := by exact_mod_cast hn
  field_simp
  linarith only [he]

theorem step {x : E} {N : ℕ} (hn : 0 < N) {T : E →L[ℂ] E}
    (hb : IsSelfAdjoint (window U V N))
    (hu : ∀ i ∈ line N, ‖x‖^2 - (⟪x,U i x⟫_ℂ).re ≤ costAt N * (‖x‖^2 - ‖T x‖^2))
    (hv : ∀ i ∈ line N, ‖x‖^2 - (⟪x,V i x⟫_ℂ).re ≤ costAt N * (‖x‖^2 - ‖T x‖^2))
    (hx : x ∈ band (window U V N)) : ‖T x‖^2 ≤ ratio N * ‖x‖^2 := by
  have h := sign_on_band hb hx
  change 0 ≤ (⟪x,x - (mean U N x + mean V N x)⟫_ℂ).re at h
  rw [inner_sub_right,inner_add_right,Complex.sub_re,Complex.add_re] at h
  have he : (⟪x,x⟫_ℂ).re = ‖x‖^2 := inner_self_eq_norm_sq (𝕜 := ℂ) _
  rw [he] at h
  have hc : 0 < costAt N := by unfold costAt; positivity
  unfold ratio
  field_simp
  linarith only [h,mean_cost hn hu,mean_cost hn hv]

#print axioms count
#print axioms mean_apply
#print axioms mean_dual
#print axioms symmetric_window
#print axioms commute_window
#print axioms ratio_bounds
#print axioms mean_cost
#print axioms step
end
end Momentum
