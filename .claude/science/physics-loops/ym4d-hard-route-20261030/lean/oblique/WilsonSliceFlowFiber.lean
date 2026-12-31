import WilsonSliceFlowInflate

/-!
Apply a kernel estimate on each fiber with all off-plane links fixed.
Integrate the bound in the original product Haar measure.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Flow
open Fold Wave Transfer

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
open Split

variable (y : ℕ) (f : Obs G N) (U : Field G N)

def fiber : Obs G N := ⟨fun V => f (changeAt y U V), f.continuous.comp
    ((sew_cont _ _).comp (continuous_const.prodMk continuous_id))⟩

variable {K : PairKernel G N}

theorem on_fiber (h : readsLeft y K) :
    fiber y (operate y K f) U = act K (fiber y f U) := by
  ext V
  change (∫ W, K (changeAt y U V,W) * f (changeAt y (changeAt y U V) W) ∂base G N) =
    ∫ W, K (V,W) * f (changeAt y U W) ∂base G N
  apply integral_congr_ae
  filter_upwards with W
  have e : changeAt y (changeAt y U V) W = changeAt y U W := by
    funext x
    by_cases t : (x 2).val = y
    · rw [change_here y t,change_here y t]
    · rw [change_else y t,change_else y t,change_else y t]
  rw [e,h]

theorem fiber_int : Integrable (fun U => n2 (fiber y f U)) (base G N) :=
  (Information.integrable ((base G N).prod (base G N))
    ((f.continuous.mul f.continuous).comp (sew_cont (Transfer.off y N).d (Transfer.off y N).k))).integral_prod_left

theorem fiber_norm : (∫ U, n2 (fiber y f U) ∂base G N) = n2 f := by
  let ν := base G N
  let H (p : Field G N × Field G N) := f (changeAt y p.1 p.2) * f (changeAt y p.1 p.2)
  have t : Integrable H (ν.prod ν) := Information.integrable _
    ((f.continuous.mul f.continuous).comp (sew_cont (Transfer.off y N).d (Transfer.off y N).k))
  change (∫ U, (∫ V, H (U,V) ∂ν) ∂ν) = _
  rw [← integral_prod H t,← exchange_int (Transfer.off y N).d (Transfer.off y N).k H]
  have e : (∫ p, f p.1 * f p.1 ∂ν.prod ν) = n2 f := by
    rw [integral_prod (fun p => f p.1 * f p.1) (Information.integrable (ν.prod ν)
      ((f.continuous.mul f.continuous).comp continuous_fst))]
    simp only [integral_const,probReal_univ,one_smul]
    rfl
  refine Eq.trans ?_ e
  apply integral_congr_ae
  filter_upwards with p
  change f (changeAt y (changeAt y p.1 p.2) (changeAt y p.2 p.1)) *
    f (changeAt y (changeAt y p.1 p.2) (changeAt y p.2 p.1)) = _
  rw [exchange_plane]

variable {f}

theorem operate_pos (p : Strict K) (a : Pos f) : Pos (operate y K f) :=
  fun V => act_pos K p (f:=fiber y f V) (fun _ => a _) V

theorem lift_bound (β : ℝ) {C : ℝ} (h : readsLeft y K)
    (b : ∀ u, Pos u → n2 (act K u) ≤ C*n2 u) (a : Pos f) :
    mass β (operate y K f) ≤ C * mass β f := by
  have q (V) : n2 (fiber y (operate y K f) V) ≤ C*n2 (fiber y f V) := by
    rw [on_fiber _ _ _ h]
    exact b _ (fun _ => a _)
  have t := integral_mono (fiber_int y (operate y K f)) ((fiber_int y f).const_mul C) q
  rw [integral_const_mul,fiber_norm,fiber_norm] at t
  have z : 0 ≤ Z G N β := integral_nonneg fun _ => (Real.exp_pos _).le
  change (Z G N β)⁻¹ * n2 (operate y K f) ≤ C * ((Z G N β)⁻¹ * n2 f)
  rw [mul_left_comm]
  exact mul_le_mul_of_nonneg_left t (inv_nonneg.mpr z)

#print axioms on_fiber
#print axioms fiber_norm
#print axioms lift_bound
end ObliqueWilson.Time.Flow
