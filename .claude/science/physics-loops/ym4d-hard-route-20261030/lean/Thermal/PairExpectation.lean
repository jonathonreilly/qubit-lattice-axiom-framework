import Thermal.GaussianShift
import Thermal.Energy

/-! The positive linear functional obtained by independent endpoint
gauge averaging, spatial weighting and pairing with the same trial
function. For nonnegative trials it also preserves pointwise order. -/

namespace GapChain.Thermal
open Wilson MeasureTheory Kernel
open scoped InnerProductSpace
noncomputable section
variable {R : Box}

def pairIntegral (u : C(Slice R, ℝ)) : PairFn (Slice R) →ₗ[ℝ] ℝ where
  toFun k := ∫ z, k z * (u z.1 * u z.2) ∂(sliceHaar R).prod (sliceHaar R)
  map_add' a b := by
    simp only [ContinuousMap.add_apply,add_mul]
    apply integral_add <;> exact Continuous.integrable_of_hasCompactSupport
      (by fun_prop) (HasCompactSupport.of_compactSpace _)
  map_smul' c a := by
    simp only [ContinuousMap.smul_apply,RingHom.id_apply,smul_eq_mul,mul_assoc,integral_const_mul]

def pairMean (β : ℝ) (u : C(Slice R, ℝ)) : PairFn (Slice R) →ₗ[ℝ] ℝ :=
  (pairIntegral u).comp (sandwich (gaugeHaar R) (gaugeAction R) (halfWeight β R)).toLinearMap

theorem mean_temporal (β : ℝ) (u : C(Slice R, ℝ)) :
    pairMean β u (temporal β R) = form β u u := by
  unfold form
  rw [transferKernel_eq_sandwich]
  rfl

theorem pair_positive (k : PairFn (Slice R)) (u : C(Slice R, ℝ))
    (h : (realOperator (sliceHaar R) k).IsPositive) : 0 ≤ pairIntegral u k := by
  have hk : MemLp (fun z => (k z : ℂ)) 2 ((sliceHaar R).prod (sliceHaar R)) :=
    (Complex.continuous_ofReal.comp k.continuous).memLp_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  have he : ⟪trial u,realOperator (sliceHaar R) k (trial u)⟫_ℂ = (pairIntegral u k:ℂ) := by
    rw [realOperator_eq _ _ hk,pairing]
    change _ = ((∫ z, k z * (u z.1 * u z.2) ∂(sliceHaar R).prod (sliceHaar R) : ℝ):ℂ)
    rw [← integral_complex_ofReal]
    apply integral_congr_ae
    filter_upwards [(measurePreserving_fst (μ := sliceHaar R) (ν := sliceHaar R)).quasiMeasurePreserving.ae
      (trial_lp u).coeFn_toLp,(measurePreserving_snd (μ := sliceHaar R) (ν := sliceHaar R)).quasiMeasurePreserving.ae
        (trial_lp u).coeFn_toLp] with z hx hy
    change trial u z.1 = (u z.1 : ℂ) at hx
    change trial u z.2 = (u z.2 : ℂ) at hy
    simp only [hx,hy,Complex.conj_ofReal,Complex.ofReal_mul]
  have hh := h.re_inner_nonneg_right (trial u)
  rw [he] at hh
  exact hh

theorem mean_gram (β : ℝ) (u : C(Slice R, ℝ)) {k : PairFn (Slice R)}
    (h : k ∈ closure {p | FiniteGram p}) : 0 ≤ pairMean β u k :=
  pair_positive _ u (positive_sandwich _ _ _ _ h)

theorem mean_mono (β : ℝ) {u : C(Slice R, ℝ)} (hu : ∀ x, 0 ≤ u x)
    {k l : PairFn (Slice R)} (h : ∀ x y, k (x,y) ≤ l (x,y)) :
    pairMean β u k ≤ pairMean β u l := by
  let a := gaugeAction R
  let s := sandwich (gaugeHaar R) a (halfWeight β R)
  have hi (f : PairFn (Slice R)) :
      Integrable (fun z => s f z * (u z.1 * u z.2)) ((sliceHaar R).prod (sliceHaar R)) :=
    Continuous.integrable_of_hasCompactSupport (by fun_prop) (HasCompactSupport.of_compactSpace _)
  refine integral_mono (hi k) (hi l) fun z =>
    mul_le_mul_of_nonneg_right ?_ (mul_nonneg (hu _) (hu _))
  let ν := (gaugeHaar R).prod (gaugeHaar R)
  let b (g : Gauges R × Gauges R) := (a (z.1,g.1), a (z.2,g.2))
  have hm (f : PairFn (Slice R)) : Integrable (fun g => f (b g)) ν :=
    Continuous.integrable_of_hasCompactSupport (by unfold b; fun_prop) (HasCompactSupport.of_compactSpace _)
  have hw : 0 ≤ gram (halfWeight β R) z := mul_nonneg (Real.exp_pos _).le (Real.exp_pos _).le
  exact mul_le_mul_of_nonneg_left (integral_mono (hm k) (hm l) fun g => h _ _) hw

#print axioms mean_temporal
#print axioms pair_positive
#print axioms mean_gram
#print axioms mean_mono
end
end GapChain.Thermal
