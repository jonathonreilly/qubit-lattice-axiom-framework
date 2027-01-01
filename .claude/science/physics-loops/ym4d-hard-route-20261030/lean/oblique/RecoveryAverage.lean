import RecoveryLinear
import RecoveryPairs

/-! The same refinement for a whole finite list. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial
namespace Recovery

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
variable (L : Mesh) (X : Block L)

def sumDiff (N n : ℕ) := ∑ j ∈ range N, difference L X j 1 n

def Cheap : Prop := ∀ ε : ℝ, 0 < ε → ∃ᶠ N : ℕ in atTop, ∃ᶠ n in atTop,
  sumDiff L X N n ≤ N * ε * lag L X n 1

theorem telescope (N n : ℕ) :
    4 * sumDiff L X N n + R N^8 * lag L X n (2^N) =
      lag L X n 1 + 3 * ∑ j ∈ range N, R j^8 * lag L X n (2^j) := by
  induction N with
  | zero => simp [sumDiff,R]
  | succ N ih =>
    unfold sumDiff at ih ⊢
    rw [sum_range_succ,sum_range_succ,difference,R_succ N,show R 1 = 2 by norm_num [R]]
    linarith only [ih]

variable (g : Tables p L X) (ok : Aligned L) (rev : Symmetric L X)

include g ok rev
theorem cost_limit (live : 0 < (p.u 1).V) (N : ℕ) :
    Tendsto (fun n => scale p L X n * sumDiff L X N n) atTop (𝓝 (total p N)) := by
  simp only [sumDiff,total,mul_sum]
  refine tendsto_finsetSum _ (fun j _ => ?_)
  have a := ((dyadic p L X g ok rev live j).sub
    ((dyadic p L X g ok rev live (j+1)).const_mul (R 1 ^ 6))).const_mul (R j ^ 8)
  rw [show fall p j 1 = R j^8 * ((p.u (R j)).V - R 1^6 * (p.u (R (j+1))).V) by
    unfold fall scaled
    rw [R_succ,show R 1 = 2 by norm_num [R]]
    ring]
  exact a.congr' (.of_forall fun n => by dsimp [difference]; ring)

theorem pay_list (N : ℕ) {c : ℝ} (h : ∃ᶠ n in atTop, sumDiff L X N n ≤ c * lag L X n 1) :
    total p N ≤ c * (p.u 1).V := by
  rcases (p.u 1).bounds.1.eq_or_lt with w|live
  · rw [← w,mul_zero]
    refine sum_nonpos fun j _ => ?_
    have a := sixth p one_pos (show 1 ≤ R j from one_le_pow₀ (by norm_num))
    rw [← w,one_pow,one_mul] at a
    have k : 0 ≤ scaled p (R (j+1)) :=
      mul_nonneg (pow_nonneg (R_pos _).le _) (p.u _).bounds.1
    exact mul_nonpos_of_nonneg_of_nonpos (sq_nonneg _) (sub_nonpos.mpr (a.trans k))
  have a := (normalize (still p) origin L X (point_grids p L X g)
    (by rwa [point_value p one_pos])).1
  apply le_of_tendsto_of_tendsto_of_frequently (cost_limit p L X g ok rev live N)
    tendsto_const_nhds
  refine (h.and_eventually a).mono ?_
  rintro n ⟨u,v⟩
  apply (mul_le_mul_of_nonneg_left u (div_pos live v).le).trans
  exact le_of_eq (by field_simp)

#print axioms telescope
#print axioms cost_limit
#print axioms pay_list
end Recovery
end ObliqueWilson.Time.Shear.Probe.LocalTime
