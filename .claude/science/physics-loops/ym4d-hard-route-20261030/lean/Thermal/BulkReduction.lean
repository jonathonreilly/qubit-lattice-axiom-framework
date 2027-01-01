import Thermal.BulkCov
import Thermal.LiftBlockMean

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {o : Fin (N 0)} {E : Finset (Site N)} {r d : ℕ} {β w m : ℝ}
variable {f g : Config N → ℝ}

theorem bulk_overlap (β : ℝ) (E : Finset (Site N)) (o : Fin (N 0)) (r d : ℕ)
    (cf : Continuous f) (cg : Continuous g) :
    wilsonMean β (bulkMean β E o r d f * g) =
      wilsonMean β (bulkMean β E o r d f * bulkMean β E o r d g) := by
  have h : bulkMean β E o r d (bulkMean β E o r d f * g) =
      bulkMean β E o r d f * bulkMean β E o r d g := by
    funext U
    rw [Pi.mul_apply,bulkMean,bulk_extract,mul_div_assoc]
    rfl
  rw [← h,bulk_project β E o r d ((bulk_cont β E o r d cf).mul cg)]

theorem bulk_replace {B : Config N → ℝ} (hB : Continuous B)
    (hr : ∀ U, endRatio β E o r d U (B U))
    (hf : bulkReads (fun x => ribbonHeight o x ≤ r) f)
    (hg : bulkReads (fun x => r+d ≤ ribbonHeight o x) g)
    (cf : Continuous f) (cg : Continuous g) (pf : ∀ X, 0 < f X) (pg : ∀ X, 0 < g X)
    (bf : ∀ X, f X ≤ 1) (bg : ∀ X, g X ≤ 1) :
    let P := bulkMean β E o r d
    |wilsonCov β f g - wilsonCov β (P f) (P g)| ≤ 4*wilsonMean β B := by
  have he : wilsonMean β (fun X => 4 * B X) = 4 * wilsonMean β B := by
    simpa only [zero_add] using ribbon_affine β 0 4 hB
  dsimp only
  rw [cov_means,cov_means,bulk_project β E o r d cf,bulk_project β E o r d cg,
    sub_sub_sub_cancel_right,← he]
  change |wilsonMean β (f*g) - _| ≤ _
  rw [← bulk_project β E o r d (cf.mul cg)]
  exact mean_diff β (bulk_cont β E o r d (cf.mul cg))
    ((bulk_cont β E o r d cf).mul (bulk_cont β E o r d cg)) (hB.const_mul 4)
    (fun U => bulk_cov (hr U) hf hg cf cg pf pg bf bg)

/-- Replace each end by its conditional expectation on a separate
collar. The two conditional expectations share no links. -/
theorem bulk_two {D : Finset (Site N)} {s k : ℕ} {A B : Config N → ℝ}
    (hA : Continuous A) (hB : Continuous B)
    (h₁ : ∀ U, endRatio β E o r d U (A U)) (h₂ : ∀ U, endRatio β D o s k U (B U))
    (hsep : r+d < s)
    (hf : bulkReads (fun x => ribbonHeight o x ≤ r) f)
    (hg : bulkReads (fun x => s+k ≤ ribbonHeight o x) g)
    (cf : Continuous f) (cg : Continuous g) (pf : ∀ X, 0 < f X) (pg : ∀ X, 0 < g X)
    (bf : ∀ X, f X ≤ 1) (bg : ∀ X, g X ≤ 1) :
    |wilsonCov β f g - wilsonCov β (bulkMean β E o r d f) (bulkMean β D o s k g)| ≤
      4 * wilsonMean β A + 4 * wilsonMean β B := by
  have hc : bulkReads (fun x => r+d ≤ ribbonHeight o x) g :=
    fun V W he => hg V W fun e h => he e (by omega)
  have hp : bulkReads (fun x => ribbonHeight o x ≤ s) (bulkMean β E o r d f) :=
    fun V W he => bulk_pins β f fun e h => he e (h.2.1.trans hsep.le)
  have h := bulk_replace hA h₁ hf hc cf cg pf pg bf bg
  have hn := bulk_norm β E o r d cf pf bf
  have t := bulk_replace hB h₂ hp hg (bulk_cont β E o r d cf) cg
    (fun X => (hn X).1) pg (fun X => (hn X).2) bg
  have aux {a b : Config N → ℝ} (ca : Continuous a) (cb : Continuous b)
      (F : Finset (Site N)) (i j : ℕ) :
      wilsonCov β (bulkMean β F o i j a) (bulkMean β F o i j b) =
        wilsonCov β (bulkMean β F o i j a) b := by
    rw [cov_means,cov_means,bulk_project β F o i j cb]
    exact congrArg (· - _) (bulk_overlap β F o i j ca cb).symm
  dsimp only at h t
  rw [aux cf cg] at h
  have ht : wilsonCov β (bulkMean β D o s k (bulkMean β E o r d f)) (bulkMean β D o s k g) =
      wilsonCov β (bulkMean β E o r d f) (bulkMean β D o s k g) := by
    have comm (u v : Config N → ℝ) : wilsonCov β u v = wilsonCov β v u := by
      rw [cov_means,cov_means,mul_comm (wilsonMean β u)]
      simp only [mul_comm]
    rw [comm,aux cg (bulk_cont β E o r d cf),comm]
  rw [ht] at t
  exact (abs_sub_le _ _ _).trans (add_le_add h t)

#print axioms bulk_overlap
#print axioms bulk_replace
#print axioms bulk_two
end
end GapChain.Thermal
