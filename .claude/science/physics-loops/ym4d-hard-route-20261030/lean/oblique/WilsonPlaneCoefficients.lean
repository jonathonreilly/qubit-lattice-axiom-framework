import WilsonPlaneStone
import WilsonPlaneWordDensity

/-! From coordinate words to translates with continuous coefficients.
No topology on a space of lattice configurations enters this step. -/
noncomputable section
open Finset
namespace ObliqueWilson.Time.TraceApprox
open Overlap.Two Response

variable {P : Type} [TopologicalSpace P] [CompactSpace P] (β : ℝ) (bp : 0 < β)

include bp in
theorem fit_poly {f : C(P × SU,ℝ)} (poly : Poly f) {ε : ℝ} (ep : 0 < ε) :
    ∃ (ι : Type) (_ : Fintype ι) (v : ι → SU) (c : ι → C(P,ℝ)),
      ∀ p y, |f (p,y) - ∑ i, c i p * kernel β (v i) y| ≤ ε := by
  induction poly generalizing ε with
  | basic g w =>
    have gp : 0 < ‖g‖ + 1 := by positivity
    obtain ⟨ι,a,v,u,t⟩ := dense_word β w bp (div_pos ep gp)
    refine ⟨ι,a,v,(fun i => u i • g),fun p y => ?_⟩
    have e : (∑ i, (u i • g : C(P,ℝ)) p * kernel β (v i) y) =
        g p * reading β v u y := by
      rw [reading,mul_sum]
      refine sum_congr rfl (fun i _ => ?_)
      simp only [ContinuousMap.smul_apply,smul_eq_mul]
      ring
    rw [e]
    change |g p * mono w y - _| ≤ _
    rw [← mul_sub,abs_mul]
    have k : |g p| ≤ ‖g‖ + 1 := (Real.norm_eq_abs _).symm.le.trans
      ((g.norm_coe_le_norm p).trans (le_add_of_nonneg_right zero_le_one))
    exact (mul_le_mul k (t y) (abs_nonneg _) gp.le).trans_eq (mul_div_cancel₀ _ gp.ne')
  | @plus f g _ _ u v =>
    obtain ⟨ι,a,x,c,s⟩ := u (half_pos ep)
    obtain ⟨κ,b,y,d,t⟩ := v (half_pos ep)
    refine ⟨ι ⊕ κ,inferInstance,Sum.elim x y,Sum.elim c d,fun p z => ?_⟩
    simp only [ContinuousMap.add_apply,Fintype.sum_sum_type,Sum.elim_inl,Sum.elim_inr]
    rw [add_sub_add_comm]
    exact (abs_add_le _ _).trans ((add_le_add (s p z) (t p z)).trans_eq (add_halves ε))

variable [T2Space P]
include bp

theorem fit_kernel (f : C(P × SU,ℝ)) {ε : ℝ} (ep : 0 < ε) :
    ∃ (ι : Type) (_ : Fintype ι) (v : ι → SU) (c : ι → C(P,ℝ)),
      ∀ p y, |f (p,y) - ∑ i, c i p * kernel β (v i) y| ≤ ε := by
  let : CompactSpace SU := inferInstanceAs (CompactSpace G.Carrier)
  obtain ⟨g,a⟩ := ContinuousMap.exists_mem_subalgebra_near_continuous_of_separatesPoints
    _ (separates P) f f.continuous _ (half_pos ep)
  obtain ⟨ι,b,x,c,t⟩ := fit_poly β bp (show Poly g.val from g.property) (half_pos ep)
  refine ⟨ι,b,x,c,fun p y => ?_⟩
  have h : |f (p,y) - g.val (p,y)| ≤ ε/2 := by
    rw [abs_sub_comm,← Real.norm_eq_abs]
    exact (a _).le
  exact (abs_sub_le _ (g.val (p,y)) _).trans ((add_le_add h (t p y)).trans_eq (add_halves ε))

#print axioms fit_poly
#print axioms fit_kernel
end ObliqueWilson.Time.TraceApprox
