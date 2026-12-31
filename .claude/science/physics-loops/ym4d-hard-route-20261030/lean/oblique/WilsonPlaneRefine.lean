import WilsonPlaneFine

/-! Uniform finite-volume estimate. The explicit sum of weights
remains outside the arbitrarily small factor. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Curvature
open Fold Wave ObliqueWilson.Time.Dyadic
open SlabEnergy

variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)
  (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1) (unit : G.normalizedRealTrace 1 = 1)

include s cy tr unit

theorem refine_grid {ε : ℝ} (ep : 0 < ε) :
    ∃ (B : ℝ) (J : ℕ), ∀ (c : Cutoff) {m : ℕ} (h : room c (m+1)),
      B ≤ c.beta → J ≤ shell c 0 → missed c ct m ≤ mass m * (ε * allowance ct c h) := by
  obtain ⟨B,J,x⟩ := fine ct s cy tr unit (show 0 < ε/4 by positivity)
  refine ⟨B,J,?_⟩
  intro c m h b j
  unfold missed measured mass
  rw [← sum_sub_distrib,sum_mul]
  refine sum_le_sum ?_
  intro i hi
  obtain ⟨lo,up⟩ := mem_Ico.mp hi
  rw [← mul_sub]
  apply mul_le_mul_of_nonneg_left _ (U_nn (by omega))
  have a : Ready (Dyadic.half c) (atTime c (i-1)) :=
    ⟨early c (by omega),by have := space c h (by omega : i-1 ≤ 2^m+1); omega⟩
  have d : Ready (Dyadic.half c) (atTime c (i+1)) :=
    ⟨early c (by omega),by have := space c h (by omega : i+1 ≤ 2^m+1); omega⟩
  have mid : atTime c (i-1) + atTime c (i+1) = 2*atTime c i := by
    unfold atTime
    rw [← Nat.add_mul,show i-1+(i+1)=2*i by omega,Nat.mul_assoc]
  have e := formula ct c.beta s cy (period_eq c) a d
  rw [mid] at e
  refine e.le.trans ((SlabEnergy.split ct c.beta _ _ _).trans ?_)
  linarith only [x c h b j (i-1) (by omega) (by omega),x c h b j (i+1) (by omega) (by omega)]

variable {ι : Type*} (u : ι → Cutoff) (l : Filter ι) (w : ι → ℝ)

omit s cy tr unit in
theorem allowance_le {m : ℕ} {c : Cutoff} (h : room c (m+1)) {A B t : ℝ} (bp : 0 ≤ B)
    (data : t^2 * sample c G 1 ≤ A)
    (cost : t^2 * (quarter c (available c h)).cost ct c.beta ≤ length c * B) :
    t^2 * allowance ct c h ≤ 16 * index m * B + A := by
  rw [allowance,mul_add,← mul_div_assoc]
  refine add_le_add ?_ data
  apply (div_le_iff₀ (Nat.cast_pos.mpr (many c h).1)).mpr
  have k : (length c:ℝ) ≤ 16 * (index m:ℝ) * multiples c m := by exact_mod_cast (many c h).2
  linarith only [cost,mul_le_mul_of_nonneg_right k bp]

theorem vanishing_loss {m : ℕ}
    (fineMesh : Tendsto (fun i => shell (u i) 0) l atTop)
    (cold : Tendsto (fun i => (u i).beta) l atTop)
    (enough : ∀ᶠ i in l, room (u i) (m+1))
    {K : ℝ} (kp : 0 ≤ K)
    (bd : ∀ᶠ i in l, ∀ h : room (u i) (m+1), w i^2 * allowance ct (u i) h ≤ K) :
    Tendsto (fun i => w i^2 * missed (u i) ct m) l (nhds 0) := by
  apply tendsto_order.2
  constructor
  · intro x hx
    filter_upwards [enough] with i hi
    exact hx.trans_le (mul_nonneg (sq_nonneg _) (missed_nn (u i) ct s cy hi))
  intro x hx
  have mn := mass_nn m
  let ε := x/(mass m*K+1)
  have ep : 0 < ε := by unfold ε; positivity
  have e : ε * (mass m*K+1) = x := div_mul_cancel₀ _ (by positivity)
  obtain ⟨B,J,r⟩ := refine_grid ct s cy tr unit ep
  filter_upwards [enough,bd,cold.eventually (eventually_ge_atTop B),
    fineMesh.eventually (eventually_ge_atTop J)] with i h d b j
  linarith only [ep,e,mul_le_mul_of_nonneg_left (d h) (mul_nonneg mn ep.le),
    mul_le_mul_of_nonneg_left (r (u i) h b j) (sq_nonneg (w i))]

#print axioms refine_grid
#print axioms allowance_le
#print axioms vanishing_loss
end ObliqueWilson.Time.Curvature
