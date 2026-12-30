import WilsonScreenExpansion
import WilsonTransverse

/-!
At a fixed physical endpoint, a nonzero matched pair rules out
both a negligible residual and negligible absolute contributions
after the single-visit discounts. The number of terms can vary.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response.Screen
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ)
attribute [local instance] countable prob
open StressCharge Filter Topology Wave.Band Wave.Band.Transverse

def discount (β : ℝ) (k : ℕ) := 2*Real.exp (-(3/140)*gapStep β*k)

variable {ι : Type*} (I : Finset ι) (a : ι → ℝ) (u : ι → Obs G N)
  (D : ι → Finset (Face N)) (d : Depth N) (z : ℕ)

def admissible :=
  ∀ i ∈ I, spaced (D i) ∧ ∀ p ∈ D i, d.r p.val.1 < z ∧ singleVisit p (u i)

theorem tariff (hn : 2 ≤ N) {t : ℕ} (le : t ≤ z) (ok : admissible I u D d z) :
    powerAt d β G z ≤ billAt β I a u (fun i => discount β (D i).card) d t := by
  apply expansion β I a u _ d t z le (fun i _ => by unfold discount; positivity)
  intro i hi
  let g := Wave.probe d ct β z
  obtain ⟨sep,h⟩ := ok i hi
  have off (p : Face N) (hp : p ∈ D i) : outside p g :=
    outside_kept p d (tailMask z) (predict_keep d β z)
      (by simp [tailMask,not_le.mpr (h p hp).1])
  have k := long_word β hn sep (fun p hp => (h p hp).2) off
  have eq (n : ℕ) : discount β n ^ 2 = 4 * Real.exp (-(3/70)*gapStep β*n) := by
    rw [discount,mul_pow,sq (Real.exp _),← Real.exp_add]
    congr 1
    · norm_num
    congr 1
    ring
  rw [eq]
  simp only [sq] at k ⊢
  exact k

variable {α κ : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (v : κ → Cutoff) (l : Filter κ) (w : κ → ℝ)
  (space : ∀ k, ∀ᶠ i in l, room (v i) k) (axis : matched p G v l w)

include axis space in
theorem minimum (k : ℕ) {b : ℝ} (lt : b < (p.u (R (k+8))).pair 0 0) :
    ∀ᶠ i in l, let c := v i
               let d := Fold.box (periodN c)
               ∀ (I : Finset ι) (a : ι → ℝ) (u : ι → Obs G (periodN c))
                 (D : ι → Finset (Face (periodN c))) (t : ℕ), t ≤ shell c k →
                 admissible I u D d (shell c k) →
                 b < w i^2 * billAt c.beta I a u (fun j => discount c.beta (D j).card) d t := by
  filter_upwards [(axis k).eventually (lt_mem_nhds lt),space k] with i h r
  dsimp only
  intro J coeff f sets t le ok
  have hn : 2 ≤ periodN (v i) := by
    change 2 ≤ 2*(v i).L^((v i).m+(v i).K)
    have : 0 < (v i).L^((v i).m+(v i).K) := pow_pos (NeZero.pos _) _
    omega
  exact h.trans_le (mul_le_mul_of_nonneg_left
    (((le_abs_self _).trans (lattice _ ct _ r)).trans
      (tariff (v i).beta J coeff f sets _ _ hn le ok)) (sq_nonneg _))

#print axioms tariff
#print axioms minimum
end ObliqueWilson.Response.Screen
