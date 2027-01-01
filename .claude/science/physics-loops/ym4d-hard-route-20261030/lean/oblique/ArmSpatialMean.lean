import ArmGrid

/-! The loss condition follows on the enlarged mesh when the
normalized spatial reading has a positive limit. If the limit is
zero, sixth-power monotonicity suffices on the continuum side. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

open Smear Probe Probe.LocalTime StressCharge Filter
open Probe.LocalTime.Recovery
variable (L : Mesh)
open Topology
variable (q : ℕ → ℕ) (w : Wide L q) (bp : ∀ᶠ n in atTop, 1 ≤ L.β n)
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (timing : Probe.LocalTime.Aligned L) (u : PlaneTables L q p)

def SpatialMean : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ᶠ m : ℕ in atTop, ∃ᶠ n : ℕ in atTop,
    signed (spatialLag L n (2*q n+3)) m ≤ m * ε * spatialLag L n (2*q n+3) 0

include w bp u in
theorem relative_means (live : 0 < (p.u 1).V) (h : SpatialMean L q) : PlaneMean L := by
  intro ε ep
  refine (h ε ep).mono fun m hm η hp => ?_
  have r := (origin_limit L q p u).const_mul η
  have a := w.2.eventually_lt r (mul_pos hp live)
  refine (hm.and_eventually ((budgets L w bp).and a)).mono ?_
  rintro n ⟨b,k,t⟩
  refine ⟨_,_,k,?_,b⟩
  rw [mul_left_comm η] at t
  exact (lt_of_mul_lt_mul_left t (sq_nonneg _)).le

theorem silent (z : (p.u 1).V = 0) (m : ℕ) : total p m ≤ 0 := by
  refine sum_nonpos fun j _ => ?_
  have a := sixth p one_pos (show 1 ≤ R j from one_le_pow₀ (by norm_num))
  rw [z,mul_zero] at a
  have k : 0 ≤ scaled p (R (j+1)) :=
    mul_nonneg (pow_nonneg (R_pos _).le _) (p.u _).bounds.1
  exact mul_nonpos_of_nonneg_of_nonpos (sq_nonneg _) (sub_nonpos.mpr (a.trans k))

include w bp timing u in
theorem gap_of_spatial (h : SpatialMean L q)
    {A : Axis} {D : ℕ} (J : Rotation A D) (hd : 6 ≤ D) (r : Radial p)
    (upper : ∀ t, 0 < t → A.signal t ≤ (p.u t).H) : Gap A := by
  by_contra low
  rcases (p.u 1).bounds.1.eq_or_lt with z|live
  · obtain ⟨m,a⟩ := (linear p J hd r upper low).exists
    have t := tol_pos J
    exact a.not_ge ((silent p z.symm m).trans (by positivity))
  have g := from_plane L q w bp p timing u
  have c := cheap_of_plane L (relative_means L q w bp p u live h)
  obtain ⟨δ,d,v⟩ := lower_mean p L (Circle.localBlock L) g timing (Circle.reversal L)
    J hd r upper low
  obtain ⟨m,a,b⟩ := ((c δ d).and_eventually v).exists
  obtain ⟨n,x,y⟩ := (a.and_eventually b).exists
  exact y.not_ge x

#print axioms relative_means
#print axioms silent
#print axioms gap_of_spatial
end Arm
end ObliqueWilson.Time.Shear.Ward
