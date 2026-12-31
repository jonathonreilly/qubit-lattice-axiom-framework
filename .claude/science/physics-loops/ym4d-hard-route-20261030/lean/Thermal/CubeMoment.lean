import Thermal.Square
import Thermal.GaugeMean

/-! From a single comparison of kernels to a small trace at time three.
The square sum estimate includes the leading slot exactly once. -/

namespace GapChain.Thermal
open Wilson Wilson.Assembly Module.End Kernel MeasureTheory
open scoped InnerProductSpace
noncomputable section

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

theorem square_slots {T : H →L[ℂ] H} (hk : IsCompactOperator T) (hp : T.IsPositive)
    {D : ℝ} (hd : HSNormLE T D) (s : Finset (PositiveSlot T)) :
    ∑ i ∈ s, i.1.val ^ 2 ≤ D ^ 2 := by
  let z (r : {r : ℝ // 0 < r}) : ℂ := r.val
  have hz (r) : z r ≠ 0 := by
    change (r.val : ℂ) ≠ 0
    exact_mod_cast r.property.ne'
  let basis (r) := (nonzero_eigenblock_basis T hk (z r) (hz r)).choose
  let v (j : PositiveSlot T) : H := basis j.1 j.2
  have inj : Function.Injective z := fun _ _ h => Subtype.ext (Complex.ofReal_injective h)
  have on : Orthonormal ℂ v :=
    (hp.isSymmetric.orthogonalFamily_eigenspaces.comp inj).orthonormal_sigma_orthonormal
      (fun r => (basis r).orthonormal)
  have mass (i : PositiveSlot T) : ‖T (v i)‖ = i.1.val := by
    have he : T (v i) = z i.1 • v i := mem_eigenspace_iff.mp (basis i.1 i.2).property
    rw [he,norm_smul,on.1 i,mul_one]
    simp [z,Real.norm_eq_abs,i.1.property.le]
  let e : Fin s.card ≃ s := s.equivFin.symm
  let f : Fin s.card → PositiveSlot T := fun i => (e i).val
  have hh := hd _ (v ∘ f) (on.comp f (Subtype.val_injective.comp e.injective))
  calc
    ∑ i ∈ s, i.1.val ^ 2 = ∑ i : s, i.val.1.val ^ 2 := by
      rw [← Finset.sum_attach, Finset.attach_eq_univ]
    _ = ∑ k : Fin s.card, (f k).1.val ^ 2 := (e.sum_comp _).symm
    _ ≤ D ^ 2 := by simpa only [Function.comp_apply,mass] using hh

theorem cube_slots {T : H →L[ℂ] H} (hk : IsCompactOperator T) (hp : T.IsPositive)
    {D : ℝ} (hd : HSNormLE T D) (hs : 35 * D^2 ≤ 36 * ‖T‖^2)
    {t : PositiveSlot T} (ht : t.1.val = ‖T‖)
    (hu : ∀ i : PositiveSlot T, i ≠ t → i.1.val ≤ 1/6 * ‖T‖)
    (hm : Summable (fun i : PositiveSlot T => i.1.val ^ 3)) :
    (∑' i : PositiveSlot T, i.1.val ^ 3) ≤ ‖T‖^3 * (1+1/210) := by
  classical
  apply hm.tsum_le_of_sum_le
  intro s
  let a := insert t s
  have ha : t ∈ a := Finset.mem_insert_self t s
  have hh := square_slots hk hp hd a
  rw [← Finset.sum_erase_add _ _ ha,ht] at hh
  have he : (∑ i ∈ a.erase t, i.1.val^2) ≤ ‖T‖^2/35 := by linarith
  have hf : (∑ i ∈ a.erase t, i.1.val^3) ≤ 1/6 * ‖T‖ * (‖T‖^2/35) := by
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

theorem close_trace {β : ℝ} (hβ : 0 < β) {R : Box} (hR : R.Valid)
    {c : ℝ} (hc : 0 ≤ c) (h : ∀ u v,
      |transferKernel β R (u,v) - c * halfWeight β R u * halfWeight β R v| ≤
        1/6 * transferKernel β R (u,v)) :
    ((torusData β hβ).spectrum R).thermal 3 ≤ 1/210 := by
  have hp : MemLp (halfWeight β R) 2 (sliceHaar R) :=
    (halfWeight β R).continuous.memLp_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have hk := transferKernel_memLp β R
  obtain ⟨Q,hQ⟩ := hyperplane hp hk (fun z => (transferKernel_pos β R z).le)
    (by norm_num : (0:ℝ) ≤ 1/6) h (transfer β R) (transfer_apply β R)
  rw [torusData_spectrum β hβ R hR]
  let B := (transfer_boxSpectrum β hβ R hR).choose
  obtain ⟨ht,⟨t,he,_⟩,hz⟩ := (transfer_boxSpectrum β hβ R hR).choose_spec
  have hT := transfer_compact β R
  have hs := transfer_positive hβ.le R
  have hu := cube_slots hT hs (operator_hs hk) (kernel_square hp hk hc h) he
    (fun _ hi => slot_bound hT hs (by norm_num) (by norm_num) hQ he hi)
    (Trace.summable_pow hβ.le R (by decide : 2 ≤ 3))
  rw [← hz 3 le_rfl] at hu
  have hh : B.top ^ 3 * (1 + B.thermal 3) ≤ B.top ^ 3 * (1 + 1/210) :=
    hu.trans_eq (congrArg (fun x : ℝ => x^3 * (1+1/210)) ht.symm)
  exact le_of_add_le_add_left (le_of_mul_le_mul_left hh (pow_pos B.top_pos 3))

#print axioms square_slots
#print axioms cube_slots
#print axioms close_trace
end
end GapChain.Thermal
