import Thermal.LocalTemporal
import Thermal.PairExpectation

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section
variable {R : Box}

theorem mean_rank (β : ℝ) (u f : C(Slice R, ℝ)) (k : PairFn (Slice R))
    (hf : ∀ x g, f (gaugeAction R (x,g)) = f x) :
    pairMean β u (gram f * k) = pairMean β (f*u) k := by
  let a := gaugeAction R
  let s := sandwich (gaugeHaar R) a (halfWeight β R)
  let ν := (gaugeHaar R).prod (gaugeHaar R)
  have he (z : Slice R × Slice R) : s (gram f * k) z = gram f z * s k z := by
    let b (g : Gauges R × Gauges R) := (a (z.1,g.1),a (z.2,g.2))
    let w := gram (halfWeight β R) z
    change w * (∫ g, gram f (b g) * k (b g) ∂ν) =
      gram f z * (w * ∫ g, k (b g) ∂ν)
    have hx (g) : gram f (b g) = gram f z := by
      simp only [gram,ContinuousMap.coe_mk,b,a,hf]
    simp_rw [hx,integral_const_mul]
    ring
  change (∫ z, s (gram f * k) z * (u z.1 * u z.2) ∂(sliceHaar R).prod (sliceHaar R)) =
    ∫ z, s k z * ((f*u) z.1 * (f*u) z.2) ∂(sliceHaar R).prod (sliceHaar R)
  apply integral_congr_ae
  exact ae_of_all _ fun z => by
    simp only [he]
    simp only [gram,ContinuousMap.coe_mk,ContinuousMap.mul_apply]
    ring

def centered (f : C(Slice R, ℝ)) (α : ℝ) := f - ContinuousMap.const _ α

theorem local_form {β α : ℝ} (hb : 0 < β) {s : Finset (Edge R)}
    (hs : s.card ≤ 4) {f : C(Slice R, ℝ)}
    (hf : Controls (localDot s ^ 4) 4096 f) (ha : |α| ≤ 1)
    (hg : ∀ x g, f (gaugeAction R (x,g)) = f x)
    {u : C(Slice R, ℝ)} (hu : ∀ x, 0 ≤ u x) :
    fourWeight β * Real.exp (-4*β) *
      form β ((centered f α)^2*u) ((centered f α)^2*u) ≤
      form β (centered f α * u) (centered f α * u) := by
  let G := centered f α
  have hh (x g) : G (gaugeAction R (x,g)) = G x := by simp [G,centered,hg]
  have he := mean_gram β (G*u) (temporal_reserve hb hf ha)
  change 0 ≤ pairMean β (G*u) (temporal β R - fourWeight β • (gram G * outside β s)) at he
  rw [map_sub,map_smul,smul_eq_mul,mean_temporal,mean_rank _ _ _ _ hh,
    ← mul_assoc G G u,← sq,sub_nonneg] at he
  have hp (x) : 0 ≤ (G^2*u) x := by
    rw [ContinuousMap.mul_apply,ContinuousMap.pow_apply]
    exact mul_nonneg (sq_nonneg _) (hu x)
  have hd : pairMean β (G^2*u) (Real.exp (-4*β) • temporal β R) ≤
      pairMean β (G^2*u) (outside β s) := mean_mono β hp fun x y => outside_lower hb.le hs (x,y)
  rw [map_smul,smul_eq_mul,mean_temporal] at hd
  rw [mul_assoc]
  exact (mul_le_mul_of_nonneg_left hd (fourWeight_pos hb).le).trans he

#print axioms mean_rank
#print axioms local_form
end
end GapChain.Thermal
