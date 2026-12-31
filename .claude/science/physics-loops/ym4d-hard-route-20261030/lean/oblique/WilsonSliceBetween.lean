import WilsonSliceBack

/-!
Reflect the piece B prepended to J through its left end.
The two copies need not have even width.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Transfer
open Fold Wave Split

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]

theorem two_sides (X Y K T : PairKernel G N)
    (a : ∀ U V, K (U,V) = ∫ W, T (U,W)*X (W,V) ∂base G N)
    (b : ∀ U V, Y (U,V) = ∫ W, T (W,U)*K (W,V) ∂base G N) :
    bracket X Y = hs K := by
  let ν := base G N
  change (∫ p, Y p*X p ∂ν.prod ν) = ∫ p, K p*K p ∂ν.prod ν
  rw [integral_prod_symm _ (bil_int X Y),integral_prod_symm _ (bil_int K K)]
  apply integral_congr_ae
  filter_upwards with V
  have i : Integrable (fun p : Field G N × Field G N =>
      T (p.2,p.1)*K (p.2,V)*X (p.1,V)) (ν.prod ν) :=
    Information.integrable _ (((T.continuous.comp continuous_swap).mul
      (K.continuous.comp (continuous_snd.prodMk continuous_const))).mul
      (X.continuous.comp (continuous_fst.prodMk continuous_const)))
  simp_rw [b,← integral_mul_const]
  rw [integral_integral_swap i]
  apply integral_congr_ae
  filter_upwards with W
  conv_rhs => lhs; rw [a]
  rw [← integral_mul_const]
  apply integral_congr_ae
  filter_upwards with U
  ring

variable (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)
  (β : ℝ) (y : ℕ)
include s cy

theorem bridge (J M K B C : Slab N) (a : Join B J K) (b : Join C K M)
    (e : C.a + B.b = 2*B.a) :
    bracket (kernel ct β y J) (kernel ct β y M) = hs (kernel ct β y K) := by
  apply two_sides _ _ _ (kernel ct β y B) (convolve ct β _ _ _ a y)
  intro U V
  rw [convolve ct β _ _ _ b]
  simp_rw [exchange_kernel C B e (by have := b.mid; have := a.left; omega) ct s cy β y]

theorem between (J M K : Slab N)
    (e : M.a + J.a = 2*K.a) (l : K.a+2 ≤ J.a) (u : J.b = K.b) (v : M.b = K.b) :
    bracket (kernel ct β y J) (kernel ct β y M) = hs (kernel ct β y K) := by
  let B : Slab N := ⟨K.a,J.a,K.left,l,by have := J.span; have := J.right; omega⟩
  let C : Slab N := ⟨M.a,K.a,M.left,by omega,by have := K.span; have := K.right; omega⟩
  exact bridge ct s cy β y J M K B C ⟨rfl,rfl,u.symm⟩ ⟨rfl,rfl,v⟩ e

#print axioms two_sides
#print axioms between
end ObliqueWilson.Time.Transfer
