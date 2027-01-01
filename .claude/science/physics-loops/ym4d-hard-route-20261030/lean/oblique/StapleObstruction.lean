import StaplePrice

/-! A matched window proof would require a better constant
than these explicit bounds along arbitrarily fine lattices. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Response Columns Shear Shear.Ward Shear.Ward.Arm
attribute [local instance] Response.countable Response.prob
open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery
variable (L : Mesh)
namespace Strip
open Shear.Ward.Arm.Distant
variable {q : ℝ}

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
variable (g : Tables p L (Circle.localBlock L)) (ok : Shear.Probe.LocalTime.Aligned L)
  (live : 0 < (p.u 1).V)
include g ok live

theorem limitation :
    ∀ᶠ n in atTop, ∀ q : ℝ, explicit (side L n) (step L n) (L.β n) ≤ q → q ≤ 1 →
      ∀ m : ℕ, 2*(m*step L n) ≤ L.B n+1 →
      unitLag L n (step L n) < 10 * double q ^ m := by
  filter_upwards [tiny L p g ok live 1,room_all L 0,room_mul L 100] with n h a c
  intro q b u m r
  rw [explicit] at b
  have lo := a.1
  split at b
  next small =>
    have v := small_price b u r
    have y := h small
    rw [one_mul] at y
    apply lt_of_mul_lt_mul_left _ (show 0 ≤ (2:ℝ)^(L.B n) by positivity)
    linarith only [v,y]
  next large =>
    have t : 100 ≤ side L n := by unfold side; omega
    have k : m ≤ side L n := by
      have := Nat.le_mul_of_pos_right m (show 0 < step L n by omega)
      unfold side
      omega
    have v := large_price t (lt_of_not_ge large) k b u
    have j := a.2 0 le_rfl
    simp only [Shear.Probe.height,pow_zero,one_mul] at j
    have top : step L n + 4 ≤ L.B n + 1 := by omega
    have x : unitLag L n (step L n) ≤ 4 := by
      unfold unitLag
      rw [← walls (N:=side L n) (B:=L.B n+1) (L.β n) rfl lo top odd]
      exact (ceiling _ _ _).trans (Shear.moment _ _)
    linarith only [v,x]

theorem improvement (h : q ≤ 1) (w : Fits L q) :
    ∃ᶠ n in atTop, Window (L.β n) (side L n) (step L n) q ∧
      q < explicit (side L n) (step L n) (L.β n) := by
  refine ((w 10 (by norm_num)).and_eventually (limitation L p g ok live)).mono ?_
  rintro n ⟨⟨a,m,r,b⟩,u⟩
  exact ⟨a,lt_of_not_ge fun e => b.not_gt (u q e h m r)⟩

#print axioms limitation
#print axioms improvement
end Strip
end ObliqueWilson.Time.Staple
