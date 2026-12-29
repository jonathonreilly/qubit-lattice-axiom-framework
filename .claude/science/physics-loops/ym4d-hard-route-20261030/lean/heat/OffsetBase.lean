import OffsetCost
import OffsetTest

/-!
A uniform lower estimate for the same bare difference with coefficient
60 in place of 540/7. This part needs no mass or charge assumption.
-/
noncomputable section
open MeasureTheory Real FaceRay FaceEdge Filter Topology
namespace Offset

theorem square {β : Type*} [MeasurableSpace β] {μ : Measure β} {s q : β → ℝ}
    (ha : Integrable (fun x => q x ^ 2) μ)
    (hb : Integrable (fun x => s x * q x) μ)
    (hc : Integrable (fun x => s x ^ 2) μ) :
    36 * (∫ x, s x * q x ∂μ) ≤ 4*(∫ x, q x ^ 2 ∂μ) + 81*∫ x, s x ^ 2 ∂μ := by
  rw [← integral_const_mul,← integral_const_mul,← integral_const_mul,
    ← integral_add (ha.const_mul _) (hc.const_mul _)]
  apply integral_mono (hb.const_mul 36) ((ha.const_mul 4).add (hc.const_mul 81))
  intro x
  dsimp
  linarith only [sq_nonneg (2*q x - 9*s x)]

theorem coefficient (u : Shell) (mix : 36*u.B ≤ 4*u.A+81*u.C) :
    601/10*u.V ≤ 4499/1000*u.D + 2998/1000*F u := by
  obtain ⟨a,b,c,A,B,C⟩ := u.pos
  unfold F Shell.V Shell.P Shell.Z Shell.D
  linarith only [a,b,c,A,B,C,mix]

variable {β : Type*} [MeasurableSpace β]

/-- Two exponential tangents compare the first heat moment at x
to the mean at 1. Use a third tangent to get a short-step bound. -/
theorem short (f : CurlRay.Spectrum β) {x y k : ℝ}
    (hx : 1 < x) (hxy : x ≤ y) (small : (y-x)*k ≤ 1/1001)
    (bound : CurlRay.moment f (log 1) ≤ k * CurlRay.heat f (log 1)) :
    CurlRay.heat f (log x) ≤ 1001/1000 * CurlRay.heat f (log y) := by
  have xp : 0 < x := by linarith
  have yp := xp.trans_le hxy
  have a := CurlRay.support f (log x) (log 1) (-((x-1)*k))
  have b := CurlRay.support f (log 1) (log x) ((x-1)*k)
  have c := CurlRay.support f (log y) (log x) 0
  rw [exp_log xp,exp_log one_pos,exp_neg,inv_mul_le_iff₀ (exp_pos _)] at a
  rw [exp_log xp,exp_log one_pos] at b
  rw [exp_log yp,exp_log xp,exp_zero,one_mul,sub_zero,one_mul] at c
  have d : CurlRay.heat f (log 1) ≤ exp ((x-1)*k) * CurlRay.heat f (log x) := by
    linarith only [a,mul_le_mul_of_nonneg_left bound (sub_nonneg.mpr hx.le)]
  have r := le_of_mul_le_mul_left (b.trans d) (exp_pos _)
  have v : CurlRay.moment f (log x) ≤ k * CurlRay.heat f (log x) := by
    apply le_of_mul_le_mul_left _ (sub_pos.mpr hx)
    linarith only [r]
  linarith only [c,mul_le_mul_of_nonneg_left v (sub_nonneg.mpr hxy),
    mul_le_mul_of_nonneg_right small (CurlRay.nonneg f (log x))]

variable {α : Type*} [MeasurableSpace α] (p : Data α) {d j : ℝ}

theorem radial_lower (hd : 0 < d) (hj : 1000 ≤ j) :
    4499/1000*(p.u (rad d 2 j)).D ≤ j^2*(V p d 1 j - V p d 2 j) := by
  let x := rad d 1 j
  let y := rad d 2 j
  have jp : 0 < j := by linarith
  have hx : 0 < x := rad_pos hd _ jp
  have hy : 0 < y := rad_pos hd _ jp
  have r : 4499/1000*y ≤ j^2*(y-x) := by
    have u : x^2 = d^2*(j^2+3) := by
      unfold x rad
      rw [mul_pow,sq_sqrt (by positivity),one_pow,mul_one]
    have v : y^2 = d^2*(j^2+12) := by
      unfold y rad
      rw [mul_pow,sq_sqrt (by positivity)]
      ring
    apply le_of_mul_le_mul_left _ hy
    linarith only [mul_nonneg (sq_nonneg j) (sq_nonneg (y-x)),sq_nonneg d,
      congrArg (fun a => j^2*a) u,congrArg (fun a => j^2*a) v,v,
      mul_le_mul_of_nonneg_left (show 1000000 ≤ j^2 by nlinarith) (sq_nonneg d)]
  have b := support p (a := 0) hx hy
  rw [exp_zero,one_mul,sub_zero,one_mul] at b
  have s : 0 ≤ CurlRay.moment p.law (log y) :=
    integral_nonneg fun z => mul_nonneg (p.law.positive z) (exp_pos _).le
  unfold V
  rw [p.derivative _ hy]
  linarith only [mul_le_mul_of_nonneg_left b (sq_nonneg j),mul_le_mul_of_nonneg_right r s]

