import Thermal.RelativeSquare
import Thermal.CubeMoment

namespace GapChain.Thermal
open Wilson Wilson.Assembly Module.End Kernel MeasureTheory
open scoped InnerProductSpace
noncomputable section

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

theorem relative_slots {T : H →L[ℂ] H} (hk : IsCompactOperator T) (hp : T.IsPositive)
    {D : ℝ} (hd : HSNormLE T D) {r : ℝ} (hr₀ : 0 ≤ r)
    (hs : D^2 ≤ (1+(36/35)*r^2) * ‖T‖^2)
    {t : PositiveSlot T} (ht : t.1.val = ‖T‖)
    (hu : ∀ i : PositiveSlot T, i ≠ t → i.1.val ≤ r * ‖T‖)
    (hm : Summable (fun i : PositiveSlot T => i.1.val ^ 3)) :
    (∑' i : PositiveSlot T, i.1.val ^ 3) ≤ ‖T‖^3 * (1+(36/35)*r^3) := by
  classical
  apply hm.tsum_le_of_sum_le
  intro s
  let a := insert t s
  have ha : t ∈ a := Finset.mem_insert_self t s
  have hh := square_slots hk hp hd a
  rw [← Finset.sum_erase_add _ _ ha,ht] at hh
  have he : (∑ i ∈ a.erase t, i.1.val^2) ≤ (36/35)*r^2*‖T‖^2 := by linarith
  have hf : (∑ i ∈ a.erase t, i.1.val^3) ≤ r * ‖T‖ * ((36/35)*r^2*‖T‖^2) := by
    refine le_trans ?_ (mul_le_mul_of_nonneg_left he (by positivity))
    rw [Finset.mul_sum]
    refine Finset.sum_le_sum fun i hi => ?_
    rw [pow_succ']
    exact mul_le_mul_of_nonneg_right (hu i (Finset.mem_erase.mp hi).1) (sq_nonneg _)
  refine (Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_insert t s)
    (fun i _ _ => pow_nonneg i.1.property.le 3)).trans ?_
  change (∑ i ∈ a, i.1.val^3) ≤ _
  rw [← Finset.sum_erase_add _ _ ha,ht]
  linarith

theorem relative_trace {β : ℝ} (hβ : 0 < β) {R : Box} (hR : R.Valid)
    {c r : ℝ} (hr₀ : 0 ≤ r) (hr : r ≤ 1/6) (hc : 0 ≤ c) (h : ∀ u v,
      |transferKernel β R (u,v) - c * halfWeight β R u * halfWeight β R v| ≤
        r * transferKernel β R (u,v)) :
    ((torusData β hβ).spectrum R).thermal 3 ≤ (36/35)*r^3 := by
  have hp : MemLp (halfWeight β R) 2 (sliceHaar R) :=
    (halfWeight β R).continuous.memLp_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have hk := transferKernel_memLp β R
  obtain ⟨Q,hQ⟩ := hyperplane hp hk (fun z => (transferKernel_pos β R z).le)
    hr₀ h (transfer β R) (transfer_apply β R)
  rw [torusData_spectrum β hβ R hR]
  let B := (transfer_boxSpectrum β hβ R hR).choose
  obtain ⟨ht,⟨t,he,_⟩,hz⟩ := (transfer_boxSpectrum β hβ R hR).choose_spec
  have hT := transfer_compact β R
  have hs := transfer_positive hβ.le R
  have hu := relative_slots hT hs (operator_hs hk) hr₀ (relative_square hp hk hr₀ hr hc h) he
    (fun _ hi => slot_bound hT hs hr₀ (by linarith) hQ he hi)
    (Trace.summable_pow hβ.le R (by decide : 2 ≤ 3))
  rw [← hz 3 le_rfl] at hu
  have hh : B.top ^ 3 * (1 + B.thermal 3) ≤ B.top ^ 3 * (1 + (36/35)*r^3) :=
    hu.trans_eq (congrArg (fun x : ℝ => x^3 * (1+(36/35)*r^3)) ht.symm)
  exact le_of_add_le_add_left (le_of_mul_le_mul_left hh (pow_pos B.top_pos 3))

#print axioms relative_slots
#print axioms relative_trace
end
end GapChain.Thermal
