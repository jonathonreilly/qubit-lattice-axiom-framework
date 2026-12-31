import WilsonShearProbeDecay

/-! The fixed probe need not have overlap with every excited state.
Only the forward cone, support and the charge assumptions are used. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe
open Smear
variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α} (K : Momentum p)
variable (P : Shape) {A : Axis} {D : ℕ} (J : Rotation A D)
open Wave.Band.Transverse

def atZero (p : FaceRay.Data α) : Momentum p where
  k _ _ := 0
  measurable _ := measurable_const
  cone z := by simpa using sq_nonneg (p.law.E z)

theorem zero_value (p : FaceRay.Data α) {r : ℝ} (hr : 0 < r) :
    M (atZero p) r = (p.u r).V := by
  rw [p.heat _ hr,CurlRay.heat,Real.exp_log hr]
  simp [M,denom,atZero]

theorem fades_of_gap (support : ∀ᵐ z ∂p.law.μ, p.law.E z ∈ A.energy)
    (gap : Gap A) : Fades K P := by
  intro ε he
  by_cases live : p.law.μ = 0
  · exact .of_forall fun j => by simp [signal,live,he.le]
  obtain ⟨δ,hδ,g⟩ := gap.2
  have edge : ∀ᵐ z ∂p.law.μ, 0 < p.law.E z → δ ≤ p.law.E z :=
    support.mono fun _ hz => g _ hz
  have u : Tendsto R atTop atTop := tendsto_pow_atTop_atTop_of_one_lt (by norm_num)
  have t := (transient (show 0 < δ/2 by positivity) (p.u 1).V).eventually (gt_mem_nhds he)
  filter_upwards [t,u.eventually_ge_atTop 2] with j h hj
  have hr : 0 < R j/2 := by linarith
  have e := rate (atZero p) live edge hr
  rw [show 2*(R j/2) = R j by ring,zero_value _ (R_pos _),zero_value _ hr,
    show -(R j/2)*δ = -(δ/2*R j) by ring] at e
  refine le_trans ?_ h.le
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  exact (Probe.sandwich K P (R_pos j)).1.trans
    (e.trans (mul_le_mul_of_nonneg_left (reserve p (by linarith)) (exp_pos _).le))

include J in
theorem gap_iff_fades (hd : 6 ≤ D) (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
    (support : ∀ᵐ z ∂p.law.μ, p.law.E z ∈ A.energy) : Gap A ↔ Fades K P :=
  ⟨fades_of_gap K P support,gap_of_fades K P J hd curl⟩

#print axioms zero_value
#print axioms fades_of_gap
#print axioms gap_iff_fades
end ObliqueWilson.Time.Shear.Probe
