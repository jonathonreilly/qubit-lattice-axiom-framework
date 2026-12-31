import WilsonPlanePatchScore

/-! One finite spatial radius for all lags in the prescribed
range on all sufficiently large even Wilson tori. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.LocalTrial
open Fold Wave Information Information.Junction Information.Patch Overlap.Two
open Response Cylinder
attribute [local instance] Response.countable Response.prob Cylinder.suCompact
open Curvature

theorem local_lags (β : ℝ) (bp : 0 < β) (w : ℝ) (t : ℕ) {ε : ℝ} (ep : 0 < ε) :
    ∀ᶠ q : ℕ in atTop, ∀ {N : ℕ} [NeZero N], (∃ H, N = 2*H ∧ 4*q+2 ≤ H) →
    ∀ a b : ℕ, 3 ≤ a → a ≤ t → 3 ≤ b → b ≤ t →
      w^2 * (corr G N β (2*a) - 2*corr G N β (a+b) + corr G N β (2*b) -
        evidence β (trialAt β N q a b) a b) < ε := by
  filter_upwards [eventually_ge_atTop (t+10),
    patch_cylinder β bp (show 5 ≤ t+6 by omega) 3 twiceSource w ep] with q k d
  intro N _ per a b u v s z
  obtain ⟨H,e,j⟩ := per
  let L : Slab N := ⟨5,5+H,by decide,by omega,by omega⟩
  have l : L.a = 5 := rfl
  have op : L.opposed := by simp only [L,Slab.opposed]; omega
  have pa : Ready H a := ⟨u,by omega⟩
  have pb : Ready H b := ⟨s,by omega⟩
  obtain ⟨S,o,h,c⟩ := confined_mark u v s z (by omega : t+6 < N)
  rw [score_loss L β l op q e pa pb rfl,err,Tangent.projected β L l]
  exact d (by omega) L l op (by change t+6+1 < 5+H; omega) S o h _ c

#print axioms local_lags
end ObliqueWilson.Time.LocalTrial
