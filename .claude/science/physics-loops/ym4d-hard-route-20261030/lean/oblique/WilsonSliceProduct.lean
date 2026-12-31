import WilsonSliceRealize
import WilsonSliceFinite

/-!
Compare a product of n equal blocks with a product having one
block shortened. Split the full kernel at the pointwise minimum.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Transfer
open Fold Wave Split

variable {G : GaugeModel} {N : ℕ} [NeZero N]
  [SecondCountableTopology G.Carrier] (ct : Continuous G.normalizedRealTrace)
  (s : SymmTrace G) (cy : Cyclic G) (β : ℝ) (I : Slab N)
  (ρ : ℝ) (j k : ℕ)

def shared : PairKernel G N := blockK ct β I ρ k ⊓ blockK ct β I ρ (k-2*j)
def excess : PairKernel G N := blockK ct β I ρ k - shared ct β I ρ j k

def A := operate I.b (shared ct β I ρ j k)
def D := operate I.b (excess ct β I ρ j k)

theorem sum_apply (f : Obs G N) :
    A ct β I ρ j k f + D ct β I ρ j k f = walk ct β I ρ k f := by
  rw [A,D,← operate_add,excess,add_sub_cancel,walk]

theorem excess_nn : 0 ≤ excess ct β I ρ j k :=
  sub_nonneg.mpr inf_le_left

omit [NeZero N] in
theorem index {n i : ℕ} (h : i < n) :
    (n-i)*k = (n-(i+1))*k+k := by
  rw [show n-i = n-(i+1)+1 by omega,Nat.succ_mul]

variable {ρ j k} (hρ : 0 < ρ)
include s cy hρ

theorem product {n : ℕ} (kp : 2*j < k) (h : space I (n*k+2*j)) :
    ∃ L S, Nonempty (Chain (A ct β I ρ j k) (D ct β I ρ j k) L S) ∧
      L 0 = profile ct β I ρ j false (n*k) ∧
      L n = profile ct β I ρ j false 0 ∧
      S n = profile ct β I ρ j false (2*j) := by
  let P := profile ct β I ρ j false
  let L := fun i => P ((n-i)*k)
  let S := fun i => P ((n-i)*k + 2*j)
  have nn : 0 ≤ shared ct β I ρ j k := le_inf (block_pos ct β I hρ _) (block_pos ct β I hρ _)
  have a := operate_mono I.b _ nn
  have b := operate_mono I.b _ (excess_nn ct β I ρ j k)
  have pos : ∀ i, 0 ≤ P i := profile_pos ct β I j hρ
  have room (i : ℕ) : space I ((n-i)*k+2*j) := by
    have := Nat.mul_le_mul_right k (Nat.sub_le n i)
    unfold space at *
    omega
  have step (i : ℕ) (hi : i < n) : L (i+1) = A ct β I ρ j k (L i) + D ct β I ρ j k (L i) := by
    rw [sum_apply]
    unfold L
    rw [index k hi]
    exact (advance ct s cy β I j hρ (by omega : 0 < k)
      (by rw [← index k hi]; have := room i; unfold space at *; omega) false).symm
  have first (i : ℕ) (hi : i < n) : A ct β I ρ j k (L i) ≤ S (i+1) := by
    refine (operate_le I.b _ (inf_le_right (a:=blockK ct β I ρ k)
      (b:=blockK ct β I ρ (k-2*j))) (show 0 ≤ L i from pos _)).trans_eq ?_
    have eq : (n-i)*k = (n-(i+1))*k+2*j+(k-2*j) := by rw [index k hi]; omega
    unfold L S
    rw [eq]
    exact advance ct s cy β I j hρ (by omega : 0 < k-2*j)
      (by rw [← eq]; have := room i; unfold space at *; omega) false
  have last (i : ℕ) (hi : i < n) :
      A ct β I ρ j k (S i) + D ct β I ρ j k (S i) ≤ S (i+1) := by
    rw [sum_apply]
    have eq : (n-i)*k+2*j = (n-(i+1))*k+2*j+k := by rw [index k hi]; omega
    unfold S
    rw [eq]
    exact (advance ct s cy β I j hρ (by omega : 0 < k) (by rw [← eq]; exact room i) false).le
  simpa only [A,D,L,S,P,Nat.sub_zero,Nat.sub_self,Nat.zero_mul,Nat.zero_add] using
    (Chain.finite _ _ L S n a b (fun _ => pos _) (fun _ => pos _) step first last)

#print axioms sum_apply
#print axioms product
end ObliqueWilson.Time.Transfer
