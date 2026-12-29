import Strict

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Phase
noncomputable section

variable {A : DecompositionData} {S : CumulantFamily}

theorem surplus_bound {σ : TupleFunctional} {p : IsPosSemidef (reflectionForm σ)}
    (hr : HasReconstruction σ p) (s : ℝ) (W : PositiveSpan) {B : ℝ}
    (hb : ‖posClass σ p W‖ ≤ B) :
    surplus σ s W ≤ 1 + (2*B)^4 - 4*s + 4*s^2 + 2*s^2 * B^2 := by
  have hh : obs σ W 0 ^ 2 ≤ (2*B)^4 := by
    rw [readout hr,orbit,show (4:ℕ) = 2*2 by rfl,pow_mul]
    exact pow_le_pow_left₀ (sq_nonneg _) (pow_le_pow_left₀ (norm_nonneg _)
      ((pulse_le hr W 0).trans (mul_le_mul_of_nonneg_left hb (by norm_num))) 2) 2
  have ht : firstCost σ W ≤ B^2 := by
    rw [first_eq hr]
    exact (sub_le_self _ (sq_nonneg _)).trans (pow_le_pow_left₀ (norm_nonneg _) hb 2)
  have hv : 0 ≤ obs σ W 1 := by rw [readout hr,orbit]; exact sq_nonneg _
  unfold surplus penalty
  linarith only [hv,hh,mul_le_mul_of_nonneg_left ht (sq_nonneg s)]

/-- Choose the lower of two costs separately in each phase.
Use a sequence of finite tests since the choice may jump. -/
theorem select_min (h : Rich S) (ha : A.IsCanonical (centredOf S)) (s : ℝ)
    (Z Y : PositiveSpan) :
    ∃ (W : ℕ → PositiveSpan) (B : ℝ), (∀ n x, surplus (A.comp x) s (W n) ≤ B) ∧
      ∀ x, Tendsto (fun n => surplus (A.comp x) s (W n)) atTop
      (𝓝 (min (surplus (A.comp x) s Z) (surplus (A.comp x) s Y))) := by
  let u x := surplus (A.comp x) s Z
  let v x := surplus (A.comp x) s Y
  let g (n : ℕ) (x : A.space) := min 1 ((n:ℝ) * max (v x - u x) 0)
  have hg (n) : Continuous (g n) :=
    continuous_const.min (continuous_const.mul
      (((surplus_cont ha s Y).sub (surplus_cont ha s Z)).max continuous_const))
  let D := Z + (-1:ℂ) • Y
  choose U hU using fun n : ℕ => localize h ha (hg n) D (1/((n:ℝ)+1)) (by positivity)
  have hs := Excitation.unique h A ha
  obtain ⟨B,_,hB⟩ := class_bound ha hs Y
  obtain ⟨C,_,hC⟩ := class_bound ha hs D
  let M := B + (1+C)
  refine ⟨fun n => Y + U n,1 + (2*M)^4 - 4*s + 4*s^2 + 2*s^2 * M^2,?_,fun x => ?_⟩
  · intro n x
    obtain ⟨p,hr,_⟩ := hs x
    apply surplus_bound hr
    rw [map_add]
    apply (norm_add_le _ _).trans
    apply add_le_add (hB x p)
    let T := posClass (A.comp x) p
    rw [← sub_add_cancel (T (U n)) ((g n x : ℂ) • T D)]
    apply (norm_add_le _ _).trans
    apply add_le_add
    · exact (hU n x p).le.trans ((div_le_one (by positivity)).mpr (by simp))
    have hl : 0 ≤ g n x := le_min zero_le_one
      (mul_nonneg (Nat.cast_nonneg _) (le_max_right _ _))
    rw [norm_smul,Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg hl]
    exact (mul_le_of_le_one_left (norm_nonneg _) (min_le_left _ _)).trans (hC x p)
  obtain ⟨p,hr,_⟩ := Excitation.unique h A ha x
  let T := posClass (A.comp x) p
  have ht : Tendsto (fun n => T (Y + U n) - (T Y + (g n x : ℂ) • T D)) atTop (𝓝 0) := by
    apply tendsto_zero_iff_norm_tendsto_zero.mpr
    simp only [T,map_add,add_sub_add_left_eq_sub]
    exact squeeze_zero (fun _ => norm_nonneg _) (fun n => (hU n x p).le)
      tendsto_one_div_add_atTop_nhds_zero_nat
  change Tendsto _ _ (𝓝 (min (u x) (v x)))
  rcases lt_or_ge (u x) (v x) with hl | hl
  · rw [min_eq_left hl.le]
    apply surplus_limit hr
    apply tendsto_iff_norm_sub_tendsto_zero.mpr
    apply (tendsto_zero_iff_norm_tendsto_zero.mp ht).congr'
    filter_upwards [tendsto_natCast_atTop_atTop.eventually
      (eventually_ge_atTop (1/(v x - u x)))] with n hn
    have he : g n x = 1 := by
      unfold g
      rw [max_eq_left (sub_nonneg.mpr hl.le)]
      exact min_eq_left ((div_le_iff₀ (sub_pos.mpr hl)).mp hn)
    simp only [he,Complex.ofReal_one,one_smul,D,map_add,map_smul,neg_one_smul]
    congr 1
    abel
  · rw [min_eq_right hl]
    apply surplus_limit hr
    apply tendsto_iff_norm_sub_tendsto_zero.mpr
    simpa [g,max_eq_right (sub_nonpos.mpr hl)] using ht.norm

#print axioms surplus_bound
#print axioms select_min
end
end Phase
