import WilsonPlaneAllowance

/-! A common radius sequence independent of the tolerance and
outer volume. No prescribed rate for the coupling. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Tangent
open Fold Wave Information Information.Junction Information.Patch Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob
open Filter

variable (L : ℕ) [NeZero L] (K : ℕ → ℕ) (β w : ℕ → ℝ)

def localized : Prop :=
  ∀ ε : ℝ, 0 < ε → ∀ᶠ j in atTop,
    let s := reach ((L:ℝ)^(K j)) (β j) (w j)
    (s:ℝ)/(L:ℝ)^(K j) < ε ∧
      ∀ m : ℕ, ∃ W : Slab (siteCount L m (K j)), W.a = 5 ∧ W.opposed ∧
        let u := w j • current (siteCount L m (K j))
        let A := patch (siteCount L m (K j)) s
        let p := A.given ct (β j) u
        A.reads p ∧ Band.invariant p ∧ energyOf (β j) ((both W).given ct (β j) u - p) < ε

theorem amplified (h : 1 < L) (up : Tendsto K atTop atTop) (bp : ∀ᶠ j in atTop, 1 ≤ β j)
    (small : Tendsto (fun j => β j * (w j)^4 / (L:ℝ)^(K j)) atTop (nhds 0)) :
    localized L K β w := by
  let M := fun j => (L:ℝ)^(K j)
  let x := fun j => ratio (M j) (β j) (w j)
  have H : 1 < (L:ℝ) := by exact_mod_cast h
  have a : Tendsto x atTop (nhds 0) := by simpa only [x,ratio,M,Real.sqrt_zero] using small.sqrt
  have r : Tendsto (fun j => 2*x j + 11/M j) atTop (nhds 0) := by
    have e := ((tendsto_pow_const_div_const_pow_of_one_lt 0 H).comp up).const_mul 11
    simpa only [Function.comp_apply,pow_zero,← mul_div_assoc,mul_one,mul_zero,add_zero]
      using (a.const_mul 2).add e
  have d : Tendsto (fun j => allowance (x j)) atTop (nhds 0) := by
    simpa only [allowance,mul_zero,Real.sqrt_zero] using
      (((a.const_mul 110592).sqrt.const_mul (18*51360)).const_mul 36)
  intro ε ep
  filter_upwards [bp,r.eventually (gt_mem_nhds (lt_min ep zero_lt_one)),
    d.eventually (gt_mem_nhds ep)] with j b y z
  let s := reach (M j) (β j) (w j)
  have u : 0 < M j := by unfold M; positivity
  have v : (s:ℝ)/M j < min ε 1 := (reach_le _ _ _ u).trans_lt y
  have fit : s < L^(K j) := by
    exact_mod_cast (show (s:ℝ) < (L:ℝ)^(K j) from (div_lt_one u).mp (lt_min_iff.mp v).2)
  refine ⟨(lt_min_iff.mp v).1,fun m => ?_⟩
  have large : 9 ≤ s := by unfold s reach width; omega
  obtain ⟨W,l,op⟩ := make_slab L m (K j) (by omega) h
  have t := fit.trans_le (pow_le_pow_right₀ h.le (by omega : K j ≤ m+K j))
  have p := local_current (N:=siteCount L m (K j)) (β j) (w j) s
  refine ⟨W,l,op,p.1,p.2,?_⟩
  have f := amplified_bound (M j) (β j) (w j) u b W l op
    (show s < siteCount L m (K j) by unfold siteCount; omega)
  rw [projected _ W l] at f
  exact f.trans_lt z

#print axioms amplified
end ObliqueWilson.Time.Tangent
