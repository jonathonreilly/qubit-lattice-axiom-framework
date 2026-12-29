import WilsonOrbit

/-!
Variance decomposition for successive weighted averages over
partial exchanges. A multiplier fixed by all exchanges is allowed.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
namespace Orbit
variable {K : ℕ → Bool} {b : ℕ} (h : Grid K b) (symm : SymmTrace G)

omit [SecondCountableTopology G.Carrier] in
theorem q_keep (K : ℕ → Bool) (b i : ℕ) : Kept d K (q (G := G) d β K b i) := by
  intro U V
  simpa only [factors,prod_singleton,q] using factors_keep d K β {i*b} U V

include ct symm in
theorem q_cont (K : ℕ → Bool) (b i : ℕ) : Continuous (q (G := G) d β K b i) :=
  (model d K ct symm β).q_cont _

variable {f : Field G N → ℝ} (cf : Continuous f) (kf : Kept d K f)

omit [SecondCountableTopology G.Carrier] in
include h kf in
theorem avg_keep (i : ℕ) : Kept d K (avg d β K b f i) := by
  induction i with
  | zero => exact kf
  | succ i ih =>
    intro U V
    have e := commute_sew d K (i*b) U V
    rw [Fold.shift,if_pos (h.keep i)] at e
    simp only [avg,ih U V,q_keep d β K b i U V,e,ih (flip d (i*b) U) (flip d (i*b) V)]

include cf ct symm in
theorem avg_cont (K : ℕ → Bool) (b i : ℕ) : Continuous (avg d β K b f i) := by
  induction i with
  | zero => exact cf
  | succ i ih =>
    have c := ih.comp (flip_cont d (i*b))
    exact ((ih.add c).div_const 2).add ((q_cont d ct β symm K b i).mul ((ih.sub c).div_const 2))

include cf ct symm in
theorem loss_cont (K : ℕ → Bool) (b n : ℕ) : Continuous (loss d β K b f n) := by
  apply continuous_finsetSum
  intro i _
  have c := avg_cont d ct β symm cf K b i
  exact (continuous_const.sub ((q_cont d ct β symm K b i).pow 2)).mul
    (((c.sub (c.comp (flip_cont d (i*b)))).div_const 2).pow 2)

variable [IsProbabilityMeasure (law G N β)] {a : Obs G N} (ha : Stable d K b a)
include h ct symm cf kf ha

theorem variance (n : ℕ) :
    (∫ U, a U * (loss d β K b f n U + avg d β K b f n U ^ 2) ∂law G N β) =
    ∫ U, a U * f U ^ 2 ∂law G N β := by
  let μ := law G N β
  induction n with
  | zero => simp [loss,avg]
  | succ n ih =>
    let t := flip (G := G) d (n*b)
    let z := avg d β K b f n
    let g := fun U => a U * (z U ^ 2 - z (t U) ^ 2) / 2
    have c := avg_cont d ct β symm cf K b n
    have k := avg_keep d β h kf n
    have cg : Continuous g :=
      (a.continuous.mul ((c.pow 2).sub ((c.comp (flip_cont d (n*b))).pow 2))).div_const 2
    have kg : Kept d K g := by
      intro U V
      have e := commute_sew d K (n*b) U V
      rw [Fold.shift,if_pos (h.keep n)] at e
      simp only [g,z,t,ha.kept U V,k U V,e,k (flip d (n*b) U) (flip d (n*b) V)]
    have v : (∫ U, g U ∂μ) = ∫ U, g U * q d β K b n U ∂μ := by
      have l := fold_int d K ct symm β cg kg (s := {n*b})
        (by simpa only [mem_singleton,forall_eq] using h.keep n) (by
          simp only [mem_singleton,forall_eq]
          intro U
          simp only [g,t,ha.fix,Fold.flip_flip]
          ring)
      simpa only [factors,prod_singleton,q] using l
    have ig : Integrable g μ := cg.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
    have iq : Integrable (fun U => g U * q d β K b n U) μ :=
      (cg.mul (q_cont d ct β symm K b n)).integrable_of_hasCompactSupport
        (HasCompactSupport.of_compactSpace _)
    have ia : Integrable (fun U => a U * (loss d β K b f n U + z U^2)) μ :=
      (a.continuous.mul ((loss_cont d ct β symm cf K b n).add (c.pow 2))).integrable_of_hasCompactSupport
        (HasCompactSupport.of_compactSpace _)
    rw [← ih]
    conv => rhs; rw [← add_zero (∫ U, _ ∂law G N β),← sub_self (∫ U, g U ∂μ)]
    nth_rw 1 [v]
    have it : Integrable (fun U => g U * q d β K b n U - g U) μ := iq.sub ig
    rw [← integral_sub iq ig,← integral_add ia it]
    apply integral_congr_ae
    filter_upwards with U
    simp only [g,z,t,loss,sum_range_succ,avg,inc]
    ring

#print axioms variance
end Orbit
end ObliqueWilson.Wave
