import WilsonPlaneNested

/-! Simultaneously shrink the physical patch and the mean-square
error for the mixed trace observable. The predictor is the Wilson
conditional expectation on this patch. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Tangent
open Fold Wave Information Information.Junction Information.Patch Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N]
open Filter

theorem shrinking_current (L : ℕ) [NeZero L] (h : 1 < L) (K : ℕ → ℕ) (g : ℕ → ℝ)
    (up : Tendsto K atTop atTop) {a : ℝ} (ap : 0 < a)
    (scaling : Tendsto (fun j => g j ^ 2 * (K j : ℝ) * Real.log (L:ℝ)) atTop (nhds a))
    (k : ℕ) {ε : ℝ} (ep : 0 < ε) :
    ∀ᶠ j in atTop,
      (radius k (K j) : ℝ)/(L:ℝ)^(K j) < ε ∧
      ∀ m : ℕ, ∃ W : Slab (siteCount L m (K j)), W.a = 5 ∧ W.opposed ∧
        let β := (g j ^ 2)⁻¹
        let u := (K j:ℝ)^k • current (siteCount L m (K j))
        let A := patch (siteCount L m (K j)) (radius k (K j))
        let p := A.given ct β u
        A.reads p ∧ Band.invariant p ∧ energyOf β ((both W).given ct β u - p) < ε := by
  have b := shrinking_patch L h K g up ap scaling k (show 0 < ε/37 by positivity)
  filter_upwards [b] with j t
  refine ⟨t.1.trans (by linarith only [ep]),fun m => ?_⟩
  obtain ⟨W,l,op,e⟩ := t.2 m
  let β := (g j ^ 2)⁻¹
  let w := (K j:ℝ)^k
  let s := radius k (K j)
  have pos : 1 ≤ s := by unfold s radius; omega
  have p := local_current (N:=siteCount L m (K j)) β w s
  refine ⟨W,l,op,p.1,p.2,?_⟩
  have a := current_bound W l pos β w (D:=ε/37) (fun i hi c => (e i hi c).le)
  rw [projected β W l] at a
  exact a.trans_lt (by linarith only [ep])

#print axioms shrinking_current
end ObliqueWilson.Time.Tangent
