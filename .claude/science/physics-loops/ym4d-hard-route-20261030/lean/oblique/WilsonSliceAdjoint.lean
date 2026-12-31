import WilsonSliceOperate

/-! Detailed balance in the product Haar inner product. -/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Transfer
open Fold Wave Split Information
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)
  (β : ℝ) (y : ℕ) (I : Slab N)

theorem dot_apply (K : PairKernel G N) (f g : Obs G N) :
    dot β g (operate y K f) = (Z G N β)⁻¹ *
      ∫ p, K p * f (changeAt y p.1 p.2) * g p.1 ∂(base G N).prod (base G N) := by
  rw [integral_prod (fun p => K p * f (changeAt y p.1 p.2) * g p.1) (Information.integrable _ ((app_cont y K f).mul
    (g.continuous.comp continuous_fst)))]
  simp only [integral_mul_const]
  rfl

omit [SecondCountableTopology G.Carrier] in
theorem exchange_plane (p : Field G N × Field G N) :
    changeAt y (changeAt y p.1 p.2) (changeAt y p.2 p.1) = p.1 :=
  congrArg Prod.fst (exchange_inv (off y N).d (off y N).k p)

theorem switched (hy : y < N) (p : Field G N × Field G N) :
    kernel ct β y I (changeAt y p.1 p.2,changeAt y p.2 p.1) =
      kernel ct β y I (p.2,p.1) := by
  have h : two I y (changeAt y p.1 p.2) (changeAt y p.2 p.1) = two I y p.2 p.1 := by
    funext x
    simp only [two,change_here y (there y hy x)]
  exact congrArg (path I.depth β ct true) h

include s cy in
theorem adjoint (hy : y < N) {k : ℕ} (width : I.a + 2*k = I.b)
    (f g : Obs G N) :
    dot β (operate y (kernel ct β y I) f) g = dot β f (operate y (kernel ct β y I) g) := by
  let K := kernel ct β y I
  let h (p : Field G N × Field G N) := K p * f (changeAt y p.1 p.2) * g p.1
  rw [sym,dot_apply,dot_apply,← exchange_int (off y N).d (off y N).k h]
  apply congrArg ((Z G N β)⁻¹ * ·)
  apply integral_congr_ae
  filter_upwards with p
  change K (changeAt y p.1 p.2,changeAt y p.2 p.1) *
    f (changeAt y (changeAt y p.1 p.2) (changeAt y p.2 p.1)) * g (changeAt y p.1 p.2) =
    K (p.1,p.2) * g (changeAt y p.1 p.2) * f p.1
  unfold K
  rw [switched ct β y I hy,exchange_plane,
    exchange_kernel I I (r:=I.a+k) (by omega) (by omega) ct s cy β y p.2 p.1]
  ring

#print axioms dot_apply
#print axioms adjoint
end ObliqueWilson.Time.Transfer