theorem lower_at (hd : 0 < d) (hj : 1000 ≤ j)
    (hv : V p d 1 j ≤ 1001/1000*V p d 2 j)
    (hf : F (p.u (rad d 1 j)) ≤ 1001/1000*F (p.u (rad d 2 j)))
    (mix : ∀ t, 0 < t → 36*(p.u t).B ≤ 4*(p.u t).A+81*(p.u t).C)
    (live : Live p) :
    60*(-corr p d 1 j) < j^2*(corr p d 2 j - corr p d 1 j) := by
  let u := p.u (rad d 1 j)
  let v := p.u (rad d 2 j)
  have jp : 0 < j := by linarith
  have tv := rad_pos hd 2 jp
  have vpos : 0 < v.V := live _ tv
  have a := bound_pair u jp
  have b := bound_pair v (show 0 < j/2 by positivity)
  have e (w : Shell) : 0 ≤ F w := (positive w).2.2.1
  have z : 0 ≤ pair u j + u.V := by
    apply nonneg_of_mul_nonneg_right _ (sq_pos_of_pos jp)
    exact le_trans (sub_nonneg.mpr ((div_le_iff₀ (by positivity)).mpr
      (by linarith only [mul_le_mul_of_nonneg_left (show 6 ≤ j^2 by nlinarith) (e u)]))) a.2
  have small : 6*F v/(j/2)^2 ≤ 1/4000*F v := by
    rw [div_le_iff₀ (by positivity)]
    linarith only [mul_le_mul_of_nonneg_left (show 24000 ≤ (j/2)^2 by nlinarith) (e v)]
  have r := radial_lower p hd hj
  unfold V at hv r
  unfold corr
  rw [div_one]
  linarith only [hv,hf,vpos,a.1,b.2,z,small,r,coefficient v (mix _ tv)]

theorem lower_tail (hd : 0 < d) (live : Live p) (f : CurlRay.Spectrum β)
    (fheat : ∀ t, 0 < t → F (p.u t) = CurlRay.heat f (log t))
    (mix : ∀ t, 0 < t → 36*(p.u t).B ≤ 4*(p.u t).A+81*(p.u t).C) :
    ∀ᶠ j in atTop, 60*(-corr p d 1 j) < j^2*(corr p d 2 j - corr p d 1 j) := by
  have limit : Tendsto (fun j => rad d 2 j - rad d 1 j) atTop (𝓝 0) := by
    have h := (tendsto_inv_atTop_zero (𝕜 := ℝ)).mul (step d)
    rw [zero_mul] at h
    apply h.congr'
    filter_upwards [eventually_gt_atTop 0] with j hj
    exact inv_mul_cancel_left₀ hj.ne' _
  have ev (s : CurlRay.Spectrum β) (pos : 0 < CurlRay.heat s (log 1)) :
      ∀ᶠ j in atTop, CurlRay.heat s (log (rad d 1 j)) ≤
        1001/1000*CurlRay.heat s (log (rad d 2 j)) := by
    let k := CurlRay.moment s (log 1) / CurlRay.heat s (log 1)
    have h := limit.mul_const k
    rw [zero_mul] at h
    filter_upwards [(grow hd 1).eventually (eventually_gt_atTop 1),
      h.eventually (gt_mem_nhds (by norm_num : (0:ℝ) < 1/1001))] with j hj q
    exact short s hj (by unfold rad; gcongr; norm_num) q.le (div_mul_cancel₀ _ pos.ne').ge
  have fp : 0 < CurlRay.heat f (log 1) := by
    rw [← fheat 1 one_pos]
    have h := (p.u 1).bounds
    have g := live 1 one_pos
    have H := (costs (p.u 1)).2.1
    unfold F
    linarith [h.2.2.1,h.2.2.2]
  let k := mean p 1
  have h := limit.mul_const k
  rw [zero_mul] at h
  filter_upwards [eventually_ge_atTop (1000:ℝ),ev f fp,
    (grow hd 1).eventually (eventually_gt_atTop 1),
    h.eventually (gt_mem_nhds (by norm_num : (0:ℝ) < 1/1001))] with j hj eq hx q
  have jp : 0 < j := by linarith
  have a := rad_pos hd 1 jp
  have b := rad_pos hd 2 jp
  apply lower_at p hd hj _ _ mix live
  · unfold V
    rw [p.heat _ a,p.heat _ b]
    apply short p.law hx (by unfold rad; gcongr; norm_num) q.le
    rw [← p.heat _ one_pos]
    exact (mean_eq p live one_pos).ge
  · rwa [fheat _ a,fheat _ b]

#print axioms square
#print axioms coefficient
#print axioms short
#print axioms radial_lower
#print axioms lower_at
#print axioms lower_tail
end Offset
