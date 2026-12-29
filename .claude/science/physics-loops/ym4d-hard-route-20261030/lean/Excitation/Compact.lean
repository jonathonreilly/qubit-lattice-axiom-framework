import Component

/-! Testing the compactness argument beyond finite dimension. -/

open Set Filter
open scoped Topology NNReal InnerProductSpace
open TorusRedraw.Transfer

namespace Excitation
noncomputable section

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    {Ω : E} {T : ℝ≥0 → E →L[ℂ] E}

/-- Relative compactness of the images of bounded sets in the vacuum complement. -/
def CompactStep (L : E →L[ℂ] E) (Ω : E) : Prop :=
  ∀ R : ℝ, ∃ K : Set E, IsCompact K ∧
    ∀ x, ⟪Ω,x⟫_ℂ = 0 → ‖x‖ ≤ R → L x ∈ K

theorem compact_rate (d : Dynamics T Ω) (hs : Simple T Ω) (h : CompactStep (T 1) Ω) :
    ∃ m : ℝ, 0 < m ∧ Gap T Ω m := by
  obtain ⟨K,hK,hk⟩ := h 1
  let B := {x : E | ⟪Ω,x⟫_ℂ = 0 ∧ ‖x‖ ≤ 1}
  have hb : IsClosed B := (isClosed_eq (by fun_prop) continuous_const).inter
    (isClosed_le continuous_norm continuous_const)
  have hn : (K ∩ B).Nonempty := by
    refine ⟨0,?_,by simp [B]⟩
    simpa using hk 0 (by simp) (by simp)
  obtain ⟨x,hx,hmax⟩ := (hK.inter_right hb).exists_isMaxOn hn
    (show Continuous (fun x => ‖T 1 x‖) by fun_prop).continuousOn
  have hlt : ‖T 1 x‖ < 1 := by
    by_contra! hge
    have he := le_antisymm (d.contraction 1 x) (hx.2.2.trans hge)
    obtain ⟨c,heq⟩ := hs x (fixed_of_equal d he)
    have ho : ⟪Ω,x⟫_ℂ = 0 := hx.2.1
    rw [heq,inner_smul_right,inner_self_eq_norm_sq_to_K,d.unit] at ho
    simp at ho
    simp [heq,ho] at hge
    exact not_le.mpr one_pos hge
  let q := (1+‖T 1 x‖)/2
  have hp : 0 < q := by unfold q; positivity
  have hl : q < 1 := by unfold q; linarith
  have step (u : E) (ho : ⟪Ω,u⟫_ℂ = 0) (hu : ‖u‖ = 1) : ‖T 1 u‖^2 ≤ q := by
    have ha : T 1 u ∈ K ∩ B :=
      ⟨hk u ho hu.le,by rw [← d.symm,d.fixed,ho],(d.contraction _ _).trans hu.le⟩
    have he : ‖T 1 (T 1 u)‖ ≤ ‖T 1 x‖ := hmax ha
    calc
      _ = (⟪u,T 1 (T 1 u)⟫_ℂ).re := by
        rw [← d.symm]; exact (inner_self_eq_norm_sq (𝕜 := ℂ) _).symm
      _ ≤ ‖u‖ * ‖T 1 (T 1 u)‖ :=
        (Complex.re_le_norm _).trans (norm_inner_le_norm (𝕜 := ℂ) _ _)
      _ ≤ q := by rw [hu,one_mul]; unfold q; linarith
  let m := -(Real.log q)/2
  have hm : 0 < m := half_pos (neg_pos.mpr (Real.log_neg hp hl))
  refine ⟨m,hm,allTimes d hm ?_⟩
  intro v hv
  by_cases hz : v = 0
  · simp [hz]
  have hv' := norm_pos_iff.mpr hz
  have hu : ‖(‖v‖:ℂ)⁻¹ • v‖ = 1 := by
    rw [norm_smul,norm_inv,Complex.norm_real,Real.norm_eq_abs,abs_of_pos hv',inv_mul_cancel₀ hv'.ne']
  have hh := step ((‖v‖:ℂ)⁻¹ • v) (by rw [inner_smul_right,hv,mul_zero]) hu
  have hq : Real.exp (-m)^2 = q := by
    rw [sq, ← Real.exp_add,show -m + -m = Real.log q by unfold m;ring,Real.exp_log hp]
  rw [← hq] at hh
  have le := (sq_le_sq₀ (norm_nonneg _) (Real.exp_pos _).le).mp hh
  rw [map_smul,norm_smul,norm_inv,Complex.norm_real,Real.norm_eq_abs,abs_of_pos hv',
    inv_mul_le_iff₀ hv',mul_comm] at le
  exact le

theorem escape (y : ℕ → E) {r : ℝ} (hr : 0 < r) (he : ∀ n, ‖y n‖ = r)
    (h : ∀ k, Tendsto (fun n => (⟪y k,y n⟫_ℂ).re) atTop (𝓝 0))
    {K : Set E} (hc : IsCompact K) (hy : ∀ n, y n ∈ K) : False := by
  obtain ⟨z,_,φ,hφ,hz⟩ := hc.tendsto_subseq hy
  have zero (k : ℕ) : (⟪y k,z⟫_ℂ).re = 0 := by
    have hl : Tendsto (fun n => (⟪y k,y (φ n)⟫_ℂ).re) atTop (𝓝 (⟪y k,z⟫_ℂ).re) :=
      (Complex.continuous_re.tendsto _).comp (tendsto_const_nhds.inner hz)
    exact tendsto_nhds_unique hl ((h k).comp hφ.tendsto_atTop)
  have lim : Tendsto (fun n => (⟪y (φ n),z⟫_ℂ).re) atTop (𝓝 (⟪z,z⟫_ℂ).re) :=
    (Complex.continuous_re.tendsto _).comp (hz.inner tendsto_const_nhds)
  simp only [zero] at lim
  have hz' : ‖z‖^2 = 0 :=
    (inner_self_eq_norm_sq (𝕜 := ℂ) z).symm.trans (tendsto_nhds_unique lim tendsto_const_nhds)
  have hnorm : ‖z‖ = r := tendsto_nhds_unique hz.norm (by simp [he])
  exact (sq_pos_of_pos (hr.trans_eq hnorm.symm)).ne' hz'

#print axioms compact_rate
#print axioms escape
end
end Excitation
