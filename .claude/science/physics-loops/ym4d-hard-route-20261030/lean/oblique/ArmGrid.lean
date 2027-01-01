import ArmLimit

/-! Short tables of ordinary spatial score correlations suffice
for the clover matching hypothesis, on the same enlarged tori. -/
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

def PlaneTables : Prop :=
  ∀ᶠ j in atTop, ∀ i, i ≤ 2 * Probe.LocalTime.width j →
    Tendsto (fun n => planeValue L q n (Probe.LocalTime.dist L n j i / 2))
      atTop (𝓝 (p.u (Probe.LocalTime.time j i)).V)

theorem inside_grid (j i : ℕ) (hi : i ≤ 2 * Probe.LocalTime.width j) :
    Interior L (fun n => Probe.LocalTime.dist L n j i / 2) := by
  have e : Probe.LocalTime.time j i < R 2 := by
    have b : 1/R j ≤ 1 := (div_le_iff₀ (R_pos j)).mpr
      (by rw [one_mul]; exact one_le_pow₀ (by norm_num))
    rw [show R 2 = 4 by norm_num [R]]
    exact (Probe.LocalTime.span j i hi).2.trans_lt (by linarith)
  filter_upwards [room_all L 2,(placed L j i).eventually_lt (physical L 2) e] with n u t
  have v : Probe.LocalTime.dist L n j i < 2 * height L n 2 :=
    by exact_mod_cast lt_of_mul_lt_mul_left t (L.pos n).le
  have a := u.2 2 le_rfl
  have b := u.1
  unfold Probe.LocalTime.dist at *
  omega

theorem table_value (n j i : ℕ) (a : Probe.LocalTime.aligned L n j) :
    table L (Circle.localBlock L) n j i =
      shearValue L n (Probe.LocalTime.dist L n j i / 2) := by
  let f := clover (side L n)
  let Y := (L.Z n * L.β n) • Columns.expand (fun x => if x = 0 then 1 else 0) f
  let r := Probe.LocalTime.dist L n j i
  have v : 2 * (r/2) = r := by
    obtain ⟨l,_,e⟩ := a
    unfold r Probe.LocalTime.dist
    rw [e,← mul_assoc,mul_comm i 2,mul_assoc,← mul_add]
    omega
  change Probe.pair (L.β n) (fun _ : Fin 1 => Y) (fun _ : Fin 1 => Y) r = _
  rw [Probe.pair,Fin.sum_univ_one,Fin.sum_univ_one]
  simp only [Fin.val_zero,add_zero]
  change V (L.β n) Y r = L.Z n ^ 2 * V (L.β n) (stress (L.β n) (side L n)) (2*(r/2))
  rw [v,← rescale]
  unfold Y
  rw [at_origin,mul_smul]
  rfl

variable (timing : Probe.LocalTime.Aligned L) (u : PlaneTables L q p)
include w bp timing u in
theorem from_plane : Tables p L (Circle.localBlock L) := by
  filter_upwards [timing,u] with j a h
  refine ⟨fun _ => 1,fun _ => zero_le_one,fun i hi => ?_⟩
  apply ((limits L q w bp (inside_grid L j i hi) _).mpr (h i hi)).congr'
  filter_upwards [a] with n hn
  rw [one_mul,table_value L n j i hn]

include u in
theorem origin_limit :
    Tendsto (fun n => L.Z n ^ 2 * spatialLag L n (2*q n+3) 0) atTop (𝓝 (p.u 1).V) := by
  obtain ⟨j,h⟩ := u.exists
  have k := h 0 (Nat.zero_le _)
  simpa only [Probe.LocalTime.time,Nat.cast_zero,zero_mul,add_zero,Probe.LocalTime.dist,
    Nat.mul_div_cancel_left _ (by decide : 0 < 2),planeValue,spatialLag,Probe.height,
    pow_zero,one_mul] using k

#print axioms inside_grid
#print axioms table_value
#print axioms from_plane
#print axioms origin_limit
end Arm
end ObliqueWilson.Time.Shear.Ward
