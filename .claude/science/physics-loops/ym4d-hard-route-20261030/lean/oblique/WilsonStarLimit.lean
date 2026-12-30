import WilsonStarOsc
import WilsonStarMove

/-!
A limitation of one-step estimates for all continuous inputs.
For SU(2), even turn-odd inputs can violate the site-oscillation
estimate used for small β. This test uses open links. A method
restricted to gauge-invariant functions requires a separate test.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Local.Star
open Fold

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (unit : G.normalizedRealTrace 1 = 1)
  (symm : SymmTrace G) (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1)
  (cy : Cyclic G) (z : G.Carrier)
  (rev : ∀ g, G.normalizedRealTrace (z*g) = -G.normalizedRealTrace g)

include ct unit symm tr cy rev in
theorem retained (size : 3 ≤ N) {β : ℝ} (large : cutoff G ≤ β)
    {f : Field G N → ℝ} (hf : Continuous f)
    (keep : ∀ U, avg 0 β f U = avg 0 β contrast U)
    {c : Site N → ℝ} (o : Osc f c) : 3/2 < ∑ i, c i := by
  obtain ⟨a,b,_⟩ := corners ct unit symm tr cy z rev size large
  have e := oscillation ct 0 β hf o (gauge (ends (G := G) z 0) 1)
    (gauge (sourceEnd (G := G) z) 1)
  rw [keep,keep] at e
  linarith only [a,b,e]

def singleSite (i : Site N) : ℝ := if i = 0 then 2 else 0

theorem small_total (N : ℕ) [NeZero N] :
    (∑ i : Site N, raised (nbr 0) 0 singleSite i) ≤ 1/4 := by
  have h (i : Site N) : raised (nbr 0) 0 singleSite i =
      if i ∈ nbr 0 then (2:ℝ)/200 else 0 := by
    by_cases e : i = 0
    · simp [raised,singleSite,e]
    · simp [raised,singleSite,e,Ne.symm e]
  simp only [h,← sum_filter,show univ.filter (fun j : Site N => j ∈ nbr 0) = nbr 0 by ext; simp,sum_const,nsmul_eq_mul]
  have a : ((nbr (0 : Site N)).card : ℝ) ≤ 25 := by exact_mod_cast count_nbr (0 : Site N)
  linarith only [a]

include ct unit symm tr cy rev in
theorem no_spread (size : 3 ≤ N) {β : ℝ} (large : cutoff G ≤ β) :
    ¬ Osc (update (0 : Site N) β (contrast (G := G))) (raised (nbr 0) 0 singleSite) := by
  intro o
  have c : Continuous (contrast (G := G) (N := N)) := by unfold contrast; fun_prop
  have m := retained ct unit symm tr cy z rev size large (update_cont _ _ ct c)
    (preserved ct _ _ c) o
  linarith only [m,small_total N]

open Overlap.Two

theorem su_two (size : 3 ≤ N) {β : ℝ} (large : cutoff selectedGauge ≤ β) :
    let F := contrast (G := selectedGauge) (N := N)
    Continuous F ∧ (∀ U, F (turn U) = -F U) ∧
    Osc F singleSite ∧ (∑ i : Site N, singleSite i) = 2 ∧
    (∀ c : Site N → ℝ, Osc (avg 0 β F) c → 3 < ∑ i, c i) ∧
    ¬ Osc (update 0 β F) (raised (nbr 0) 0 singleSite) := by
  have : SecondCountableTopology selectedGauge.Carrier :=
    TopologicalSpace.secondCountableTopology_induced SU (Fin 2 → Fin 2 → ℂ) (fun g => g.val)
  have e : selectedGauge.normalizedRealTrace 1 = 1 := by
    refine (reTrace (1 : SU)).trans ?_
    change ((1 : Matrix (Fin 2) (Fin 2) ℂ) 0 0).re = 1
    simp
  have a : ∀ g : SU, selectedGauge.normalizedRealTrace (axes 0 false * g) =
      -selectedGauge.normalizedRealTrace g := by
    intro g
    rw [evaluate,reTrace]
    rfl
  have t : Continuous selectedGauge.normalizedRealTrace := su_cont 2 le_rfl
  have h : SymmTrace selectedGauge := su_symm 2 le_rfl
  have b : ∀ g, |selectedGauge.normalizedRealTrace g| ≤ 1 := su_bound 2 le_rfl
  have y : Cyclic selectedGauge := su_cyclic 2 le_rfl
  refine ⟨?_,odd,initial b,?_,fun _ => amplification t e h b y _ a size large,
    no_spread t e h b y _ a size large⟩
  · unfold contrast
    fun_prop
  · simp [singleSite]

#print axioms retained
#print axioms small_total
#print axioms no_spread
#print axioms su_two
end ObliqueWilson.Local.Star
