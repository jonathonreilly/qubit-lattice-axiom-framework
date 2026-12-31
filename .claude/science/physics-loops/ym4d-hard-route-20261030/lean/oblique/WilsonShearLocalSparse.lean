import WilsonShearLocalEdge

/-! The early and middle portions are paid once. A sufficiently
small filtered reading at just one remaining order gives an edge. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear

variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α} (K : Momentum p) (P : Shape)
variable {A : Axis} {D : ℕ} (J : Rotation A D) (hd : 6 ≤ D)

variable (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)

theorem transfer (j : ℕ) :
    (p.u (8*R j)).V ≤ 16 * value K P j + 17 * error p j := by
  have a : 1 ≤ R j := one_le_pow₀ (by norm_num : (1:ℝ) ≤ 2)
  have b : 0 < R (j+2) := R_pos _
  have c : R (j+2) = 4*R j := by unfold R; rw [pow_add]; ring
  have u : (p.u (R (j+2))).V ≤ (p.u (1/2)).V := by
    rw [p.heat _ b,p.heat _ (by norm_num)]
    exact CurlRay.decreasing p.law (log_le_log (by norm_num) (by linarith))
  have v : exp (-(R (j+2))) * (p.u (R (j+2))).V ≤ error p j :=
    mul_le_mul (exp_monotone (by linarith only [a,c])) u (p.u _).bounds.1 (exp_pos _).le
  rw [show 8*R j = 2*R (j+2) by linarith]
  linarith only [(Probe.sandwich K P b).2,(bracket K P j).1,v]

include hd curl in
theorem filtered_edge (m j : ℕ) (a : ready J p m)
    (b : R j ^ 10 * (16 * value K P j + 17 * error p j) ≤ price J m) :
    ∀ e ∈ A.energy, 0 < e → 1/(4*R (m+2*j)) ≤ e :=
  single_edge J hd p curl m j a
    ((mul_le_mul_of_nonneg_left (transfer K P j) (by positivity)).trans b)

theorem fast (p : FaceRay.Data α) (l : ℕ) :
    Tendsto (fun j => R j ^ l * error p j) atTop (𝓝 0) := by
  have a : Tendsto R atTop atTop := tendsto_pow_atTop_atTop_of_one_lt (by norm_num)
  have b := ((Real.tendsto_pow_mul_exp_neg_atTop_nhds_zero l).comp
    (a.const_mul_atTop (by norm_num : (0:ℝ)<1/2))).mul_const ((p.u (1/2)).V/(1/2)^l)
  rw [zero_mul] at b
  apply b.congr'
  exact .of_forall fun j => by simp only [Function.comp_apply,error,mul_pow]; field_simp

include J hd curl in
theorem sparse_gap {C : ℝ} (h : ∃ᶠ j in atTop, R j ^ 11 * value K P j ≤ C) :
    Gap A := by
  obtain ⟨m,a⟩ := prepare J p
  have b := price_pos J m
  have r : Tendsto R atTop atTop := tendsto_pow_atTop_atTop_of_one_lt (by norm_num)
  obtain ⟨j,q,u,v⟩ := (h.and_eventually
    ((r.eventually_ge_atTop (32*C/price J m)).and
      ((fast p 10).eventually (gt_mem_nhds (show 0 < price J m / 34 by positivity))))).exists
  have x : 32*(R j ^ 10 * value K P j) ≤ price J m := by
    apply le_of_mul_le_mul_left _ (R_pos j)
    linarith only [q,(div_le_iff₀ b).mp u]
  have t := R_pos (m+2*j)
  exact ⟨A.excited,1/(4*R (m+2*j)),by positivity,
    filtered_edge K P J hd curl m j a (by linarith only [x,v])⟩

#print axioms transfer
#print axioms filtered_edge
#print axioms sparse_gap
end ObliqueWilson.Time.Shear.Probe.LocalTime
