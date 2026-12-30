import WilsonTimeCross
import WilsonTimeDrop

/-!
A quantitative periodic correction valid at every real β. The
coefficient per step is strictly below one at finite N, with no
claim of uniformity as the transverse volume grows.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time
open Fold Wave

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)
  (β : ℝ) [IsProbabilityMeasure (law G N β)]
  (tr : ∀ x, |G.normalizedRealTrace x| ≤ 1)

include ct tr

theorem raw (L : Slab N) : powerAt L.depth β G 3 ≤ 16 := by
  let μ := law G N β
  let u := pred ct β L
  let f := src ct N
  have e : test μ u f = (square μ).q u :=
    (pred_test ct β L u (predict_keep _ _ _)).symm
  rw [← pred_power ct β L]
  refine (min_square μ f u e).trans ?_
  have b := integral_mono (mul_int μ f f) (integrable_const (16:ℝ))
    (show (fun U => f U * f U) ≤ fun _ => (16:ℝ) from fun U => by
      have h : |f U| ≤ 4 := Local.mark_max tr 0 U
      change f U * f U ≤ 16
      nlinarith [sq_abs (f U),abs_nonneg (f U)])
  change (∫ U, f U * f U ∂μ) ≤ 16
  simpa only [integral_const,probReal_univ,one_smul] using b

theorem iterate (K L : Slab N) (a : K.a = L.a) (b : K.b < L.b)
    (n : ℕ) (fits : L.b + n + 3 ≤ N) :
    powerAt L.depth β G 3 - powerAt K.depth β G 3 ≤
      (1-share N β)^n * (16 - powerAt K.depth β G 3) := by
  induction n generalizing L with
  | zero =>
    rw [pow_zero,one_mul]
    exact sub_le_sub (raw ct β tr L) le_rfl
  | succ n ih =>
    let J : Slab N := ⟨L.a,L.b+1,L.left,by have := L.span; omega,by omega⟩
    have first := far_drop ct β tr K L J a rfl b (Nat.lt_succ_self _)
    have rest := ih J a (show K.b < L.b+1 by omega) (show L.b+1+n+3 ≤ N by omega)
    rw [pow_succ',mul_assoc]
    exact first.trans (mul_le_mul_of_nonneg_left rest (sub_nonneg.mpr (share_range N β).2))

include s cy in
theorem Window.error (w : Window N) :
    let u := pred ct β w.short
    |test (law G N β) u (theta w.mid u) - pair G β (point (N := N) (4*w.a))| ≤
      (1-share N β)^(w.H-3*w.a-3) *
        (16 - pair G β (point (N := N) (2*w.a))) := by
  have t := Time.identity w.short ct s cy β w.antipodal
  change pair G β (point (N := N) (2*w.a)) = _ at t
  apply (w.correction ct s cy β).trans
  rw [t]
  apply iterate ct β tr w.short w.long rfl
  · have := w.start
    simp only [Window.short,Window.long]
    omega
  · have := w.fit
    have := w.period
    simp only [Window.long]
    omega

#print axioms raw
#print axioms iterate
#print axioms Window.error
end ObliqueWilson.Time
