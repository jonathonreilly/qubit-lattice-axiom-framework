import WilsonSliceFlowFiber

/-! Realize the powers by Wilson blocks of successive multiples of j. -/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Transfer
open Fold Wave Split

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)
  (β : ℝ) (I : Slab N) {ρ : ℝ} (p : 0 < ρ) {j k m : ℕ}

def blocksAt (ρ : ℝ) (j i : ℕ) := blockK ct β I ρ (i*j)

include p in
theorem strict_block (pk : 0 < k) (h : space I k) : Flow.Strict (blockK ct β I ρ k) := by
  have e : 0 < k ∧ space I (0+k) := ⟨pk,by simpa⟩
  intro x
  simp only [blockK,ContinuousMap.smul_apply,smul_eq_mul,segment,dif_pos e]
  exact mul_pos (pow_pos p k) (path_pos _ β ct true _)

include p in
theorem strict_path (j : ℕ) (h : space I k) : Flow.Pos (profile ct β I ρ j false k) := by
  intro x
  simp only [profile,ContinuousMap.smul_apply,smul_eq_mul,raw_eq _ _ _ _ h,lowerPath,insert_one]
  exact mul_pos (by positivity) (path_pos _ β ct false _)

include s cy

theorem block_sym (ρ : ℝ) (pk : 0 < k) (h : space I k) :
    Flow.Sym (blockK ct β I ρ k) := by
  have e : 0 < k ∧ space I (0+k) := ⟨pk,by simpa⟩
  let D := strip I 0 k e.1 e.2
  have a : D.a+D.b = 2*(I.b+k) := by simp only [D,strip]; omega
  intro x y
  simp only [blockK,ContinuousMap.smul_apply,segment,dif_pos e]
  rw [exchange_kernel D D a (by omega) ct s cy β I.b x y]

include p in
theorem powers (pj : 0 < j) (pm : 0 < m) (h : space I (m*j)) :
    Flow.Powers (blocksAt ct β I ρ j) m := by
  have t (i : ℕ) (e : i ≤ m) : space I (i*j) := by
    have q := Nat.mul_le_mul_right j e
    unfold space at *
    omega
  have a : space I j := by simpa using t 1 pm
  have b : Flow.Sym (blocksAt ct β I ρ j 1) := by
    simpa only [blocksAt,one_mul] using block_sym ct s cy β I ρ pj a
  refine ⟨b,by simpa only [blocksAt,one_mul] using strict_block ct β I p pj a,?_⟩
  intro i hi hm x
  ext y
  have q := t (i+1) hm
  rw [Nat.succ_mul] at q
  change (∫ w, blocksAt ct β I ρ j 1 (y,w) * blocksAt ct β I ρ j i (x,w) ∂base G N) =
    blocksAt ct β I ρ j (i+1) (x,y)
  simp only [b y]
  simp only [blocksAt,Nat.succ_mul,one_mul,blockK,ContinuousMap.smul_apply,smul_eq_mul,
    add_time ct s cy β I (Nat.mul_pos hi pj) pj q,pow_add,← integral_const_mul]
  apply integral_congr_ae
  filter_upwards with w
  ring

#print axioms strict_block
#print axioms strict_path
#print axioms powers
end ObliqueWilson.Time.Transfer
