import Thermal.Swap

/-! Identify both terms in the integrated determinant identity
with periodic Wilson partition functions, through the full L² space. -/

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory Set
open scoped InnerProductSpace ComplexConjugate
noncomputable section

variable {R : Box}

theorem power_mass {β : ℝ} (hβ : 0 ≤ β) {m : ℕ} (hm : 0 < m)
    {k : Slice R × Slice R → ℝ}
    (hk : MemLp (fun z => (k z:ℂ)) 2 ((sliceHaar R).prod (sliceHaar R)))
    (ho : operator _ hk = transfer β R ^ m) :
    mass2 (sliceHaar R) k = Z β (2*m) R := by
  let T := transfer β R
  obtain ⟨w,b,j,hj,he,h₀⟩ := exists_positive_slot_basis T (transfer_compact β R)
    (transfer_positive hβ R)
  have hs := hasSum_hs_pairing b hk hk
  have hs' : HasSum (fun i => ‖(T^m) (b i)‖^2) (mass2 (sliceHaar R) k) := by
    have hr := (RCLike.reCLM : ℂ →L[ℝ] ℝ).hasSum hs
    simpa only [RCLike.reCLM_apply,inner_self_eq_norm_sq,norm_sq_toLp,Complex.norm_real,
      Real.norm_eq_abs,sq_abs,ho,T,mass2,Function.comp_apply] using hr
  have hz (p : w) (hp : p ∉ range j) : ‖(T^m) (b p)‖^2 = 0 := by
    obtain ⟨n,rfl⟩ := Nat.exists_eq_succ_of_ne_zero hm.ne'
    rw [pow_succ T,mul_apply_eq_comp,h₀ p hp,map_zero,norm_zero]
    norm_num
  have ht : HasSum (fun i : PositiveSlot T => i.1.val ^ (2*m)) (mass2 (sliceHaar R) k) := by
    refine ((hj.hasSum_iff hz).mpr hs').congr_fun fun i => ?_
    change _ = ‖(T ^ m) (b (j i))‖ ^ 2
    rw [pow_apply_eigenvector T (he i),norm_smul,b.orthonormal.norm_eq_one,mul_one,norm_pow,
      Complex.norm_real,Real.norm_eq_abs,abs_of_pos i.1.property,← pow_mul,mul_comm m]
  rw [Periodic.Z_eq_cyclic,← Wilson.Assembly.cyclic_agree]
  exact ht.unique (Wilson.Trace.cyclic_hasSum hβ R (by omega : 2 ≤ 2*m))

theorem cylinder_lp (β : ℝ) (R : Box) (t : ℕ) :
    MemLp (fun z => (cylinder β R t z:ℂ)) 2 ((sliceHaar R).prod (sliceHaar R)) :=
  (Complex.continuous_ofReal.comp (cylinder β R t).continuous).memLp_of_hasCompactSupport
    (HasCompactSupport.of_compactSpace _)

theorem cylinder_operator (β : ℝ) (R : Box) (t : ℕ) :
    operator _ (cylinder_lp β R t) = transfer β R ^ (t+1) := by
  induction t with
  | zero => rw [pow_one]; rfl
  | succ t ih =>
    rw [pow_succ _ (t+1),← ih]
    change _ = operator _ (cylinder_lp β R t) * operator _ (transferKernel_memLp β R)
    rw [← operator_compose]
    apply operator_congr
    refine ae_of_all _ fun ⟨u,v⟩ => ?_
    simp only [cylinder_succ,compose,← Complex.ofReal_mul,integral_complex_ofReal]

theorem overlap_operator {β : ℝ} (hβ : 0 ≤ β) (R : Box) (t : ℕ) :
    mass2 (sliceHaar R) (overlap (sliceHaar R) (cylinder β R t)) =
      Z β (2*(2*(t+1))) R := by
  have h := cylinder_lp β R t
  have he : (fun z => ((overlap (sliceHaar R) (cylinder β R t) z):ℂ)) =
      compose (sliceHaar R) (fun z => (cylinder β R t z:ℂ))
        (adjKernel (fun z => (cylinder β R t z:ℂ))) := by
    funext z
    simp only [overlap,compose,adjKernel,Prod.swap_prod_mk,Complex.conj_ofReal,
      ← Complex.ofReal_mul,integral_complex_ofReal]
  have hk : MemLp (fun z => ((overlap (sliceHaar R) (cylinder β R t) z):ℂ)) 2
      ((sliceHaar R).prod (sliceHaar R)) := he.symm ▸ compose_memLp h (adjKernel_memLp h)
  apply power_mass hβ (by omega) hk
  refine (operator_congr hk (compose_memLp h (adjKernel_memLp h))
    (Filter.EventuallyEq.of_eq he)).trans ?_
  rw [operator_compose h (adjKernel_memLp h),← operator_adjoint h,cylinder_operator]
  have hs : (transfer β R ^ (t+1)).adjoint = transfer β R ^ (t+1) :=
    ((transfer_positive hβ R).isSelfAdjoint.pow _).star_eq
  rw [hs,← pow_add,two_mul]

#print axioms power_mass
#print axioms cylinder_lp
#print axioms cylinder_operator
#print axioms overlap_operator
end
end GapChain.Thermal
