import WilsonTilt

/-!
The paired difference of a cut density is a signed function of
the two ratios, times the original source. Its absolute majorant
is invariant under every wall exchange.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
  (K : ℕ → Bool) (b : ℕ)

def changeAt (i : ℕ) : Obs G N :=
  let r := ratio d ct β K (i*b)
  r.comp ⟨flip d (i*b),flip_cont d (i*b)⟩ - r

def jump (j : ℕ) := changeAt d ct β K b (2*j+1) + changeAt d ct β K b (2*j)

def load (j : ℕ) : Obs G N :=
  |changeAt d ct β K b (2*j+1)| + |changeAt d ct β K b (2*j)|

def width (m : ℕ) : Obs G N := ∑ j ∈ range m, load d ct β K b j

variable {K b} (h : Grid K b) (symm : SymmTrace G)

include h symm in
theorem stable_abs (i : ℕ) : Stable d K b |changeAt d ct β K b i| := by
  constructor
  · intro U V
    have z := commute_sew d K (i*b) U V
    rw [Fold.shift,if_pos (h.keep i)] at z
    change |ratio d ct β K (i*b) (flip d (i*b) (sew d K U V)) -
      ratio d ct β K (i*b) (sew d K U V)| = _
    rw [z,ratio_keep d ct β K (h.keep i) _ _,ratio_keep d ct β K (h.keep i) _ _]
    rfl
  intro j U
  let r := ratio d ct β K (i*b)
  change |r (flip d (i*b) (flip d (j*b) U)) - r (flip d (j*b) U)| =
    |r (flip d (i*b) U) - r U|
  by_cases e : i*b = j*b
  · rw [← e,Fold.flip_flip,abs_sub_comm]
  have a : ∀ V, r (flip d (j*b) V) = r V :=
    ratio_other d ct β K symm (h.keep i) (h.keep j) e
  rw [flip_comm,a,a]

include h symm in
theorem width_stable (m : ℕ) : Stable d K b (width d ct β K b m) := by
  constructor
  · intro U V
    simp only [width,ContinuousMap.sum_apply,load,ContinuousMap.add_apply]
    exact sum_congr rfl fun i _ => congrArg₂ (· + ·)
      ((stable_abs d ct β h symm (2*i+1)).kept U V) ((stable_abs d ct β h symm (2*i)).kept U V)
  intro j U
  simp only [width,ContinuousMap.sum_apply,load,ContinuousMap.add_apply]
  exact sum_congr rfl fun i _ => congrArg₂ (· + ·)
    ((stable_abs d ct β h symm (2*i+1)).fix j U) ((stable_abs d ct β h symm (2*i)).fix j U)

theorem load_nonneg (K : ℕ → Bool) (b j : ℕ) (U : Field G N) :
    0 ≤ load d ct β K b j U := add_nonneg (abs_nonneg _) (abs_nonneg _)

theorem width_nonneg (K : ℕ → Bool) (b m : ℕ) (U : Field G N) :
    0 ≤ width d ct β K b m U := by
  rw [width,ContinuousMap.sum_apply]
  exact sum_nonneg fun j _ => load_nonneg d ct β K b j U

variable {f : Obs G N} (hf : Kept d (walls b 0) f)
include h hf symm

theorem send_jump (j l : ℕ) (U : Field G N) :
    send d ct β K b f l (flip d ((2*j+1)*b) U) - send d ct β K b f l (flip d (2*j*b) U) =
      (if l = 2*j+1 then changeAt d ct β K b l U * f U else 0) -
      (if l = 2*j then changeAt d ct β K b l U * f U else 0) := by
  let t := fun i => flip (G := G) d (i*b)
  let r := ratio d ct β K (l*b)
  have a (i : ℕ) : send d ct β K b f l (t i U) =
      r U * f (t i (t l U)) + (if l=i then changeAt d ct β K b l U * f U else 0) := by
    change r (t i U) * f (t l (t i U)) = _
    rcases eq_or_ne l i with e|e
    · subst i
      change r (t l U) * f (t l (t l U)) = r U * f (t l (t l U)) +
        (if l=l then (r (t l U) - r U)*f U else 0)
      rw [if_pos rfl,show t l (t l U) = U from Fold.flip_flip _ _ _]
      ring
    have p : r (t i U) = r U := ratio_other d ct β K symm (h.keep l) (h.keep i)
      (fun he => e (Nat.eq_of_mul_eq_mul_right h.pos he)) U
    rw [if_neg e,p,add_zero,show t l (t i U) = t i (t l U) from flip_comm _ _ _ _]
  have same : f (t (2*j+1) (t l U)) = f (t (2*j) (t l U)) :=
    same_flips d b h.pos hf (j := 2*j+1) (k := 2*j) (fun _ => by omega) _
  rw [a,a,same,add_sub_add_left_eq_sub]

#print axioms width_stable
#print axioms send_jump
end ObliqueWilson.Wave
