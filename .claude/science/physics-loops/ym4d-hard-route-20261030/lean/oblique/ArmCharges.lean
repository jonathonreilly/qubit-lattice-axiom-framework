import ArmVariance
import ArmSpectral

/-! A sufficient test containing only conditional second moments
of the corrected link scores. Dropping the negative term of the
signed test loses cancellation. -/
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
variable (q : ℕ → ℕ)

/-- The same patch is used at every distance. The two extra
planes change with the distance. -/
def Charge (n j : ℕ) (c : ℝ) : Prop :=
  ∃ A : Slab (side L n), A.a = 5 ∧ A.opposed ∧
    ∀ (k : Fin 3) (i : Fin 4), i = 1 ∨ i = 3 →
      gain (L.β n) A (height L n j) (2*q n+3) (atPatch (L.β n) k i (side L n)) ≤ c

def GainMean : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ᶠ m : ℕ in atTop, ∃ᶠ n : ℕ in atTop,
    ∃ c : ℕ → ℝ, (∀ j < m, Charge L q n j (c j)) ∧
      L.Z n ^ 2 * (∑ j ∈ range m, R j^8 * c j) ≤ m * ε

theorem bill {n m : ℕ} (h : 4 ≤ step L n ∧ ∀ j ≤ m, 4 * height L n j ≤ L.B n + 1)
    {c : ℕ → ℝ} (k : ∀ j < m, Charge L q n j (c j)) :
    signed (spatialLag L n (2*q n+3)) m ≤ 9 * ∑ j ∈ range m, R j^8 * c j := by
  have a (j) : 4 ≤ height L n j := h.1.trans (Nat.le_mul_of_pos_left _ (by positivity))
  rw [signed,mul_sum]
  apply sum_le_sum
  intro j hj
  have v := mem_range.mp hj
  obtain ⟨A,l,op,b⟩ := k j v
  have r := h.2 j v.le
  have d := a j
  have p := variance_bound (L.β n) (B:=L.B n+1) rfl d (by omega) A l op
    (2*q n+3) (L.bp n) b
  have t := (positive_pair (L.β n) (N:=side L n) (B:=L.B n+1) rfl
    (a (j+1)) (h.2 _ v) (2*q n+3)).2
  unfold spatialLag
  rw [mul_left_comm (9:ℝ)]
  exact mul_le_mul_of_nonneg_left (by linarith only [p,t]) (by positivity)

open Topology
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (u : PlaneTables L q p)

include u in
theorem from_gain (h : GainMean L q) (live : 0 < (p.u 1).V) : SpatialMean L q := by
  intro ε ep
  have a : ∀ᶠ n in atTop, (p.u 1).V / 2 <
      L.Z n ^ 2 * spatialLag L n (2*q n+3) 0 :=
    (origin_limit L q p u).eventually (lt_mem_nhds (by linarith only [live]))
  refine (h (ε * (p.u 1).V / 18) (by positivity)).mono ?_
  intro m hm
  refine (hm.and_eventually ((room_all L m).and a)).mono ?_
  rintro n ⟨⟨c,k,b⟩,r,t⟩
  have z : 0 < L.Z n ^ 2 := lt_of_le_of_ne (sq_nonneg _) (by
    intro e
    rw [← e,zero_mul] at t
    linarith only [live,t])
  apply le_of_mul_le_mul_left _ z
  have d := mul_le_mul_of_nonneg_left t.le (mul_nonneg (Nat.cast_nonneg m) ep.le)
  linarith only [mul_le_mul_of_nonneg_left (bill L q r k) z.le,b,d]

#print axioms Charge
#print axioms GainMean
#print axioms bill
#print axioms from_gain
end Arm
end ObliqueWilson.Time.Shear.Ward
