import WilsonPlaneInterior

/-! The expected log of the full Wilson weight costs only the
surface area under all the resamplings together. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Patch
open Fold Wave Split Strip Junction

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
variable {ct : Continuous G.normalizedRealTrace} {β : ℝ}
  [IsProbabilityMeasure (law G N β)] (Q : Plan ct N β)
variable (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1)
include tr

theorem face_range (p : Face N) : 0 ≤ Q.val (plaquette ct p) ∧ Q.val (plaquette ct p) ≤ 2 := by
  have e (U : Field G N) : 0 ≤ plaquette ct p U ∧ plaquette ct p U ≤ 2 := by
    rcases p with ⟨⟨x,a,b⟩,h⟩
    simp only [plaquette,ContinuousMap.coe_mk,YangMills.Wilson.energy]
    have v := abs_le.mp (tr (U x a * U (x + Pi.single a 1) b *
      (U (x + Pi.single b 1) a)⁻¹ * (U x b)⁻¹))
    constructor <;> linarith
  have a := Q.order (f:=0) (g:=plaquette ct p) (fun U => (e U).1)
  have b := Q.order (g:=(2:ℝ) • (1 : Obs G N)) (f:=plaquette ct p) (fun U => by
    simpa only [ContinuousMap.smul_apply,smul_eq_mul,ContinuousMap.one_apply,mul_one]
      using (e U).2)
  rw [map_zero] at a
  rw [map_smul,Q.mass,smul_eq_mul,mul_one] at b
  exact ⟨a,b⟩

def work (ct : Continuous G.normalizedRealTrace) (N : ℕ) [NeZero N] (β : ℝ) :=
  logs (wt (N:=N) ct β) (fun _ => Real.exp_pos _)

theorem surface {n q : ℕ} (fit : n+2 ≤ N) (sw : Swept Q (n+1) q) :
    expect β (work ct N β) - Q.val (work ct N β) ≤ 512 * |β| * ((n:ℝ)+1)^3 := by
  let d := fun p : Face N => β*(Q.val (plaquette ct p) - expect β (plaquette ct p))
  have e : work ct N β = (-β) • ∑ p, plaquette (N:=N) ct p := by
    ext U
    simp only [work,logs,wt,ContinuousMap.coe_mk,weight,Real.log_exp,ContinuousMap.smul_apply,
      ContinuousMap.sum_apply,plaquette,smul_eq_mul,action]
  have v : expect β (work ct N β) - Q.val (work ct N β) = ∑ p, d p := by
    rw [e,map_smul,map_sum,map_smul,map_sum,smul_eq_mul,smul_eq_mul]
    simp only [d,← mul_sum, sum_sub_distrib]
    ring
  have b (p : Face N) : d p ≤ |β| * 2 := by
    have a := face_range Q tr p
    have c : 0 ≤ expect β (plaquette ct p) ∧ expect β (plaquette ct p) ≤ 2 :=
      face_range (original ct β) tr p
    apply (le_abs_self _).trans
    unfold d
    rw [abs_mul]
    exact mul_le_mul_of_nonneg_left (abs_le.mpr ⟨by linarith,by linarith⟩) (abs_nonneg _)
  rw [v,← sum_subset (subset_univ (boundary N n)) (fun p _ h => by
    simp only [d,sw.stable _ (untouched ct fit p h),sub_self,mul_zero])]
  apply (sum_le_sum (fun p _ => b p)).trans
  rw [sum_const,nsmul_eq_mul]
  have c : ((boundary N n).card:ℝ) ≤ 256*((n:ℝ)+1)^3 := by exact_mod_cast area_bound n fit
  linarith only [mul_le_mul_of_nonneg_right c (abs_nonneg β)]

#print axioms face_range
#print axioms surface
end ObliqueWilson.Time.Information.Patch
