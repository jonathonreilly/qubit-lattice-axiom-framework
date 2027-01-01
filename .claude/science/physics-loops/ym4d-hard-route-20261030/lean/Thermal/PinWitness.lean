import Thermal.PinIndependent

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
open Kernel Wilson.Periodic
variable {R : Box} {β : ℝ} {n t : ℕ}
variable {k : PairFn (Slice R)}
variable {ι : Type} [Fintype ι] {f g : ι → C(Slice R,ℝ)}

theorem pin_left_test (t r : ℕ) (f : C(Slice R,ℝ)) (pf : ∀ x, 0 < f x) :
    pinTest (N := sides (t+t+2) R) (fun x => ribbonHeight (pinMid t t) x ≤ r)
      (pinLeft t f) :=
  pin_slice_test _ R _ _ (fun x h => (pin_height_mid R t x h).trans_le (Nat.zero_le _)) f pf

theorem pin_right_test (t : ℕ) {l d : ℕ} (hs : l+d ≤ t+1)
    (g : C(Slice R,ℝ)) (pg : ∀ x, 0 < g x) :
    pinTest (N := sides (t+t+2) R) (fun x => l+d ≤ ribbonHeight (pinMid t t) x)
      (pinRight t g) :=
  pin_slice_test _ R _ _ (fun x h => hs.trans_eq (pin_height_last R t x h).symm) g pg

theorem pin_witness [Nonempty ι] (hb : 0 < β) (t : ℕ) (s : List (Edge R)) (δ : ℝ)
    (pf : ∀ i x, 0 < f i x) (pg : ∀ i y, 0 < g i y)
    (h : ∀ x y, Real.exp (-δ) * pinLikelihood (cylinder β R t) (cylinder_strict β R t) (x,y)
      ≤ ∑ i, f i x * g i y ∧ ∑ i, f i x * g i y ≤ Real.exp (2*δ) *
        pinLikelihood (cylinder β R t) (cylinder_strict β R t) (x,y)) :
    boundaryInfo β t s ≤ pinScore β (fun i => pinLeft t (f i)) (fun i => pinRight t (g i)) + 3*δ := by
  let N := sides (t+t+2) R
  let F := fun i => pinLeft t (f i)
  let G := fun i => pinRight t (g i)
  let H := pinLikelihood (cylinder β R t) (cylinder_strict β R t)
  have hF (i) := pin_left_test t 0 (f i) (pf i)
  have hG (i) := pin_right_test t (l := 0) (d := 0) (by omega) (g i) (pg i)
  have hu := pin_independent hb t δ (f := f) (g := g) fun x y => (h x y).2
  have ht : 0 < ∑ i, wilsonMean β (F i) * wilsonMean β (G i) :=
    Finset.sum_pos (fun i _ => mul_pos (pin_mean_pos β (hF i).1 (hF i).2.1)
      (pin_mean_pos β (hG i).1 (hG i).2.1)) Finset.univ_nonempty
  have hs := Real.log_le_log ht hu
  rw [Real.log_exp] at hs
  have hp : ∀ U, 0 < pinPair F G U :=
    pin_pair_pos (fun i => (hF i).2.1) (fun i => (hG i).2.1)
  have cp := (pin_pair_cont (F := F) (G := G) (fun i => (hF i).1)
    (fun i => (hG i).1)).log (fun U => (hp U).ne')
  have a (U : Config N) : 0 < H (pinEnds t R U) := pin_likelihood_pos (cylinder_strict β R t) _
  have ca : Continuous (fun U => Real.log (H (pinEnds t R U))) := (H.continuous.comp (pin_ends_cont t R)).log (fun U => (a U).ne')
  have hl := pin_wilson_order (f := fun U => -δ + 1 * Real.log (H (pinEnds t R U)))
    β (continuous_const.add (ca.const_mul 1)) cp fun U => by
      have hw := Real.log_le_log (mul_pos (Real.exp_pos (-δ)) (a U))
        (h (pinEnds t R U).1 (pinEnds t R U).2).1
      rw [Real.log_mul (Real.exp_pos _).ne' (a U).ne',Real.log_exp] at hw
      rw [one_mul]
      exact hw
  rw [ribbon_affine β (-δ) 1 ca] at hl
  refine (pin_boundary_test hb t s).trans ?_
  change wilsonMean β (fun U => Real.log (H (pinEnds t R U))) ≤ pinScore β F G + _
  rw [pinScore]
  linarith only [hl,hs]

#print axioms pin_left_test
#print axioms pin_right_test
#print axioms pin_witness
end
end GapChain.Thermal
