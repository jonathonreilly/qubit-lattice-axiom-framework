import WilsonShearLocalTest

/-! Under support, matching and a positive anchor, the same test
must pass eventually in the gapped case. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear

variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α} (K : Momentum p) (P : Shape)
variable {A : Axis} {D : ℕ} (J : Rotation A D) (hd : 6 ≤ D)
variable (L : Mesh) (X : Block L)

variable (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
  (support : ∀ᵐ z ∂p.law.μ, p.law.E z ∈ A.energy)

include support in
theorem small_of_gap (a : 0 < signal K P 1) (gap : Gap A) :
    ∀ᶠ j in atTop, R j ^ 11 * value K P j < signal K P 1 := by
  have live : p.law.μ ≠ 0 := by
    intro h
    simp [signal,h] at a
  obtain ⟨δ,hδ,g⟩ := gap.2
  have edge : ∀ᵐ z ∂p.law.μ, 0 < p.law.E z → δ ≤ p.law.E z :=
    support.mono fun _ hz => g _ hz
  have r : Tendsto R atTop atTop := tendsto_pow_atTop_atTop_of_one_lt (by norm_num)
  have d : 0 < δ/2 := by positivity
  have h : Tendsto (fun j => R j ^ 11 * (exp (-(δ/2 * R j)) * (p.u 1).V))
      atTop (𝓝 0) := by
    have u := ((Real.tendsto_pow_mul_exp_neg_atTop_nhds_zero 11).comp
      (r.const_mul_atTop d)).mul_const ((p.u 1).V/(δ/2)^11)
    rw [zero_mul] at u
    apply u.congr'
    exact .of_forall fun j => by simp only [Function.comp_apply]; field_simp
  have b := h.add (fast p 11)
  rw [zero_add] at b
  filter_upwards [b.eventually (gt_mem_nhds a),r.eventually_ge_atTop 2] with j u t
  have q : 0 < R j/2 := by linarith
  have e := rate (atZero p) live edge q
  rw [show 2*(R j/2) = R j by ring,zero_value _ (R_pos _),zero_value _ q,
    show -(R j/2)*δ = -(δ/2*R j) by ring] at e
  have v := ((Probe.sandwich K P (R_pos j)).1.trans e).trans
    (mul_le_mul_of_nonneg_left (reserve p (by linarith)) (exp_pos _).le)
  rw [← mul_add] at u
  exact lt_of_le_of_lt (mul_le_mul_of_nonneg_left
    ((bracket K P j).2.trans (add_le_add_left v _)) (by positivity)) u

include support in
theorem eventual (a : 0 < signal K P 1) (g : Grids K P L X) (gap : Gap A) :
    ∀ᶠ j in atTop, ∀ᶠ n in atTop, wins L X j n := by
  filter_upwards [small_of_gap K P support a gap,limits K P L X g] with j v q
  obtain ⟨w,h,b,c⟩ := q
  filter_upwards [c.eventually_lt b v] with n hn
  exact (lt_of_mul_lt_mul_left hn (h n)).le

include hd J curl support in
theorem gap_iff_wins (a : 0 < signal K P 1) (g : Grids K P L X) :
    Gap A ↔ Wins L X :=
  ⟨fun h => ((eventual K P L X support a g h).mono fun _ e => e.frequently).frequently,
    gap_of_wins K P J hd L X curl g⟩

#print axioms small_of_gap
#print axioms eventual
#print axioms gap_iff_wins
end ObliqueWilson.Time.Shear.Probe.LocalTime
