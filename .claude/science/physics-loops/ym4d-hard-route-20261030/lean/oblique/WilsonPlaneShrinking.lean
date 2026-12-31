import WilsonPlaneSchedule

/-! Uniform in the outer volume. Even after amplification by
K^k the local patch recovers the two-wall prediction of each
specified nonscalar SU(2) coordinate on the first layer. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Tangent
open Fold Wave Information Information.Junction Information.Patch Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N]
open Filter

variable (L : ℕ) [NeZero L] (h : 1 < L) (K : ℕ → ℕ) (g : ℕ → ℝ)
  (up : Tendsto K atTop atTop) {a : ℝ} (ap : 0 < a)
  (scaling : Tendsto (fun j => g j ^ 2 * (K j : ℝ) * Real.log (L:ℝ)) atTop (nhds a))

include h up ap scaling in
theorem shrinking_patch (k : ℕ) {ε : ℝ} (ep : 0 < ε) :
    ∀ᶠ j in atTop,
      (radius k (K j) : ℝ)/(L:ℝ)^(K j) < ε ∧
      ∀ m : ℕ, ∃ W : Slab (siteCount L m (K j)), W.a = 5 ∧ W.opposed ∧
      ∀ i : Fin 4, ∀ hi : i < 2, ∀ c : Fin 3,
        let β := (g j ^ 2)⁻¹
        let u := (K j:ℝ)^k • component c i (siteCount L m (K j)) hi
        energyOf β (residue β W (radius k (K j)) u) < ε := by
  obtain ⟨b,u⟩ := linear_beta L h K g up ap scaling
  have v := (shrinking L k h).comp up
  filter_upwards [u,up.eventually (eventually_ge_atTop 3),
    v.eventually (gt_mem_nhds (lt_min ep zero_lt_one)),
    ((error_limit b).comp up).eventually (gt_mem_nhds ep)] with j lin high r e
  change (radius k (K j):ℝ)/(L:ℝ)^(K j) < min ε 1 at r
  refine ⟨(lt_min_iff.mp r).1,fun m => ?_⟩
  have y := (div_lt_one (by positivity : 0 < (L:ℝ)^(K j))).mp (lt_min_iff.mp r).2
  have w : radius k (K j) < L^(K j) := by exact_mod_cast y
  have t := growth k (K j) high
  obtain ⟨W,l,op⟩ := make_slab L m (K j) (by unfold radius at w; omega) h
  refine ⟨W,l,op,fun i hi c => ?_⟩
  let β := (g j ^ 2)⁻¹
  let f := component c i (siteCount L m (K j)) hi
  let R := residue β W (radius k (K j))
  have fit : 2*size k (K j)+3 < siteCount L m (K j) := by
    have z := w.trans_le (pow_le_pow_right₀ h.le (by omega : K j ≤ m+K j))
    unfold siteCount
    unfold radius at z
    omega
  have p : energyOf β (R f) ≤ 18 * price β (size k (K j)) := by
    have q := component_bound c β lin.1 W l op i hi t fit
    rw [mul_assoc] at q
    exact q
  change energyOf β (R ((K j:ℝ)^k • f)) < ε
  rw [map_smul,show energyOf β ((K j:ℝ)^k • R f) = ((K j:ℝ)^k)^2 * energyOf β (R f)
    from (Wave.square (law G _ β)).scale _ _,← pow_mul,Nat.mul_comm k 2]
  apply lt_of_le_of_lt (mul_le_mul_of_nonneg_left p (by positivity)) _
  rw [mul_left_comm]
  exact lt_of_le_of_lt (mul_le_mul_of_nonneg_left (poly_estimate k _ high lin.1 lin.2)
    (by norm_num : (0:ℝ) ≤ 18)) e

#print axioms shrinking_patch
end ObliqueWilson.Time.Tangent
