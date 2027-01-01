import Thermal.ActionMean
import Thermal.WindingBound

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box} {I : Type*}

def frameFree (f : C(Slice R, ℝ)) :=
  ∀ x g, f (gaugeAction R (x,g)) = f x

theorem mean_jump (β : ℝ) (u : C(Slice R, ℝ)) {f : C(Slice R, ℝ)}
    (hf : frameFree f) :
    pairMean β u (stepSquare f * temporal β R) = jump β u f := by
  let k := temporal β R
  let a := gaugeAction R
  let s := sandwich (gaugeHaar R) a (halfWeight β R)
  let ν := (gaugeHaar R).prod (gaugeHaar R)
  have he (z : Slice R × Slice R) : s (stepSquare f * k) z = stepSquare f z * s k z := by
    let b (g : Gauges R × Gauges R) := (a (z.1,g.1),a (z.2,g.2))
    let w := gram (halfWeight β R) z
    change w * (∫ g, stepSquare f (b g) * k (b g) ∂ν) =
      stepSquare f z * (w * ∫ g, k (b g) ∂ν)
    have hx (g) : stepSquare f (b g) = stepSquare f z := by
      simp only [stepSquare,ContinuousMap.coe_mk,b,a,hf _ _]
    simp_rw [hx,integral_const_mul]
    ring
  unfold jump
  rw [transferKernel_eq_sandwich]
  change (∫ z, s (stepSquare f * k) z * (u z.1 * u z.2) ∂(sliceHaar R).prod (sliceHaar R)) =
    ∫ z, s k z * (u z.1 * u z.2) * stepSquare f z ∂(sliceHaar R).prod (sliceHaar R)
  exact integral_congr_ae (ae_of_all _ fun z => by simp only [he]; ring)

theorem invariant_upper {β a : ℝ} (hb : 0 ≤ β) (ha : 0 ≤ a)
    {u : C(Slice R, ℝ)} (hp : ∀ x, 0 ≤ u x) (s : Finset I) (F : I → C(Slice R, ℝ))
    (hg : ∀ i, frameFree (F i))
    (h : ∀ x y : Slice R, ∑ i ∈ s, (F i x - F i y)^2 ≤ a * temporalAction (x,y)) :
    2 * β * (∑ i ∈ s, jump β u (F i)) ≤
      a * (8 * Fintype.card (Edge R)) * ‖transfer β R‖ * ‖trial u‖^2 := by
  let M := pairMean β u
  have he : M ((2 * β) • ∑ i ∈ s, stepSquare (F i) * temporal β R) ≤
      M (a • measuredCost β R) := by
    refine mean_mono β hp fun x y => ?_
    simp only [ContinuousMap.sum_apply,ContinuousMap.smul_apply,smul_eq_mul,
      ContinuousMap.mul_apply,measuredCost_apply hb,stepSquare,ContinuousMap.coe_mk,
      ← Finset.sum_mul]
    have ht : 0 < temporal β R (x,y) := Real.exp_pos _
    linarith only [mul_le_mul_of_nonneg_right (h x y) (mul_nonneg hb ht.le)]
  unfold M at he
  rw [map_smul,map_sum,map_smul,smul_eq_mul,smul_eq_mul] at he
  simp_rw [fun i => mean_jump β u (hg i)] at he
  refine he.trans ?_
  have hm := action_mean hb hp
  linarith only [mul_le_mul_of_nonneg_left hm ha,mul_le_mul_of_nonneg_left (form_le β u)
    (by positivity : 0 ≤ a * (8 * Fintype.card (Edge R)))]

theorem invariant_price {β q a d : ℝ} (hb : 0 < β) (hu : q < 1)
    {u : C(Slice R, ℝ)} (h : OddBound β q u)
    (ha : 0 ≤ a) (s : Finset I) (F : I → C(Slice R, ℝ))
    (hs : ∀ i, ∃ b, ∀ x, F i (seam R b * x) = -F i x)
    (hg : ∀ i, frameFree (F i)) (hd : ∀ x, d ≤ ∑ i ∈ s, F i x ^ 2)
    (hj : ∀ x y : Slice R, ∑ i ∈ s, (F i x - F i y)^2 ≤ a * temporalAction (x,y)) :
    β * (1-q) * d ≤ 2 * a * Fintype.card (Edge R) := by
  have he := (mul_le_mul_of_nonneg_left (family_lower hb.le hu h s F hs hd)
    (by positivity : 0 ≤ 2*β)).trans (invariant_upper hb.le ha h.nonneg s F hg hj)
  apply le_of_mul_le_mul_right _ h.mass
  apply le_of_mul_le_mul_right _ (norm_pos_iff.mpr (transfer_ne_zero β R))
  linarith only [he]

#print axioms mean_jump
#print axioms invariant_upper
#print axioms invariant_price
end
end GapChain.Thermal
