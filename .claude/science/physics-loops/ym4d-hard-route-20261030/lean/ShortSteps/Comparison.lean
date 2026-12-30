import Freeze
import LinkModel
import Smooth

namespace GapChain.ShortSteps
open Filter Wilson
noncomputable section

theorem star_box (β : ℝ) {R : Box} (hv : R.Valid) {t : ℕ} (ht : 3 ≤ t) :
    starZ β (sides t R) = parityZ β (sites R*t) := by
  have hc : Fintype.card (Site (sides t R)) = sites R*t := by
    unfold Site
    rw [Fintype.card_pi]
    simp only [Fintype.card_fin, Fin.prod_univ_four]
    change t*R.x*R.y*R.z = R.x*R.y*R.z*t
    ring
  have hp : 0 < Fintype.card (Site (sides t R)) := by
    rw [hc]
    unfold sites
    obtain ⟨_,_,_⟩ := hv
    positivity
  rw [star_eq β hp, hc]

theorem star_trace {β : ℝ} (hb : 0 ≤ β) {R : Box} (hv : R.Valid) {t : ℕ} (ht : 3 ≤ t) :
    ((parityTorus hb).spectrum R).weight t = starZ β (sides t R) := by
  rw [star_box β hv ht]
  exact parity_weight hb _ (by omega)

def starRatio (n : ℕ) (β : ℝ) : ℝ :=
  2*Real.log (starZ β (sides n (cube (2*n)))) - Real.log (starZ β (sides (2*n) (cube (2*n))))

theorem star_response {n : ℕ} (hn : 3 ≤ n) {β : ℝ} (hb : 0 < β) :
    ∃ d, HasDerivAt (starRatio n) d β ∧ 0 ≤ d ∧ d ≤ 24 := by
  have hv : (cube (2*n)).Valid := ⟨by change 3 ≤ 2*n; omega,
    by change 3 ≤ 2*n; omega, by change 3 ≤ 2*n; omega⟩
  have hp : 0 < sites (cube (2*n))*n := by unfold sites cube; dsimp; positivity
  obtain ⟨d,hd,hlo,hhi⟩ := contrast_deriv hb.le hp
  refine ⟨d,hd.congr_of_eventuallyEq ?_,hlo,hhi⟩
  filter_upwards [lt_mem_nhds hb] with b hb'
  unfold starRatio
  rw [star_box b hv hn,star_box b hv (by omega),contrast_eq _ (le_of_lt hb'),
    show sites (cube (2*n))*(2*n) = 2*(sites (cube (2*n))*n) by ring]

/-- A positive, local sign law with an exact torus spectrum, bounded
response, and failure of the ordinary test on the entire physical
window. No implication about the Wilson integrals goes the other way. -/
theorem star_failure {L : ℕ} (hL : 2 ≤ L) {K : ℕ → ℕ} (hK : StrictMono K)
    {β : ℕ → ℝ} (hc : Tendsto (fun j => β j / ((K j:ℝ)*Real.log L)) atTop
      (nhds (11 / (3*Real.pi^2)))) (A : ℕ) (B : ℝ) :
    ∀ᶠ j in atTop, ∀ a, 0 ≤ a → β j-B ≤ a → ∀ n, 3 ≤ n → n ≤ A*L^(K j) →
      (23/22)*starZ a (sides (2*n) (cube (2*n))) < starZ a (sides n (cube (2*n)))^2 := by
  filter_upwards [no_seed hL hK hc A B] with j hj
  intro a ha hb n hn hs
  have hv : (cube (2*n)).Valid := ⟨by change 3 ≤ 2*n; omega,
    by change 3 ≤ 2*n; omega, by change 3 ≤ 2*n; omega⟩
  have h := hj a ha hb n hn hs
  unfold passes at h
  rw [star_trace ha hv hn, star_trace ha hv (by omega), show (1:ℝ)+1/22 = 23/22 by norm_num] at h
  exact lt_of_not_ge h

#print axioms star_box
#print axioms star_trace
#print axioms star_response
#print axioms star_failure
end
end GapChain.ShortSteps
