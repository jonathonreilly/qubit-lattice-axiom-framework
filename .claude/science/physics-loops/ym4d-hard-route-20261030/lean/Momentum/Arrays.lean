import Normal
import Limit

/-! An entire family of vectors survives the cutoff at any sufficiently
large fixed N. All bounds are simultaneous over the components of one
canonical decomposition and all finite coefficient families. -/

open Filter MeasureTheory
open scoped Topology InnerProductSpace NNReal
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation

namespace Momentum
noncomputable section

variable {σ : TupleFunctional} {hp : IsPosSemidef (reflectionForm σ)}
    {C : SystemsWithFiveBounds.LimitConstants}

def translatesAt (σ : TupleFunctional) (hp : IsPosSemidef (reflectionForm σ))
    (X : Upper) (i : ℤ) := shift σ hp i (localState σ hp X)

def Arrays (σ : TupleFunctional) (hp : IsPosSemidef (reflectionForm σ))
    (N : ℕ) (X : Upper) (δ K : ℝ) : Prop :=
  ∀ s c,
    let v := stride N (translatesAt σ hp X) s c
    let w := cut (screen σ hp N) v
    ‖v‖^2 ≤ K * energy s c ∧
    ‖v - w‖^2 ≤ 4 * (K / N) * energy s c ∧
    δ * energy s c ≤ ‖w‖^2 ∧
    w ∈ band (screen σ hp N) ∧
    ∀ t : ℝ≥0, ‖timeShift σ hp t w‖ ≤ Real.exp (-rate N * (t:ℝ)) * ‖w‖

theorem origin (hr : HasReconstruction σ hp) (X : Upper) :
    correlation σ X 0 0 = ‖localState σ hp X‖^2 := by
  rw [read_correlation hr,show axis 0 = 0 by ext i;fin_cases i <;> simp [axis],
    hr.2.2.1.2.2.2.1.map_zero,one_apply_eq_self,Nat.cast_zero,(dynamics hr).zero]
  exact inner_self_eq_norm_sq (𝕜 := ℂ) _

theorem shift_sum (hr : HasReconstruction σ hp) (X : Upper) (i j : ℤ) :
    shift σ hp j (translatesAt σ hp X i) = translatesAt σ hp X (i+j) := by
  have he : axis (j:ℝ) + axis (i:ℝ) = axis ((i+j:ℤ):ℝ) := by
    ext k
    fin_cases k <;> simp [axis,add_comm]
  unfold translatesAt shift
  rw [← mul_apply_eq_comp,← hr.2.2.1.2.2.2.1.map_add,he]

theorem means_error (hr : HasReconstruction σ hp) (X : Upper) {K : ℝ}
    (hu : ∀ s c, ‖combo (translatesAt σ hp X) s c‖^2 ≤ K * energy s c)
    {N : ℕ} (hn : 0 < N) (s : Finset ℤ) (c : ℤ → ℂ) :
    let v := stride N (translatesAt σ hp X) s c
    ‖v - cut (screen σ hp N) v‖^2 ≤ 4 * (K / N) * energy s c := by
  apply array_error (U := shift σ hp) (V := back σ hp) _ _ (shift_sum hr X) hu hn s c
  · intro i x y
    have h := shift_pair hr (axis i) 0 x y
    rw [hr.2.2.1.2.2.2.1.map_zero,one_apply_eq_self,zero_sub] at h
    exact h
  · intro i j
    show spaceShift σ hp (axis i) * spaceShift σ hp (-axis j) =
      spaceShift σ hp (-axis j) * spaceShift σ hp (axis i)
    rw [← hr.2.2.1.2.2.2.1.map_add,← hr.2.2.1.2.2.2.1.map_add,add_comm]

