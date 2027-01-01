import Thermal.SeparateTop

/-! The full complementary norm from bounds on all enumerated ratios.
A maximizing real trial function can replace the initial basis vector. -/

namespace GapChain.Thermal
open Wilson Set
open scoped InnerProductSpace ComplexConjugate
noncomputable section
variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

theorem slot_complement {T : H →L[ℂ] H} (hk : IsCompactOperator T) (hp : T.IsPositive)
    {B : BoxSpectrum} (hB : B.top = ‖T‖)
    {t : PositiveSlot T} (ht : t.1.val = ‖T‖)
    (hen : EnumeratesRatios B (fun i => i.1.val) t)
    {q : ℝ} (hq : 0 ≤ q) (h : ∀ i, B.ratio i ≤ q) :
    ∃ v : H, ‖v‖ = 1 ∧ T v = (‖T‖ : ℂ) • v ∧
      ∀ f : H, ⟪v,f⟫_ℂ = 0 → ‖T f‖ ≤ q * ‖T‖ * ‖f‖ := by
  obtain ⟨w,b,j,hj,he,h₀⟩ := exists_positive_slot_basis T hk hp
  obtain ⟨e,_,hr,_⟩ := hen
  refine ⟨b (j t),b.orthonormal.norm_eq_one _,by rw [he,ht],?_⟩
  intro f hf
  have parseval (g : H) : HasSum (fun i => ‖⟪b i, g⟫_ℂ‖ ^ 2) (‖g‖ ^ 2) := by
    have hh := (b.hasSum_inner_mul_inner g g).mapL Complex.reCLM
    convert hh using 1
    · funext i
      change ‖⟪b i, g⟫_ℂ‖ ^ 2 = (⟪g, b i⟫_ℂ * ⟪b i, g⟫_ℂ).re
      rw [← inner_conj_symm g (b i), ← Complex.normSq_eq_conj_mul_self, Complex.ofReal_re,
        Complex.sq_norm]
    · exact (inner_self_eq_norm_sq (𝕜 := ℂ) g).symm
  have hm (p) : ‖⟪b p, T f⟫_ℂ‖^2 ≤ (q*‖T‖)^2 * ‖⟪b p, f⟫_ℂ‖^2 := by
    rw [← hp.isSymmetric.apply_clm]
    by_cases hx : p ∈ range j
    · obtain ⟨i,rfl⟩ := hx
      rw [he,inner_smul_left,Complex.conj_ofReal,norm_mul,Complex.norm_real,
        Real.norm_eq_abs,abs_of_pos i.1.property,mul_pow]
      by_cases hi : i = t
      · subst i
        simp [hf]
      have hu := h (e i)
      rw [hr i hi,div_le_iff₀ B.top_pos,hB] at hu
      exact mul_le_mul_of_nonneg_right (pow_le_pow_left₀ i.1.property.le hu 2) (sq_nonneg _)
    · rw [h₀ p hx,inner_zero_left,norm_zero,zero_pow (by decide : 2 ≠ 0)]
      positivity
  have hs := hasSum_le hm (parseval (T f)) ((parseval f).mul_left ((q*‖T‖)^2))
  exact (sq_le_sq₀ (norm_nonneg _) (by positivity)).mp (by rw [mul_pow]; exact hs)

omit [CompleteSpace H] in
theorem saturate {T : H →L[ℂ] H} {x : H}
    (h : ‖T‖ * ‖x‖^2 ≤ (⟪x,T x⟫_ℂ).re) : T x = (‖T‖:ℂ) • x := by
  have hn := pow_le_pow_left₀ (norm_nonneg _) (T.le_opNorm x) 2
  have hz : ‖(‖T‖:ℂ) • x - T x‖^2 ≤ 0 := by
    rw [norm_sub_sq (𝕜 := ℂ),norm_smul,Complex.norm_real,Real.norm_eq_abs,
      abs_of_nonneg (norm_nonneg T),inner_smul_left,Complex.conj_ofReal]
    change _ - 2 * (↑‖T‖ * ⟪x,T x⟫_ℂ).re + _ ≤ _
    rw [Complex.re_ofReal_mul]
    linarith only [hn,mul_le_mul_of_nonneg_left h (norm_nonneg T)]
  exact (sub_eq_zero.mp (norm_eq_zero.mp (sq_eq_zero_iff.mp
    (le_antisymm hz (sq_nonneg _))))).symm

omit [CompleteSpace H] in
theorem complement_change {T : H →L[ℂ] H} {v x : H} {q : ℝ}
    (ht : 0 < ‖T‖) (hu : q < 1) (hv : ‖v‖ = 1) (he : T v = (‖T‖:ℂ) • v)
    (hc : ∀ f : H, ⟪v,f⟫_ℂ = 0 → ‖T f‖ ≤ q * ‖T‖ * ‖f‖)
    (hx : x ≠ 0) (hm : ‖T‖ * ‖x‖^2 ≤ (⟪x,T x⟫_ℂ).re)
    (f : H) (hf : ⟪x,f⟫_ℂ = 0) :
    (⟪f,T f⟫_ℂ).re ≤ q * ‖T‖ * ‖f‖^2 := by
  let a := ⟪v,x⟫_ℂ
  let y := x - a • v
  have hy : ⟪v,y⟫_ℂ = 0 := by
    simp [y,a,inner_self_eq_norm_sq_to_K,hv]
  have hty : T y = (‖T‖:ℂ) • y := by
    unfold y
    rw [map_sub,map_smul,he,saturate hm,smul_sub,smul_comm a]
  have hz : y = 0 := by
    by_contra hz
    have h := hc y hy
    rw [hty,norm_smul,Complex.norm_real,Real.norm_eq_abs,abs_of_pos ht] at h
    exact (mul_lt_mul_of_pos_right (mul_lt_of_lt_one_left ht hu) (norm_pos_iff.mpr hz)).not_ge h
  have ha : x = a • v := sub_eq_zero.mp hz
  have hn : a ≠ 0 := fun h => hx (ha.trans (by rw [h,zero_smul]))
  rw [ha,inner_smul_left] at hf
  have ho := (mul_eq_zero.mp hf).resolve_left (by simpa using hn : conj a ≠ 0)
  exact (Complex.re_le_norm _).trans ((norm_inner_le_norm f (T f)).trans
    ((mul_le_mul_of_nonneg_left (hc f ho) (norm_nonneg _)).trans_eq (by ring)))

#print axioms slot_complement
#print axioms saturate
#print axioms complement_change
end
end GapChain.Thermal
