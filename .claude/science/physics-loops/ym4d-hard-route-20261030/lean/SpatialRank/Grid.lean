import Rank

/-! Uniform square sums on every finite subset of a three-dimensional grid. -/

open Filter Module
open scoped Topology InnerProductSpace ComplexConjugate

namespace SpatialRank
noncomputable section

abbrev Site := Fin 3 → ℤ
abbrev Point := Fin 3 → ℝ

def point (s : Site) : Point := fun i => (s i : ℝ)
def place (L : ℝ) (s : Site) : Point := L • point s
def price (s : Site) : ℝ := (‖point s‖^2)⁻¹
def cost : ℝ := ∑' s, price s ^ 2

theorem summable : Summable fun s => price s ^ 2 := by
  let G := Submodule.span ℤ (Set.range (Pi.basisFun ℝ (Fin 3)))
  have hr : finrank ℤ G = 3 := by
    rw [ZLattice.rank ℝ G,finrank_pi,Fintype.card_fin]
  have h := ZLattice.summable_norm_zpow G (-4) (by rw [hr]; norm_num)
  have mem (s) : point s ∈ G := by
    apply (Submodule.mem_span_range_iff_exists_fun ℤ).mpr
    refine ⟨s,?_⟩
    ext i
    simp [point,Finset.sum_apply,Pi.basisFun_apply,Pi.single_apply]
  let f : Site → G := fun s => ⟨point s,mem s⟩
  have hi : Function.Injective f := by
    intro s t he
    funext i
    exact Int.cast_injective (α := ℝ) (congrFun (congrArg Subtype.val he) i)
  refine (h.comp_injective hi).congr ?_
  intro s
  symm
  change (‖point s‖^2)⁻¹ ^ 2 = ‖point s‖^(-4:ℤ)
  norm_num [zpow_neg, ← pow_mul]

theorem price_row {ι : Type} [Fintype ι] {s : ι → Site} (hi : Function.Injective s)
    (i : ι) : ∑ j, price (s j - s i)^2 ≤ cost := by
  have hj : Function.Injective fun j => s j - s i := fun _ _ h => hi (sub_left_injective h)
  rw [← Finset.sum_image (f := fun t => price t ^ 2) hj.injOn]
  exact summable.sum_le_tsum _ (fun _ _ => sq_nonneg _)

theorem apart {s t : Site} (h : s ≠ t) {L : ℝ} (hL : 0 < L) :
    L ≤ ‖place L t - place L s‖ ∧
    (‖place L t - place L s‖^2)⁻¹ = (L^2)⁻¹ * price (t-s) := by
  have h₁ : 1 ≤ ‖point (t-s)‖ := by
    obtain ⟨i,hi⟩ := Function.ne_iff.mp h.symm
    refine le_trans ?_ (norm_le_pi_norm (point (t-s)) i)
    rw [Real.norm_eq_abs,point,Pi.sub_apply]
    exact_mod_cast Int.one_le_abs (sub_ne_zero.mpr hi)
  have hs : point t - point s = point (t-s) := by ext; simp [point]
  rw [place,place,← smul_sub,hs,norm_smul,Real.norm_eq_abs,abs_of_pos hL]
  exact ⟨le_mul_of_one_le_right hL.le h₁,by rw [mul_pow,mul_inv,price]⟩

variable {ι : Type} [Fintype ι]

theorem total_le {s : ι → Site} (hi : Function.Injective s)
    {a : ι → ι → ℂ} {c : ℝ} (hd : ∀ i, a i i = 0)
    (ho : ∀ i j, i ≠ j → ‖a i j‖ ≤ c * price (s j - s i)) :
    total a ≤ Fintype.card ι * (c^2 * cost) := by
  calc
    _ ≤ ∑ _i : ι, c^2 * cost := by
      apply Finset.sum_le_sum
      intro i _
      apply le_trans _ (mul_le_mul_of_nonneg_left (price_row hi i) (sq_nonneg c))
      rw [Finset.mul_sum]
      apply Finset.sum_le_sum
      intro j _
      rw [← mul_pow]
      by_cases he : i = j
      · subst j
        rw [hd,norm_zero,zero_pow (by decide : 2 ≠ 0)]
        exact sq_nonneg _
      exact pow_le_pow_left₀ (norm_nonneg _) (ho i j he) _
    _ = _ := by simp

theorem mesh {ε δ : ℝ} (he : 0 < ε) (hd : 0 < δ) (C : ℝ) :
    ∀ᶠ L : ℝ in atTop, (C * (L^2)⁻¹)^2 * cost < ε * δ^2 := by
  have h : Tendsto (fun L : ℝ => (C * (L^2)⁻¹)^2 * cost) atTop (𝓝 0) := by
    simpa [inv_pow]
      using (((tendsto_inv_atTop_zero (𝕜 := ℝ)).pow 2).const_mul C |>.pow 2).mul_const cost
  exact h.eventually_lt_const (by positivity)

#print axioms summable
#print axioms price_row
#print axioms apart
#print axioms total_le
#print axioms mesh
end
end SpatialRank
