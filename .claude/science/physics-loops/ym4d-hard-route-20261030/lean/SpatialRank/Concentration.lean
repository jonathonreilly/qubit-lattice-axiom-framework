import Grid

open Filter Module
open scoped Topology InnerProductSpace ComplexConjugate

namespace SpatialRank
noncomputable section

variable {ι : Type} [Fintype ι]

def err (a : ι → ι → ℂ) (d : ℝ) (i j : ι) : ℂ := by
  classical
  exact a i j - if i = j then (d:ℂ) else 0

theorem centered (a : ι → ι → ℂ) (z : Vec ι) (d : ℝ) :
    quad (err a d) z = quad a z - d * ‖z‖^2 := by
  classical
  simp only [quad,err,mul_sub,Finset.sum_sub_distrib,Complex.sub_re]
  congr 1
  have he (i : ι) :
      (∑ j, conj (z i) * (z j * (if i = j then (d:ℂ) else 0))) =
        ((d * ‖z i‖^2 : ℝ) : ℂ) := by
    rw [Finset.sum_eq_single i]
    · rw [if_pos rfl,← mul_assoc,mul_comm (conj (z i)),← RCLike.inner_apply (z i : ℂ) (z i : ℂ),inner_self_eq_norm_sq_to_K]
      push_cast
      exact mul_comm _ _
    · intro j _ h
      simp [Ne.symm h]
    · simp
  simp only [he,← Complex.ofReal_sum,Complex.ofReal_re,EuclideanSpace.norm_sq_eq,Finset.mul_sum]

def Near (a : ι → ι → ℂ) (d ε δ : ℝ) :=
  ∃ V : Submodule ℂ (Vec ι), Large ε V ∧
    ∀ z ∈ V, ‖z‖ = 1 → |quad a z - d| < δ

theorem near_of_total {a : ι → ι → ℂ} {d ε δ : ℝ} (hd : 0 < δ)
    (ht : total (err a d) ≤ ε * Fintype.card ι * δ^2) : Near a d ε δ := by
  obtain ⟨V,hV,h⟩ := concentrate _ hd ht
  refine ⟨V,hV,fun z hz hu => ?_⟩
  simpa only [centered,hu,one_pow,mul_one] using h z hz hu

theorem grid_total {s : ι → Site} (hi : Function.Injective s)
    {a : ι → ι → ℂ} {d c ε δ : ℝ} (hd : ∀ i, a i i = d)
    (ho : ∀ i j, i ≠ j → ‖a i j‖ ≤ c * price (s j - s i))
    (hc : c^2 * cost < ε * δ^2) :
    total (err a d) ≤ ε * Fintype.card ι * δ^2 := by
  classical
  have h := total_le hi (a := err a d) (c := c) (fun i => by simp [err,hd])
    (fun i j hij => by simpa [err,hij] using ho i j hij)
  refine h.trans ?_
  rw [mul_comm ε,mul_assoc]
  exact mul_le_mul_of_nonneg_left hc.le (by positivity)

theorem uniform_quad {a : ℕ → ι → ι → ℂ} {b : ι → ι → ℂ}
    (ht : ∀ i j, Tendsto (fun n => a n i j) atTop (𝓝 (b i j)))
    {δ : ℝ} (hd : 0 < δ) :
    ∀ᶠ n in atTop, ∀ z : Vec ι, ‖z‖ = 1 → |quad (a n) z - quad b z| < δ := by
  have h (i j : ι) : Tendsto (fun n => ‖a n i j - b i j‖) atTop (𝓝 0) :=
    tendsto_iff_norm_sub_tendsto_zero.mp (ht i j)
  have hs : Tendsto (fun n => ∑ i, ∑ j, ‖a n i j - b i j‖) atTop (𝓝 0) := by
    simpa using tendsto_finsetSum Finset.univ (fun i _ =>
      tendsto_finsetSum Finset.univ (fun j _ => h i j))
  filter_upwards [hs.eventually_lt_const hd] with n hn
  intro z hz
  apply lt_of_le_of_lt _ hn
  rw [quad,quad,← Complex.sub_re,← Finset.sum_sub_distrib]
  apply (Complex.abs_re_le_norm _).trans
  apply (norm_sum_le _ _).trans
  apply Finset.sum_le_sum
  intro i _
  rw [← Finset.sum_sub_distrib]
  apply (norm_sum_le _ _).trans
  apply Finset.sum_le_sum
  intro j _
  rw [← mul_sub,← mul_sub,norm_mul,norm_mul,Complex.norm_conj]
  have hu (k : ι) : ‖z k‖ ≤ 1 := (PiLp.norm_apply_le z k).trans_eq hz
  exact (mul_le_of_le_one_left (by positivity) (hu i)).trans
    (mul_le_of_le_one_left (by positivity) (hu j))

#print axioms centered
#print axioms near_of_total
#print axioms grid_total
#print axioms uniform_quad
end
end SpatialRank
