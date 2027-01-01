import RecoveryIntegral

/-! Choose the exterior moment price first, then a fixed grid.
This order avoids any dependence of the matching limit on the
size of the coefficients in the approximation polynomial. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial
namespace Recovery
variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α} (K : Momentum p) (P : Shape)

theorem vanishes (p : FaceRay.Data α) (k : ℕ) (J : ℝ) :
    Tendsto (fun j => cost j k J * remainder p j) atTop (𝓝 0) := by
  have u : Tendsto R atTop atTop := tendsto_pow_atTop_atTop_of_one_lt (by norm_num)
  have v : Tendsto (fun j => (8*J*k*(p.u (1/2)).V) / R j) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop u
  apply v.congr'
  refine .of_forall fun j => ?_
  have h := R_pos j
  unfold cost remainder tick
  field_simp
  ring

theorem allowance (p : FaceRay.Data α) (k : ℕ) (B : ℝ) {ε : ℝ} (he : 0 < ε) :
    ∃ J : ℝ, 1 ≤ J ∧ ∀ᶠ j in atTop, k ≤ 2^j ∧
      cost j k J * remainder p j + B/J + cost j k 1 * remainder p j < ε := by
  have z : Tendsto (fun J : ℝ => B/J) atTop (𝓝 0) := tendsto_const_nhds.div_atTop tendsto_id
  obtain ⟨J,small,le⟩ := ((z.eventually (gt_mem_nhds he)).and (eventually_ge_atTop 1)).exists
  have g := ((vanishes p k J).add_const (B/J)).add (vanishes p k 1)
  rw [zero_add,add_zero] at g
  have u : Tendsto (fun j : ℕ => (2:ℕ)^j) atTop atTop :=
    tendsto_pow_atTop_atTop_of_one_lt (by decide)
  exact ⟨J,le,(u.eventually_ge_atTop k).and (g.eventually (gt_mem_nhds small))⟩

theorem limit_table {j : ℕ} (k : ℕ) {s : ℕ → ℝ} {f : ℕ → ℕ → ℝ}
    (g : ∀ i, i ≤ 2*width j →
      Tendsto (fun n => s n * f n i) atTop (𝓝 (data K P j i))) :
    Tendsto (fun n => s n * second (f n)) atTop (𝓝 (second (data K P j))) ∧
    Tendsto (fun n => s n * estimate j k (f n)) atTop (𝓝 (estimate j k (data K P j))) := by
  have h : 1 ≤ width j := by unfold width; exact one_le_pow₀ (one_le_pow₀ (by decide))
  constructor
  · refine (((g 2 (by omega)).sub ((g 1 (by omega)).const_mul 2)).add
      (g 0 (by omega))).congr' ?_
    exact .of_forall fun n => by dsimp [second]; ring
  simp only [estimate,mul_sum]
  refine tendsto_finsetSum _ fun i hi => ?_
  refine ((g i (Nat.le_of_lt_succ (mem_range.mp hi))).const_mul _).congr' ?_
  exact .of_forall fun n => by dsimp; ring

#print axioms allowance
#print axioms limit_table
end Recovery
end ObliqueWilson.Time.Shear.Probe.LocalTime
