import Thermal.RoomAffinity
import Thermal.MarkedSlice

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
open Kernel Wilson.Periodic Wilson.Assembly ShortSteps
variable {R : Box} {β : ℝ} {t : ℕ} {k : PairFn (Slice R)}

theorem room_marginal_bound (hk : StrictAmp k) (hs : reverseEnds k = k) (x : Slice R) :
    (∫ z, k (x,z) * marginal k z ∂sliceHaar R) ≤ marginal k x * Real.sqrt (costMass k) := by
  have hq : StrictAmp (firstWeight (marginal k)) := fun z => marginal_pos hk z.1
  have he : marginal (firstWeight (marginal k)) x = Real.sqrt (costMass k) := by
    apply (sq_eq_sq₀ (marginal_pos hq x).le (Real.sqrt_nonneg _)).mp
    rw [marginal_square,Real.sq_sqrt (cost_pos hk).le,← marginal_norm,trial_norm]
    rfl
  have h := convolve_bound hk hq x x
  rw [hs,he] at h
  exact h

theorem room_fold_row (hk : StrictAmp k) (hs : reverseEnds k = k) (x : Slice R) :
    (∫ y, convolve k k (x,y) * marginal k y ∂sliceHaar R) ≤
      (∫ z, k (x,z) * (marginal k z * Real.sqrt (costMass k)) ∂sliceHaar R) := by
  let F (z y : Slice R) := k (x,z) * k (z,y) * marginal k y
  have hf : Integrable (Function.uncurry F) (boundaryLaw R) :=
    ribbon_int (by unfold Function.uncurry F; fun_prop)
  have he (y : Slice R) : convolve k k (x,y) * marginal k y = ∫ z, F z y ∂sliceHaar R :=
    (integral_mul_const _ _).symm
  simp_rw [he]
  rw [← integral_integral_swap hf]
  refine integral_mono hf.integral_prod_left (ribbon_int (by fun_prop)) fun z => ?_
  simp only [F,mul_assoc,integral_const_mul]
  exact mul_le_mul_of_nonneg_left (room_marginal_bound hk hs _) (hk _).le

theorem room_fold (hk : StrictAmp k) (hs : reverseEnds k = k)
    (hp : StrictAmp (convolve k k)) :
    costMass (convolve k k) ≤ costMass k *
      pairingMass k (lastWeight (marginal k)) (firstWeight (pinRoot k)) := by
  let M := marginal k
  let q := convolve k k
  have hl : costMass q ≤ ∫ z, q z * M z.2 * M z.1 ∂boundaryLaw R := by
    apply integral_mono (ribbon_int (by fun_prop)) (ribbon_int (by fun_prop))
    rintro ⟨x,y⟩
    have h := convolve_bound hk hk x y
    rw [hs] at h
    dsimp only
    rw [sq]
    exact (mul_le_mul_of_nonneg_left h (hp (x,y)).le).trans_eq (by unfold M q; ring)
  apply hl.trans
  have hr : ∀ z : Slice R × Slice R,
      costMass k * (k z * (firstWeight (pinRoot k) z * lastWeight (marginal k) z)) =
        k z * (M z.2 * Real.sqrt (costMass k)) * M z.1 := by
    intro z
    change costMass k * (k z * ((Real.sqrt (costMass k))⁻¹ * M z.1 * M z.2)) = _
    have hc := Real.sqrt_pos.mpr (cost_pos hk)
    field_simp
    rw [Real.sq_sqrt (cost_pos hk).le]
    ring
  rw [pairingMass,← integral_const_mul]
  simp_rw [hr]
  have hi : Integrable (fun z => q z * M z.2 * M z.1) (boundaryLaw R) :=
    ribbon_int (by fun_prop)
  have hj : Integrable (fun z => k z * (M z.2 * Real.sqrt (costMass k)) * M z.1)
      (boundaryLaw R) := ribbon_int (by fun_prop)
  rw [integral_prod _ hi,integral_prod _ hj]
  refine integral_mono hi.integral_prod_left hj.integral_prod_left fun x => ?_
  dsimp only
  rw [integral_mul_const,integral_mul_const]
  exact mul_le_mul_of_nonneg_right (room_fold_row hk hs x) (marginal_pos hk _).le

#print axioms room_marginal_bound
#print axioms room_fold_row
#print axioms room_fold
end
end GapChain.Thermal