theorem phase_arrays (hr : HasReconstruction σ hp) (h : ConeLaw σ hp)
    (hc : SystemsWithFiveBounds.InverseSquareClustering C σ)
    {X : Upper} {δ D : ℝ} (hδ : 0 < δ)
    (hl : 4 * δ ≤ correlation σ X 0 0) (hu : correlation σ X 0 0 ≤ D)
    {N : ℕ} (hn : 0 < N) (h₁ : envelope C X D * ((N:ℝ)^2)⁻¹ * cost ≤ δ)
    (h₂ : 4 * (size C X D / N) ≤ δ / 2) :
    Arrays σ hp N X (δ / 2) (size C X D) := by
  rw [origin hr] at hl hu
  let y := translatesAt σ hp X
  let d := ‖localState σ hp X‖^2
  let b := envelope C X D
  have hb : 0 ≤ b := envelope_pos C X ((sq_nonneg _).trans hu)
  have hd (i) : ‖y i‖^2 = d := by
    unfold y translatesAt shift d
    rw [shift_norm hr]
  have hm (i j) (hij : i ≠ j) : ‖⟪y i,y j⟫_ℂ‖ ≤ b * weight (j-i) := by
    have hf : Spaced (fun i : ℤ => axis i) 1 := by simpa [axis] using along 1 zero_lt_one
    apply (decay_line hr hc X hf hij).trans
    exact mul_le_mul_of_nonneg_right (add_le_add le_rfl
      (mul_le_mul_of_nonneg_left hu (sq_nonneg _))) (weight_nonneg _)
  have hupper (s c) : ‖combo y s c‖^2 ≤ size C X D * energy s c := by
    have hh := (abs_le.mp (gram y hb hd hm s c)).2
    have he : 0 ≤ energy s c := Finset.sum_nonneg fun _ _ => sq_nonneg _
    change ‖combo y s c‖^2 ≤ (D + b * cost) * _
    have hu' : d ≤ D := hu
    linarith only [hh,mul_le_mul_of_nonneg_right hu' he]
  intro s c v w
  have he : 0 ≤ energy s c := Finset.sum_nonneg fun _ _ => sq_nonneg _
  have her := means_error hr X hupper hn s c
  have hm' : w ∈ band (screen σ hp N) := cut_mem _ _
  refine ⟨?_,her,?_,hm',decay hr h hn hm'⟩
  · have hmN (i j : ℤ) (hij : i ≠ j) : ‖⟪y (i*N),y (j*N)⟫_ℂ‖ ≤ b * weight (j-i) := by
      have hn' : (N:ℤ) ≠ 0 := by exact_mod_cast hn.ne'
      apply (hm _ _ (fun heq => hij (mul_right_cancel₀ hn' heq))).trans
      apply mul_le_mul_of_nonneg_left _ hb
      rw [← sub_mul,weight,weight,Int.cast_mul,Int.cast_natCast,mul_pow,mul_inv]
      apply mul_le_of_le_one_right (by positivity)
      have hn₁ : (1:ℝ) ≤ N := by exact_mod_cast hn
      rw [inv_eq_one_div,div_le_iff₀ (by positivity),one_mul]
      exact one_le_pow₀ hn₁
    have hstr := gram (fun i : ℤ => y (i*N)) hb (fun _ => hd _) hmN s c
    have hh : d ≤ D := hu
    change ‖combo (fun i : ℤ => y (i*N)) s c‖^2 ≤ (D + b * cost) * _
    linarith only [(abs_le.mp hstr).2,mul_le_mul_of_nonneg_right hh he]
  · rw [div_mul_eq_mul_div]
    apply cut_lower (v := v)
    · apply le_trans _ (stride_gram y hb hd hm hn s c)
      rw [← mul_assoc]
      apply mul_le_mul_of_nonneg_right _ he
      unfold d b
      linarith only [hl,h₁,hδ]
    · apply her.trans
      rw [← div_mul_eq_mul_div]
      exact mul_le_mul_of_nonneg_right h₂ he

#print axioms origin
#print axioms shift_sum
#print axioms means_error
#print axioms phase_arrays
end
end Momentum
