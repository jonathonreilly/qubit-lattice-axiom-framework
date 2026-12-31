import WilsonSliceThermal

/-!
A conditional variational bound for a positive block weight.
The reference average is over fresh Haar fields. Expectations of
logarithms use the original periodic Wilson law.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time.Information
open Fold Wave Split

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)

def meanLog (β : ℝ) (f : Obs G N) := ∫ U, Real.log (f U) ∂law G N β

section
variable [IsProbabilityMeasure (law G N β)]

theorem log_integrable {f : Obs G N} (p : ∀ U, 0 < f U) :
    Integrable (fun U => Real.log (f U)) (law G N β) :=
  integrable _ (f.continuous.log fun U => (p U).ne')

theorem log_mul {f g : Obs G N} (p : ∀ U, 0 < f U) (q : ∀ U, 0 < g U) :
    meanLog β (f*g) = meanLog β f + meanLog β g := by
  simp only [meanLog,ContinuousMap.mul_apply,Real.log_mul (p _).ne' (q _).ne']
  exact integral_add (log_integrable β p) (log_integrable β q)

theorem log_compare {f g : Obs G N} (p : ∀ U, 0 < f U) (q : ∀ U, 0 < g U)
    (h : (∫ U, f U / g U ∂law G N β) ≤ 1) :
    meanLog β f ≤ meanLog β g := by
  let μ := law G N β
  have i : Integrable (fun U => f U / g U) μ :=
    integrable _ (f.continuous.div g.continuous fun U => (q U).ne')
  have a := integral_mono ((log_integrable β p).sub (log_integrable β q))
    (i.sub (integrable_const 1)) (fun U => by
      simpa only [Pi.sub_apply,Real.log_div (p U).ne' (q U).ne'] using
        Real.log_le_sub_one_of_pos (div_pos (p U) (q U)))
  simp only [Pi.sub_apply] at a
  rw [integral_sub (log_integrable β p) (log_integrable β q),integral_sub i (integrable_const 1)] at a
  exact sub_nonpos.mp (a.trans (by simpa [μ] using sub_nonpos.mpr h))
end

theorem Region.variational (A B : Region N) (le : A.sub B) (f : Obs G N)
    (hf : B.reads f) (p : ∀ U, 0 < f U) :
    meanLog β f - meanLog β (A.avg f) ≤ B.entropy ct β - A.entropy ct β := by
  let := probability (N := N) G ct β
  let ν := base G N
  let a := A.density ct β
  let b := B.density ct β
  let u := A.avg f
  have pa := A.pos ct β
  have pb := B.pos ct β
  have pu : ∀ U, 0 < u U := marginal_pos _ _ f.continuous p
  have ca : A.reads a := marginal_kept _ _ _
  have cb : B.reads b := marginal_kept _ _ _
  have cu : A.reads u := A.reads_avg f
  have x : Kept A.d A.k (fun U => a U / u U) := by
    intro U V
    simp only [ca U V,cu U V]
  let g := fun U => (f*a) U / (b*u) U
  have cg : Continuous g := (f*a).continuous.div (b*u).continuous
    fun U => (mul_pos (pb U) (pu U)).ne'
  have kg : Kept B.d B.k g := by
    intro U V
    simp only [g,ContinuousMap.mul_apply,hf U V,cb U V,
      A.reads_mono B le ca U V,A.reads_mono B le cu U V]
  have m : (∫ U, g U ∂law G N β) ≤ 1 := by
    rw [law_int ct,← marginal_int B.d B.k (weight_cont ct β) cg kg]
    have e (U) : b U * g U = f U * (a U / u U) := by
      simp only [g,ContinuousMap.mul_apply]
      rw [← div_div,← mul_div_assoc,mul_div_cancel₀ _ (pb U).ne',mul_div_assoc]
    change (∫ U, b U * g U ∂ν) / Split.Z G N β ≤ 1
    simp_rw [e]
    rw [← marginal_int A.d A.k f.continuous (f := fun U => a U / u U)
      (a.continuous.div u.continuous fun U => (pu U).ne') x]
    have t (U) : marginal A.d A.k f U * (a U / u U) = a U :=
      mul_div_cancel₀ _ (pu U).ne'
    simp_rw [t]
    have v := marginal_int A.d A.k (weight_cont ct β)
      (f := fun _ => (1:ℝ)) continuous_const (fun _ _ => rfl)
    simp only [mul_one] at v
    exact (div_le_one (Z_pos G ct N β)).mpr v.le
  have j := log_compare β (f:=f*a) (g:=b*u)
    (fun U => mul_pos (p U) (pa U)) (fun U => mul_pos (pb U) (pu U)) m
  rw [log_mul β p pa,log_mul β pb pu] at j
  change meanLog β f - meanLog β u ≤ meanLog β b - meanLog β a
  change meanLog β f + meanLog β a ≤ meanLog β b + meanLog β u at j
  linarith only [j]

#print axioms log_compare
#print axioms Region.variational
end ObliqueWilson.Time.Information
