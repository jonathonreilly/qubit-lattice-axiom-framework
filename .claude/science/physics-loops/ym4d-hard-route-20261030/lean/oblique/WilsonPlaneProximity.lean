import WilsonPlaneConditionPair

/-! Uniformity over both readers and all sufficiently large
even periods. The readers are fixed before the limit. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Smeared
open Fold Wave
open Information Cylinder Response
attribute [local instance] Response.countable Response.prob
attribute [local instance] Cylinder.suCompact
open Information.Junction

theorem proximity {β : ℝ} (bp : 0 < β) (n : ℕ) (A T : Reader ℝ) {ε : ℝ} (ep : 0 < ε) :
    ∀ᶠ q : ℕ in atTop, ∀ {N : ℕ} [NeZero N], (∃ H, N = 2*H ∧ 4*q+2 ≤ H) →
      ∀ f g : Obs G N, A.uses (links N n true) f → T.uses (links N n false) g →
        |test (law G N β) g f - estimate β f g| < ε := by
  filter_upwards [eventually_ge_atTop (n+10),
    Cylinder.recover β bp (by omega : 5 ≤ n+6) A ‖T.expr‖
      (by positivity : 0 < ε^2)] with q h d
  rintro N _ ⟨H,e,j⟩ f g a b
  let B : Slab N := ⟨5,5+H,by decide,by omega,by omega⟩
  have l : B.a = 5 := rfl
  have op : B.opposed := by simp only [B,Slab.opposed]; omega
  have t : n+7 < B.b := by simp only [B]; omega
  have u := on_strip (by omega : n+6 < N)
  have v := price B β (supported B l t u f a) (past_read B l op (by omega) b)
  have k := d ⟨H,e,j⟩ B l op _ u f a
  have nn : 0 ≤ energyOf β (remainder ct β B f) := (Wave.square (law G N β)).pos _
  have x := (v.trans (mul_le_mul_of_nonneg_right (reader_bound β b) nn)).trans_lt k
  exact abs_lt.mpr (abs_lt_of_sq_lt_sq' x ep.le)

#print axioms proximity
end ObliqueWilson.Time.Smeared
