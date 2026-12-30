import WilsonScreenQuadratic

/-!
For all separated visits, a binomial average of the one-word
bounds controls the quadratic form under the actual Wilson law.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response.Screen
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ)
attribute [local instance] countable prob
variable {D : Finset (Face N)} {f b g : Obs G N}

theorem mix_bound (hn : 2 ≤ N) (sep : spaced D)
    (uv : ∀ U, |f U| ≤ 1) (act : ∀ p ∈ D, singleVisit p f)
    (ext : ∀ p ∈ D, outside p b) (t : ℝ) (r : ℕ)
    (hg : ∀ U, 0 ≤ g U) (out : ∀ p ∈ D, outside p g) :
    let μ := law G N β
    (-curve β D.card r) * test μ (b*b) g ≤ test μ (trialQ β r t f b) g := by
  classical
  let μ := law G N β
  dsimp only
  induction D using Finset.induction_on generalizing r g with
  | empty =>
    change -(peak β r) * (∫ U, g U * (b*b) U ∂μ) ≤
      ∫ U, g U * trialQ β r t f b U ∂μ
    rw [← integral_const_mul]
    apply integral_mono ((mul_int μ g _).const_mul _) (mul_int μ g _)
    intro U
    exact (mul_left_comm _ _ _).le.trans
      (mul_le_mul_of_nonneg_left (pointQ β r t (b := b) U (uv U)) (hg U))
  | @insert p D hp ih =>
    have sp : spaced D :=
      fun q hq a ha => sep q (mem_insert_of_mem hq) a (mem_insert_of_mem ha)
    have h {g : Obs G N} := ih (g := g) sp (fun q hq => act q (mem_insert_of_mem hq))
      (fun q hq => ext q (mem_insert_of_mem hq))
    have far (q) (hq : q ∈ D) := far_parts β p q
      (sep p (mem_insert_self _ _) q (mem_insert_of_mem hq) (by rintro rfl; exact hp hq))
    have a := h r (g := idle β p * g) (fun U => mul_nonneg (signs β p hn U).1 (hg U))
      (fun q hq U V e => by
        simp only [ContinuousMap.mul_apply,(far q hq).1 U V e,out q (mem_insert_of_mem hq) U V e])
    have c := h (r+1) (g := takeStep β p * g) (fun U => mul_nonneg (signs β p hn U).2 (hg U))
      (fun q hq U V e => by
        simp only [ContinuousMap.mul_apply,(far q hq).2 U V e,out q (mem_insert_of_mem hq) U V e])
    have k := out p (mem_insert_self _ _)
    have s := ext p (mem_insert_self _ _)
    have sqr : outside p (b*b) :=
      fun U V e => by simp only [ContinuousMap.mul_apply,s U V e]
    have e := equal_step β p k sqr
    have u := enough β p k sqr (fun U => mul_nonneg (hg U) (mul_self_nonneg _))
    rw [separate β p k (advanceQ β r t (act p (mem_insert_self _ _)) s),
      card_insert_of_notMem hp,curve]
    apply le_trans _ (add_le_add a c)
    linarith only [congrArg (curve β D.card r * ·) e,
      mul_le_mul_of_nonneg_left u (sub_nonneg.mpr (falling β D.card r).le)]

#print axioms mix_bound
end ObliqueWilson.Response.Screen
