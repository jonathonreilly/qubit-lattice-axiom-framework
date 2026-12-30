import WilsonClosedMean
import WilsonClosedCost

/-!
A gauge-invariant, turn-odd obstruction to the sitewise estimate.
The cost after an update is tested on a specific set of origins
on which the input depends only on the links out of 0.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Local.Star.Closed
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (unit : G.normalizedRealTrace 1 = 1)
  (symm : SymmTrace G) (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1)
  (cy : Cyclic G) (z : G.Carrier)
  (rev : ∀ g, G.normalizedRealTrace (z*g) = -G.normalizedRealTrace g)

def patch (N : ℕ) [NeZero N] := univ.filter (zone (N := N))

theorem inexpensive (size : 4 ≤ N) :
    (∑ x ∈ patch N, raised (nbr 0) 0 bill x) ≤ 1/4 := by
  have eq : (∑ x ∈ patch N, raised (nbr 0) 0 bill x) =
      ∑ x ∈ patch N, raised (nbr 0) 0 singleSite x := by
    apply sum_congr rfl
    intro x hx
    simp only [raised,bill,if_pos (mem_filter.mp hx).2,if_pos (zone_zero size)]
  rw [eq]
  refine le_trans ?_ (small_total N)
  apply sum_le_sum_of_subset_of_nonneg (subset_univ _)
  intro x _ _
  unfold raised singleSite
  split_ifs <;> norm_num

include ct unit symm tr cy rev in
theorem conditional (size : 4 ≤ N) {β : ℝ} (large : cutoff G ≤ β)
    {c : Site N → ℝ} (o : Osc (avg 0 β (input (G := G))) c) :
    3/2 < ∑ i ∈ patch N, c i := by
  have e := restricted o (patch N)
    (U := data (G := G) z 1) (V := data (G := G) z z) (by
      intro x hx
      have ne : ¬zone x := fun a => hx (mem_filter.mpr ⟨mem_univ _,a⟩)
      funext j
      simp [data,ne])
  obtain ⟨a,b⟩ := means cy z rev size β
  rw [a,b] at e
  have l := pinned ct unit symm tr (0 : Site N) (by omega) large
  linarith only [l,(abs_le.mp e).2]

include ct unit symm tr cy rev in
theorem obstruction (size : 4 ≤ N) {β : ℝ} (large : cutoff G ≤ β)
    {f : Field G N → ℝ} (hf : Continuous f)
    (keep : ∀ U, avg 0 β f U = avg 0 β input U)
    {c : Site N → ℝ} (o : Osc f c) : 3/2 < ∑ i ∈ patch N, c i := by
  have e := restricted_avg ct β 0 hf o (patch N)
    (mem_filter.mpr ⟨mem_univ _,zone_zero size⟩)
    (U := data (G := G) z 1) (V := data (G := G) z z) (by
      intro x hx
      have ne : ¬zone x := fun a => hx (mem_filter.mpr ⟨mem_univ _,a⟩)
      funext j
      simp [data,ne])
  obtain ⟨a,b⟩ := means cy z rev size β
  rw [keep,keep,a,b] at e
  have l := pinned ct unit symm tr (0 : Site N) (by omega) large
  linarith only [l,e]

open Overlap.Two

theorem su_two (size : 4 ≤ N) {β : ℝ} (large : cutoff selectedGauge ≤ β) :
    let F := input (G := selectedGauge) (N := N)
    Continuous F ∧ (∀ h U, F (gauge h U) = F U) ∧ (∀ U, F (turn U) = -F U) ∧
    Osc F bill ∧
    (∀ c, Osc (avg 0 β F) c → 3/2 < ∑ i ∈ patch N, c i) ∧
    (∀ f : Field selectedGauge N → ℝ, Continuous f → (∀ U, avg 0 β f U = avg 0 β F U) →
      ∀ c, Osc f c → 3/2 < ∑ i ∈ patch N, c i) ∧
    ¬ Osc (update 0 β F) (raised (nbr 0) 0 bill) := by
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
  have b : ∀ g, |selectedGauge.normalizedRealTrace g| ≤ 1 := su_bound 2 le_rfl
  have y : Cyclic selectedGauge := su_cyclic 2 le_rfl
  have h : SymmTrace selectedGauge := su_symm 2 le_rfl
  have c := cont (N := N) t
  refine ⟨c,fixed y,exchange,initial size b,(fun _ => conditional t e h b y _ a size large),
    fun _ q k _ =>
    obstruction t e h b y _ a size large q k,?_⟩
  intro o
  have l := obstruction t e h b y _ a size large (update_cont _ _ t c) (preserved t _ _ c) o
  linarith only [l,inexpensive size]

#print axioms inexpensive
#print axioms conditional
#print axioms obstruction
#print axioms su_two
end ObliqueWilson.Local.Star.Closed
