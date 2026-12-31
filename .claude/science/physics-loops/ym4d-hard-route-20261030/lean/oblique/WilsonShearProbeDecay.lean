import WilsonShearDetection

/-! Charge comparison for one fixed probe at dyadic distances. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe
open Smear
variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α} (K : Momentum p)
variable (P : Shape) {A : Axis} {D : ℕ} (J : Rotation A D)
open Wave.Band.Transverse

theorem reserve (p : FaceRay.Data α) {r : ℝ} (hr : 1 ≤ r) :
    (p.u r).V ≤ (p.u 1).V := by
  rw [p.heat _ (by linarith),p.heat _ one_pos]
  exact CurlRay.decreasing p.law (log_le_log one_pos hr)

theorem transient {δ : ℝ} (hd : 0 < δ) (C : ℝ) :
    Tendsto (fun j => (R j)^8 * (exp (-(δ*R j)) * C)) atTop (𝓝 0) := by
  have u : Tendsto R atTop atTop := tendsto_pow_atTop_atTop_of_one_lt (by norm_num)
  have h := ((Real.tendsto_pow_mul_exp_neg_atTop_nhds_zero 8).comp
    (u.const_mul_atTop hd)).mul_const (C/δ^8)
  rw [zero_mul] at h
  apply h.congr'
  exact .of_forall fun j => by simp only [Function.comp_apply]; field_simp

def Fades : Prop := ∀ ε : ℝ, 0 < ε → ∀ᶠ j in atTop, (R j)^8 * signal K P (R j) ≤ ε

theorem late_read (curl : ∀ t, 0 < t → A.signal t = (p.u t).H) (fade : Fades K P)
    {ε : ℝ} (he : 0 < ε) : ∀ᶠ j in atTop, reading A (j+2) ≤ ε := by
  let η := ε / (17*2*4^8)
  have hη : 0 < η := by unfold η; positivity
  have t := (transient one_pos (p.u 1).V).eventually (gt_mem_nhds hη)
  filter_upwards [fade η hη,t] with j h a
  rw [one_mul] at a
  have c := mul_le_mul_of_nonneg_left (reserve p (show 1 ≤ R j by
    unfold R; exact one_le_pow₀ (by norm_num))) (show 0 ≤ R j^8*exp (-R j) by positivity)
  refine (Probe.read K P A curl j).trans ?_
  unfold η at h a
  linarith only [a,c,h]

include J in
theorem gap_of_fades (hd : 6 ≤ D) (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
    (fade : Fades K P) : Gap A := by
  have f := floor_pos J
  obtain ⟨j,hj⟩ := eventually_atTop.1
    (late_read K P curl fade (ε:=floorW J/4096) (by positivity))
  obtain ⟨m,hm⟩ := pow_unbounded_of_one_lt (W J (j+2) / floorW J) (by norm_num : (1:ℝ) < 4)
  by_contra low
  have late := mul_lt_mul_of_pos_left (sustained J low (j+2+m))
    (by positivity : 0 < (4:ℝ)^m)
  obtain ⟨k,hk,big⟩ := scale_hit J hd (j+2) m ((div_lt_iff₀ f).mp hm).le late
  rw [show j+2+k = j+k+2 by omega] at big
  have t : (4:ℝ)^k ≤ 4^m := pow_le_pow_right₀ (by norm_num) hk.le
  linarith only [big,mul_le_mul_of_nonneg_right t f.le,
    mul_le_mul_of_nonneg_left (hj (j+k) (by omega)) (by positivity : (0:ℝ) ≤ 4^k)]

#print axioms transient
#print axioms late_read
#print axioms gap_of_fades
end ObliqueWilson.Time.Shear.Probe
