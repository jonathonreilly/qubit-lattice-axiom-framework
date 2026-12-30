import WilsonMove
import WilsonWeakest

/-!
Charge the multiplier change against the loss for the product. The
margin is averaged on the even walls before testing the inequality.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
namespace Orbit

variable {b : ℕ} {K : ℕ → Bool} (h : Grid K b) (symm : SymmTrace G)

def available (K : ℕ → Bool) (b n : ℕ) : Obs G N :=
  let a := weakest d ct β symm K b (2*n+1)
  project d (walls b 0) ct β (a*a)

variable [IsProbabilityMeasure (law G N β)]
include h

theorem with_margin {x : Obs G N} (hx : Kept d (walls b 0) x)
    (n : ℕ) (odd : ∀ U, x (flip d (2*n*b) U) = -x U) :
    let μ := law G N β
    let B := compress d ct β b 1
    8 * test μ (B x) (B x) + test μ (x*x) (available d ct β symm K b n) ≤
      8 * test μ x x := by
  let μ := law G N β
  let B := compress d ct β b 1
  let a := weakest d ct β symm K b (2*n+1)
  have e : B x = sweep d ct β b x := by
    unfold B
    rw [compress,pow_one,Module.End.mul_apply,fixed d ct β hx]
  have l := separation d ct β h symm hx (project_kept d (walls b 1) ct β x) n odd
    (weakest_stable d ct β h symm (2*n+1)) (fun U => (margin_pos d ct β symm K b _ U).le)
    (fun U i v => margin_le d β K b _ U i (by omega))
  rw [energy d ct β hx,map_sub,← e] at l
  have q : test μ (x*x) (available d ct β symm K b n) = test μ (a*a*x) x := by
    rw [available,project_test d _ ct β _ _ (show Kept d (walls b 0) (x*x : Obs G N) from
      fun U V => by simp only [ContinuousMap.mul_apply,hx U V])]
    apply integral_congr_ae
    filter_upwards with U
    simp only [ContinuousMap.mul_apply,a]
    ring
  have r : test μ (B x) (B x) ≤ test μ x (B x) := by
    rw [compress_adj d ct β b 1]
    have t : B (B x) = compress d ct β b 2 x := by
      change compress d ct β b 1 (B x) = _
      rw [compress,pow_one,Module.End.mul_apply,fixed d ct β (compress_kept d ct β b 1 x)]
      rw [e,compress,Module.End.mul_apply,fixed d ct β hx,pow_two,Module.End.mul_apply]
    rw [t]
    exact compress_anti d ct β b x (by decide : 1 ≤ 2)
  dsimp only
  rw [q]
  linarith only [r,l]

def expense (K : ℕ → Bool) (b n : ℕ) (z : Obs G N) : Obs G N :=
  (8:ℝ) • shiftCost d ct β b z + (8:ℝ) • (z*z) - available d ct β symm K b n * (z*z)

theorem drift {g z : Obs G N} (hg : Kept d (walls b 0) g)
    (hz : Kept d (walls b 0) z) (n : ℕ)
    (odd : ∀ U, (z*g) (flip d (2*n*b) U) = -(z*g) U) :
    let μ := law G N β
    let B := compress d ct β b 1
    16 * test μ (z * B g) (z * B g) ≤ test μ (g*g) (expense d ct β symm K b n z) := by
  let μ := law G N β
  have k : Kept d (walls b 0) (z*g : Obs G N) :=
    fun U V => by simp only [ContinuousMap.mul_apply,hz U V,hg U V]
  have a := with_margin d ct β h symm k n odd
  have c := move d ct β b g z
  dsimp only at a c ⊢
  have e : test μ (g*g) (z*z) = test μ (z*g) (z*g) := by
    apply integral_congr_ae
    filter_upwards with U
    simp only [ContinuousMap.mul_apply]
    ring
  have p (v : Obs G N) : test μ (g*g) (v * (z*z)) = test μ ((z*g)*(z*g)) v := by
    apply integral_congr_ae
    filter_upwards with U
    simp only [ContinuousMap.mul_apply]
    ring
  rw [expense,map_sub,map_add,map_smul,map_smul,smul_eq_mul,smul_eq_mul,e,p]
  linarith only [a,c]

#print axioms with_margin
#print axioms drift
end Orbit
end ObliqueWilson.Wave
