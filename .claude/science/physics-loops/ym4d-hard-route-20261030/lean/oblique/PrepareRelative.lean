import PrepareTable

/-! On a gapless axis the integrated error is eventually absorbed
by the signal. This gives a multiplicative lower comparison with
the same constant at every late distance. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint
open Smear
variable {A : Axis} {D q : ℕ} (J : Rotation A D) (hd : q+5 ≤ D)
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)

variable {p} (M : Momentum p) (P : Shape) (L : Mesh) (X : Block L)

theorem anchor_nn : ∀ᶠ n in atTop, 0 ≤ lag L X n 1 := by
  simpa only [← at_scale,pow_zero] using positive L X 0

include J curl in
theorem relative_floor (d : 6 ≤ D) (low : ¬ Gap A) (g : Grids M P L X)
    (align : Aligned L) :
    ∃ C : ℝ, 0 < C ∧ ∀ᶠ j in atTop, ∀ᶠ n in atTop,
      critical p j * lag L X n 1 < C * eighth L X n j := by
  let C := 32*K*(|signal M P 1|+1)
  have c : 0 < C := by have := kpos; unfold C; positivity
  have b : 32*K*signal M P 1 ≤ C :=
    mul_le_mul_of_nonneg_left ((le_abs_self _).trans (le_add_of_nonneg_right zero_le_one))
      (mul_nonneg (by norm_num) kpos.le)
  let e := Moments.factor * (p.u (1/2)).V
  refine ⟨C,c,?_⟩
  filter_upwards [table_upper M P L X g align,above_error J curl d low (2*(16*e+17))]
    with j t u
  by_contra! f
  have a := t (critical p j / C) (f.mono fun n h => by
    rw [div_mul_eq_mul_div,le_div_iff₀ c,mul_comm]
    exact h)
  have r := absorb (p:=p) j _ C c b
  unfold e at u
  linarith only [a,r,u]

#print axioms anchor_nn
#print axioms relative_floor
end ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint
