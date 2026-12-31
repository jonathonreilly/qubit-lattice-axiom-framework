import WilsonSliceConvolve

/-! Addition of times acting on the first argument of the kernel. -/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Transfer
open Fold Wave Split

variable {G : GaugeModel} {N : ℕ} [NeZero N] (y : ℕ)

def readsLeft (K : PairKernel G N) : Prop :=
  ∀ U V W, K (changeAt y U V,W) = K (V,W)

def column (K : PairKernel G N) (W : Field G N) : Obs G N :=
  ⟨fun V => K (V,W),K.continuous.comp (continuous_id.prodMk continuous_const)⟩

variable [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)
  (β : ℝ) (I : Slab N) (ρ : ℝ)

theorem segment_left (k : ℕ) : readsLeft I.b (segment ct β I k) := by
  unfold segment
  split
  · next h =>
    intro U V W
    let B := strip I 0 k h.1 h.2
    have eq : two B I.b (changeAt I.b U V) W = two B I.b V W := by
      funext x
      simp only [two,change_here I.b (there I.b (by have := I.right; omega) x)]
    exact congrArg (path B.depth β ct true) eq
  · intro U V W; rfl

theorem block_left (k : ℕ) : readsLeft I.b (blockK ct β I ρ k) := by
  intro U V W
  exact congrArg ((ρ^k) * ·) (segment_left ct β I k U V W)

include s cy
variable {k i : ℕ} (ki : 0 < k) (ii : 0 < i) (room : space I (k+i))
include ki ii room

theorem add_time (U V : Field G N) :
    segment ct β I (k+i) (U,V) =
      ∫ W, segment ct β I k (U,W) * segment ct β I i (W,V) ∂base G N := by
  have hk : 0 < k ∧ space I (0+k) := ⟨ki,by unfold space at *; omega⟩
  have hi : 0 < i ∧ space I (0+i) := ⟨ii,by unfold space at *; omega⟩
  have hc : 0 < k+i ∧ space I (0+(k+i)) := ⟨by omega,by simpa⟩
  let B := strip I k i ii room
  have eq := same_kernel (strip I 0 i hi.1 hi.2) B ct s cy β I.b i
    (by simp [strip]) (by simp only [B,strip]; omega) ⟨I.b+k,by simp only [B,strip]; omega⟩
  have j : Join (strip I 0 k hk.1 hk.2) B (strip I 0 (k+i) hc.1 hc.2) :=
    ⟨rfl,by simp [B,strip],by simp [B,strip]⟩
  simp only [segment,dif_pos hc,dif_pos hk,dif_pos hi,eq]
  exact convolve ct β _ _ _ j I.b U V

theorem column_step (V : Field G N) :
    walk ct β I ρ k (column (blockK ct β I ρ i) V) = column (blockK ct β I ρ (k+i)) V := by
  ext U
  change (∫ W, blockK ct β I ρ k (U,W) * blockK ct β I ρ i (changeAt I.b U W,V) ∂base G N) =
    blockK ct β I ρ (k+i) (U,V)
  simp only [blockK,ContinuousMap.smul_apply,smul_eq_mul,
    add_time ct s cy β I ki ii room,pow_add,← integral_const_mul]
  apply integral_congr_ae
  filter_upwards with W
  rw [segment_left ct β I i U W V]
  ring

#print axioms block_left
#print axioms add_time
#print axioms column_step
end ObliqueWilson.Time.Transfer
