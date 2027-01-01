import Thermal.PatchJet

/-! Reducing the coupling on a patch costs at most two powers per link
against any continuous linear functional positive on Gram kernels. -/

namespace GapChain.Thermal
open Wilson Kernel
noncomputable section

variable {R : Box}

def patchKernel (s : Finset (Edge R)) (a : ℝ) : PairFn (Slice R) :=
  NormedSpace.exp (a • -patchLoss s)

theorem patch_eval (s : Finset (Edge R)) (a : ℝ) (z : Slice R × Slice R) :
    patchKernel s a z = Real.exp (-a * patchLoss s z) := by
  have h : patchKernel s a z = Real.exp ((a • -patchLoss s) z) := by
    rw [Real.exp_eq_exp_ℝ]
    exact NormedSpace.map_exp (ContinuousMap.evalAlgHom ℝ ℝ z) (continuous_eval_const _) _
  rw [h,ContinuousMap.smul_apply,ContinuousMap.neg_apply,smul_eq_mul,mul_neg,neg_mul]

theorem patch_factor (s : Finset (Edge R)) (a : ℝ) :
    patchKernel s a = Real.exp (-a * s.card) • atomWeight a (patchEntry s) := by
  ext z
  have h : atomWeight a (patchEntry s) z = Real.exp ((atomScore a (patchEntry s)) z) := by
    rw [Real.exp_eq_exp_ℝ]
    exact NormedSpace.map_exp (ContinuousMap.evalAlgHom ℝ ℝ z) (continuous_eval_const _) _
  rw [patch_eval,ContinuousMap.smul_apply,smul_eq_mul,h,← Real.exp_add]
  simp only [patchLoss,atomScore,ContinuousMap.sub_apply,ContinuousMap.const_apply,
    ContinuousMap.smul_apply,smul_eq_mul]
  congr 1
  ring

theorem patch_gram (s : Finset (Edge R)) {a : ℝ} (ha : 0 ≤ a) :
    InCone (patchKernel s a) := by
  rw [patch_factor]
  exact cone_scale (FiniteGram.exp_mem_closure ((FiniteGram.sum _ _ fun i _ =>
    FiniteGram.atom (patchEntry s i)).smul ha)) (Real.exp_pos _).le

theorem patch_derivative (s : Finset (Edge R)) {a : ℝ} (ha : 0 < a) :
    InCone (((↑(2 * s.card : ℕ) * a⁻¹ : ℝ) • patchKernel s a)
      + patchKernel s a * -patchLoss s) := by
  let v := patchEntry s
  have h := cone_scale (cone_total Finset.univ (jetBound a v) (jet_bound_gram ha v))
    (show 0 ≤ Real.exp (-a * s.card)/2 by positivity)
  have he : Fintype.card (↥s × Fin 2 × Fin 2) = s.card * 4 := by
    simp [Fintype.card_prod]
  rw [patch_factor]
  refine (congrArg InCone ?_).mpr h
  ext ⟨x,y⟩
  simp only [v,jetBound,ContinuousMap.add_apply,ContinuousMap.neg_apply,
    ContinuousMap.smul_apply,smul_eq_mul,ContinuousMap.mul_apply,ContinuousMap.sum_apply,
    ContinuousMap.sub_apply,ContinuousMap.const_apply,ContinuousMap.pow_apply,
    ContinuousMap.comp_apply,ContinuousMap.fst_apply,ContinuousMap.snd_apply]
  simp only [← Finset.sum_mul,Finset.sum_sub_distrib,patch_variation,Finset.sum_const,
    Finset.card_univ,he,nsmul_eq_mul]
  push_cast
  ring

theorem patch_split (s : Finset (Edge R)) (β : ℝ) :
    temporal β R = patchKernel sᶜ β * patchKernel s β := by
  ext ⟨x,y⟩
  change Real.exp (-β * temporalAction (x,y)) = _
  rw [ContinuousMap.mul_apply,patch_eval,patch_eval,← Real.exp_add,← mul_add,
    patch_apply,patch_apply,add_comm,Finset.sum_add_sum_compl]
  rfl

theorem patch_monotone (s : Finset (Edge R)) (M : PairFn (Slice R) →L[ℝ] ℝ)
    (hM : ∀ q, InCone q → 0 ≤ M q) {p : PairFn (Slice R)} (hp : InCone p) :
    MonotoneOn (fun a : ℝ => a^(2*s.card) * M (p * patchKernel s a)) (Set.Ioi 0) := by
  let d := 2*s.card
  let F (a : ℝ) := a^d * M (p * patchKernel s a)
  let D (a : ℝ) := a^d * M (p * (((d:ℝ) * a⁻¹) • patchKernel s a
    + patchKernel s a * -patchLoss s))
  have hd (a : ℝ) (ha : 0 < a) : HasDerivAt F (D a) a := by
    have hK : HasDerivAt (fun b => p * patchKernel s b)
        (p * (patchKernel s a * -patchLoss s)) a :=
      (hasDerivAt_exp_smul_const (-patchLoss s) a).const_mul p
    have h : HasDerivAt F ((d:ℝ) * a^(d-1) * 1 * M (p * patchKernel s a) +
        a^d * M (p * (patchKernel s a * -patchLoss s))) a :=
      ((hasDerivAt_id' a).pow d).fun_mul (M.hasFDerivAt.comp_hasDerivAt a hK)
    have he (j : ℕ) : (j:ℝ) * a^(j-1) = a^j * ((j:ℝ) * a⁻¹) := by
      cases j with
      | zero => simp
      | succ k =>
        rw [Nat.succ_sub_one,pow_succ]
        field_simp
    rw [show D a = (d:ℝ) * a^(d-1) * 1 * M (p * patchKernel s a) +
        a^d * M (p * (patchKernel s a * -patchLoss s)) by
      unfold D
      rw [mul_add p,mul_smul_comm,map_add,map_smul,smul_eq_mul,he]
      ring]
    exact h
  change MonotoneOn F _
  refine monotoneOn_of_hasDerivWithinAt_nonneg (f' := D) (convex_Ioi _)
    (fun a ha => (hd a ha).continuousAt.continuousWithinAt)
    (fun a ha => (hd a (interior_subset ha)).hasDerivWithinAt) ?_
  intro a ha
  have h : 0 < a := interior_subset ha
  exact mul_nonneg (pow_nonneg h.le _) (hM _ (cone_mul hp (patch_derivative s h)))

theorem patch_comparison (s : Finset (Edge R)) (M : PairFn (Slice R) →L[ℝ] ℝ)
    (hM : ∀ q, InCone q → 0 ≤ M q) {β u : ℝ} (hb : 0 < β) (hu : 0 < u) (h1 : u ≤ 1) :
    M (patchKernel sᶜ β * patchKernel s (u*β)) ≤
      (u^(2*s.card))⁻¹ * M (patchKernel sᶜ β * patchKernel s β) := by
  have h := patch_monotone s M hM (patch_gram sᶜ hb.le)
    (show u*β ∈ Set.Ioi 0 from mul_pos hu hb) (show β ∈ Set.Ioi 0 from hb)
    (mul_le_of_le_one_left hb.le h1)
  dsimp only at h
  rw [mul_pow,mul_comm (u^_),mul_assoc] at h
  rw [le_inv_mul_iff₀ (pow_pos hu _)]
  exact le_of_mul_le_mul_left h (pow_pos hb _)

#print axioms patch_eval
#print axioms patch_factor
#print axioms patch_gram
#print axioms patch_derivative
#print axioms patch_split
#print axioms patch_monotone
#print axioms patch_comparison
end
end GapChain.Thermal
