import StapleRefresh

/-! Compare the squared error of any prediction to the error
of its Haar average on one redrawn plane. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Response Columns Shear
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}
namespace Strip
variable {s j : ℕ} {H : Finset ℕ} {q : ℝ}

theorem average (R : Region N) (g : Obs G N) (U : Field G N) :
    (R.avg g U)^2 ≤ R.avg (g*g) U := by
  let A (V : Field G N) := g (R.join U V)
  let μ := base G N
  let m := ∫ V, A V ∂μ
  have c : Continuous A :=
    g.continuous.comp ((sew_cont R.d R.k).comp (continuous_const.prodMk continuous_id))
  have t := integral_mono (((integrable μ c).const_mul (2*m)).sub' (integrable_const (m*m)))
    (integrable μ (c.mul c)) (fun V => show 2*m*A V - m*m ≤ A V * A V by
      linarith only [sq_nonneg (A V-m)])
  rw [integral_sub ((integrable μ c).const_mul _) (integrable_const _),
    integral_const_mul,integral_const,probReal_univ,one_smul] at t
  change m^2 ≤ ∫ V, A V * A V ∂μ
  change 2*m*m-m*m ≤ ∫ V, A V * A V ∂μ at t
  linarith only [t]

theorem lower (j : ℕ) (g : Obs G N) (U : Field G N) :
    let A := rest N j
    fraction β N * (A.avg g U * A.avg g U) ≤ A.given ct β (g*g) U := by
  let A := rest N j
  let μ := base G N
  let d := A.density ct β U
  have c : Continuous (fun V => A.join U V) :=
    (sew_cont A.d A.k).comp (continuous_const.prodMk continuous_id)
  have e (V : Field G N) : fraction β N * d * (g*g) (A.join U V) ≤
      weight β (A.join U V) * (g*g) (A.join U V) :=
    mul_le_mul_of_nonneg_right (floor β j U V) (mul_self_nonneg _)
  have a := (g*g).continuous.comp c
  have h := integral_mono ((integrable μ a).const_mul (fraction β N * d))
    (integrable μ (((weight_cont ct β).comp c).mul a)) e
  rw [integral_const_mul] at h
  refine le_trans (mul_le_mul_of_nonneg_left
    (show A.avg g U * A.avg g U ≤ A.avg (g*g) U by rw [← sq]; exact average A g U)
    (show 0 ≤ fraction β N from (Real.exp_pos _).le)) ?_
  apply (le_div_iff₀ (A.pos ct β U)).mpr
  exact le_trans (le_of_eq (show _ = fraction β N * d * A.avg (g*g) U by unfold d; ring)) h

theorem noise (j : ℕ) (g : Obs G N) :
    fraction β N * Q β ((rest N j).avg g) ≤ Q β g := by
  let A := rest N j
  let μ := law G N β
  have h := integral_mono ((mul_int μ (A.avg g) (A.avg g)).const_mul (fraction β N))
    (integrable μ (A.given ct β (g*g)).continuous) (lower β j g)
  rw [integral_const_mul,A.mean ct β] at h
  exact h

theorem optimal (K : Region N) (g v : Obs G N) (k : K.reads v) :
    Q β g - Q β (K.given ct β g) ≤ Q β (g-v) := by
  let h := K.given ct β g
  let μ := law G N β
  have a (f : Obs G N) (u : K.reads f) : test μ f g = test μ f h :=
    (project_test _ _ _ _ _ _ u).symm
  have b := a h (project_kept _ _ _ _ _)
  have e : Q β (g-h) = Q β g - Q β h := difference β g h b
  rw [← e]
  apply min_square μ
  change test μ (g-h) (g-v) = test μ (g-h) (g-h)
  rw [map_sub,map_sub,symmetry _ _ v,symmetry _ _ h,map_sub,map_sub,a v k,b,sub_self,sub_self]

#print axioms noise
#print axioms optimal
end Strip
end ObliqueWilson.Time.Staple
