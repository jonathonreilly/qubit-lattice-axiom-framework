import WilsonSliceEven

/-!
The paths and kernels are rescaled with the same arbitrary
positive factor per pair of time steps.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Transfer
open Fold Wave Split

variable {G : GaugeModel} {N : ℕ} [NeZero N]
  [SecondCountableTopology G.Carrier] (ct : Continuous G.normalizedRealTrace)
  (s : SymmTrace G) (cy : Cyclic G) (β : ℝ) (I : Slab N) (ρ : ℝ) (j : ℕ)

theorem operate_smul (y : ℕ) (K : PairKernel G N) (x : ℝ) (f : Obs G N) :
    operate y (x • K) f = x • operate y K f := by
  ext U
  change (∫ V, x * K (U,V) * f (changeAt y U V) ∂base G N) =
    x * ∫ V, K (U,V) * f (changeAt y U V) ∂base G N
  simp only [mul_assoc,integral_const_mul]

def blockK (k : ℕ) : PairKernel G N := ρ^k • segment ct β I k

def walk (k : ℕ) := operate I.b (blockK ct β I ρ k)

def profile (q : Bool) (i : ℕ) : Obs G N := (ρ^j / ρ^i) • raw ct β I q i

variable {ρ} (hρ : 0 < ρ)
include hρ

theorem block_pos (k : ℕ) : 0 ≤ blockK ct β I ρ k :=
  smul_nonneg (pow_nonneg hρ.le k) (segment_pos ct β I k)

theorem profile_pos (i : ℕ) : 0 ≤ profile ct β I ρ j false i := by
  apply smul_nonneg (by positivity : 0 ≤ ρ^j/ρ^i)
  unfold raw
  split
  · apply lower_pos
  · exact le_rfl

theorem profile_abs (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1) (i : ℕ) (U : Field G N) :
    |profile ct β I ρ j true i U| ≤ 4*profile ct β I ρ j false i U := by
  simp only [profile,ContinuousMap.smul_apply,smul_eq_mul,abs_mul,
    abs_of_pos (by positivity : 0 < ρ^j / ρ^i),mul_left_comm (4:ℝ)]
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  unfold raw
  split
  · exact lower_abs ct β I.b _ tr U
  · simp

include s cy

omit hρ in
theorem self (k : ℕ) (f g : Obs G N) :
    dot β (walk ct β I ρ k f) g = dot β f (walk ct β I ρ k g) := by
  rw [walk,blockK,operate_smul,operate_smul,sym β (_ • _) g,map_smul,map_smul,
    sym β g,symmetric ct s cy]

theorem advance {k i : ℕ} (kp : 0 < k) (h : space I (i+k)) (q : Bool) :
    walk ct β I ρ k (profile ct β I ρ j q (i+k)) = profile ct β I ρ j q i := by
  rw [profile,profile,map_smul,walk,blockK,operate_smul,take ct s cy β I kp h,smul_smul]
  congr 1
  rw [pow_add]
  field_simp

theorem iterate {k : ℕ} (kp : 0 < k) (q : Bool) (n i : ℕ) (h : space I (i+n*k)) :
    (walk ct β I ρ k ^ n) (profile ct β I ρ j q (i+n*k)) = profile ct β I ρ j q i := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Nat.succ_mul,← Nat.add_assoc] at h ⊢
    rw [pow_succ,Module.End.mul_apply,advance ct s cy β I j hρ kp h]
    exact ih (by unfold space at *; omega)

#print axioms block_pos
#print axioms profile_abs
#print axioms self
#print axioms iterate
end ObliqueWilson.Time.Transfer
