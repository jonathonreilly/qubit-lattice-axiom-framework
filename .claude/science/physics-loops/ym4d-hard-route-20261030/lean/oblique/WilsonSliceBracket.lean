import WilsonSliceColumn

/-!
Take the unnormalized Haar pairing on two independent fields.
The squared norm of a Wilson kernel is a doubled unmarked integral.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Transfer
open Fold Wave Split Information

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]

theorem bil_int (K J : PairKernel G N) :
    Integrable (fun p => J p * K p) ((base G N).prod (base G N)) :=
  Information.integrable _ (J.continuous.mul K.continuous)

def bracket (K : PairKernel G N) : PairKernel G N →ₗ[ℝ] ℝ where
  toFun J := ∫ p, J p * K p ∂(base G N).prod (base G N)
  map_add' J T := by simp only [ContinuousMap.add_apply,add_mul,integral_add (bil_int K J) (bil_int K T)]
  map_smul' a J := by
    simp only [ContinuousMap.smul_apply,smul_eq_mul,mul_assoc,integral_const_mul,RingHom.id_apply]

def hs (K : PairKernel G N) := bracket K K

theorem hs_nn (K : PairKernel G N) : 0 ≤ hs K :=
  integral_nonneg fun _ => mul_self_nonneg _

theorem interchange (K J : PairKernel G N) : bracket K J = bracket J K := by
  unfold bracket
  simp only [LinearMap.coe_mk,AddHom.coe_mk,mul_comm]

theorem via_columns (β : ℝ) (K J : PairKernel G N) :
    (Z G N β)⁻¹ * bracket K J =
      ∫ V, dot β (column K V) (column J V) ∂base G N := by
  change _ * (∫ p, J p * K p ∂(base G N).prod (base G N)) =
    ∫ V, (Z G N β)⁻¹ * (∫ U, J (U,V) * K (U,V) ∂base G N) ∂base G N
  rw [integral_prod_symm _ (bil_int K J),integral_const_mul]

theorem hs_sub (K J : PairKernel G N) :
    hs (K-J) = hs K - 2*bracket K J + hs J := by
  unfold hs
  rw [map_sub,interchange (K-J) K,interchange (K-J) J,map_sub,map_sub,interchange J K]
  ring

variable (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)
  (β : ℝ) (I : Slab N) (ρ : ℝ)
include s cy

theorem midpoint {i k : ℕ} (pi : 0 < i) (pk : 0 < k) (room : space I (k+(k+i))) :
    bracket (blockK ct β I ρ i) (blockK ct β I ρ (k+(k+i))) =
      hs (blockK ct β I ρ (k+i)) := by
  apply mul_left_cancel₀ (inv_ne_zero (Z_pos G ct N β).ne')
  rw [hs,via_columns,via_columns]
  apply integral_congr_ae
  filter_upwards with V
  have h : space I (k+i) := by unfold space at *; omega
  rw [← column_step ct s cy β I ρ pk (by omega) room,
    ← self ct s cy β I k,column_step ct s cy β I ρ pk pi h]

#print axioms hs_nn
#print axioms hs_sub
#print axioms midpoint
end ObliqueWilson.Time.Transfer
