import RadiusThin

/-! Normalize separately measured rows at their common anchor.
Terms beyond the measured prefix have zero coefficient in
the polynomial that reaches the desired long lag. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Drift

open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery Shear.Ward.Arm Shear.Ward.Arm.Distant
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α) (L : Mesh) (X : Block L)


variable {a b : ℕ → ℕ} {v : ℝ} {j k : ℕ}
variable {l : ℕ → ℕ}

theorem start (n : ℕ) : row L X l n 0 = lag L X n 1 := by
  simp only [row,Moments.row,lag,mul_zero,zero_mul,add_zero,two_mul,one_mul]

theorem normalize (live : 0 < (p.u 1).V) (g : Match p L X j k l) :
    (∀ᶠ n in atTop, 0 < lag L X n 1) ∧
    ∀ i, i ≤ count j k → Tendsto (fun n => Recovery.scale p L X n * row L X l n i)
      atTop (𝓝 (Recovery.data (still p) origin j i)) := by
  obtain ⟨w,nn,m⟩ := g
  have a := m 0 (Nat.zero_le _)
  simp only [start,time,Nat.cast_zero,zero_mul,add_zero] at a
  have b := a.eventually (lt_mem_nhds live)
  have pos : ∀ᶠ n in atTop, 0 < lag L X n 1 := b.mono fun n h => pos_of_mul_pos_right h (nn n)
  refine ⟨pos,?_⟩
  intro i hi
  have z := (((m i hi).div a live.ne').const_mul (p.u 1).V)
  rw [mul_div_cancel₀ _ live.ne'] at z
  rw [Recovery.data,point_value p (by unfold time tick R; positivity)]
  apply z.congr'
  filter_upwards [b,pos] with n hn pn
  have := pos_of_mul_pos_left hn pn.le
  dsimp [Recovery.scale]
  field_simp

theorem degree : (Recovery.short j k).natDegree ≤ count j k := by
  rw [Recovery.short,Polynomial.natDegree_pow]
  apply (Nat.mul_le_mul_left _ (deg (2*j))).trans
  rw [mul_comm 2 j,pow_mul,count]
  exact le_of_eq (by ring)

theorem limits (live : 0 < (p.u 1).V) (g : Match p L X j k l) (hk : 1 ≤ k) :
    let D := Recovery.data (still p) origin j
    Tendsto (fun n => Recovery.scale p L X n * Recovery.second (row L X l n))
      atTop (𝓝 (Recovery.second D)) ∧
    Tendsto (fun n => Recovery.scale p L X n * Recovery.estimate j k (row L X l n))
      atTop (𝓝 (Recovery.estimate j k D)) := by
  have h := (normalize p L X live g).2
  have t : 2 ≤ count j k := by
    exact (show 2 ≤ 2*k by omega).trans (Nat.le_mul_of_pos_right _ (by positivity))
  constructor
  · refine (((h 2 t).sub ((h 1 (by omega)).const_mul 2)).add
      (h 0 (Nat.zero_le _))).congr' ?_
    exact .of_forall fun n => by dsimp [Recovery.second]; ring
  simp only [Recovery.estimate,mul_sum]
  refine tendsto_finsetSum _ fun i _ => ?_
  by_cases hi : i ≤ count j k
  · refine ((h i hi).const_mul _).congr' ?_
    exact .of_forall fun n => by dsimp; ring
  simp only [Polynomial.coeff_eq_zero_of_natDegree_lt (degree.trans_lt (not_le.mp hi)),zero_mul,
    mul_zero]
  exact tendsto_const_nhds

#print axioms start
#print axioms normalize
#print axioms degree
#print axioms limits
end Drift
end ObliqueWilson.Time.Staple.Radius
