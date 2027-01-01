import ArmOnePacket

/-! An upper comparison error no larger than the normalized
reading can always be achieved under full table matching and a
positive signal. No choice of normalization remains. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
namespace Arm

open Smear Probe Probe.LocalTime StressCharge Filter Topology
open Probe.LocalTime.Recovery
namespace Distant.Single.Packet
open Real Polynomial
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)


open Wave Response Columns Information
attribute [local instance] Response.countable Response.prob

variable {L : Mesh} {X : Block L} (tables : Tables p L X) (live : 0 < (p.u 1).V)

theorem allowance {z Z : ℝ} (a : 0 < z) (b : z < Z) {y : ℕ → ℝ}
    (t : Tendsto y atTop (𝓝 z)) :
    ∀ᶠ n in atTop, ∃ ε : ℝ, 0 < ε ∧ ε ≤ y n ∧ z ≤ y n + ε ∧ y n + ε ≤ Z := by
  let ε := min (z/2) ((Z-z)/2)
  have e : 0 < ε := lt_min (half_pos a) (half_pos (sub_pos.mpr b))
  have h : z+ε < Z := by linarith only [show ε ≤ (Z-z)/2 from min_le_right _ _,b]
  filter_upwards [t.eventually (lt_mem_nhds (half_lt_self a)),
    (t.add_const ε).eventually (lt_mem_nhds (show z < z+ε by linarith only [e])),
    (t.add_const ε).eventually (gt_mem_nhds h)] with n r u v
  exact ⟨ε,e,(min_le_left _ _).trans r.le,u.le,v.le⟩

include live in
theorem pos {j i : ℕ} (h : 2*extra i ≤ 2^j) : 0 < value p j (extra i) := by
  have nz : p.law.μ ≠ 0 := by
    intro z
    rw [p.heat _ one_pos,CurlRay.heat,z,integral_zero_measure] at live
    exact live.false
  have u := M_pos (atZero p) nz (R_pos i)
  rw [zero_value _ (R_pos i)] at u
  have a := (bounds p h).1
  rw [offset] at a
  exact u.trans_le a

include tables live in
theorem fit {P r i s : ℕ} {B C U Z : ℝ} (h : Pass P B C r i s U Z)
    (a : (p.u 1).V ≤ U) (b : (p.u (R i)).V < Z) : Check p L X P B C s := by
  obtain ⟨v,g⟩ := Recovery.normalize (still p) origin L X (point_grids p L X tables)
    (by rwa [point_value p one_pos])
  obtain ⟨j,⟨u,d⟩,m⟩ := ((window p b).and g).exists
  have t := limit p (k:=extra i) m
  unfold Recovery.weight at t
  rw [point_value p one_pos] at t
  obtain ⟨n,⟨ε,e,w,l,y⟩,f,z⟩ := ((allowance (pos p live u) d t).and
    ((LocalTime.fits L X j).and v)).exists
  have r₀ : Room L X n j := f
  obtain ⟨v,c,r₁⟩ := (best L X r₀ (extra i)).mp le_rfl
  have q := mul_le_mul_of_nonneg_left r₁ (show 0 ≤ Recovery.scale p L X n from (div_pos live z).le)
  exact ⟨i,r,j,n,r₀,ε,v,u,live,z,e,w,l,c,reduce h a ((add_le_add_left q ε).trans y)⟩

#print axioms allowance
#print axioms pos
#print axioms fit
end Distant.Single.Packet
end Arm
end ObliqueWilson.Time.Shear.Ward
