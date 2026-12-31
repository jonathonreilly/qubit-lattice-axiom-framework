import WilsonPlaneLocalSum

/-! The radius is chosen before the placement, parameters and
box size. A finite expansion uses a single radius. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.LocalTrial
open Fold Wave Information Information.Junction Information.Patch Overlap.Two
open Response Cylinder
attribute [local instance] Response.countable Response.prob Cylinder.suCompact

variable (β : ℝ) {t k : ℕ} (h : uniformAt β t k) (d : ℕ)
include h

theorem apply_move (R : Reader ℝ) {ε : ℝ} (ep : 0 < ε) :
    ∀ᶠ q : ℕ in atTop, ∀ {N : ℕ} [NeZero N], 2*q+3 < N →
    ∀ L : Slab N, L.a = 5 → L.opposed → t+1 < L.b →
    ∀ S, Box t k (d+1) S → ∀ f : Obs G N, R.uses S f →
    ∀ x : Site N, (x 2).val < L.b → withinRange d x → ∀ r : Fin 4 → G.Carrier,
      err L β q (sendUp L β r x f) ≤ ε := by
  let M := ‖R.expr‖
  let D := ε / (4*(M^2+1))
  have dp : 0 < D := by unfold D; positivity
  have e : D * (4*(M^2+1)) = ε := div_mul_cancel₀ _ (by positivity)
  filter_upwards [h (d+1) R (show 0 < ε/4 by positivity),near_limit β dp,
    eventually_ge_atTop d] with q old u z
  intro N _ fit L l op w S b f a x hx r v
  have y := old fit L l op w S b f a
  apply (send_bound L l op β v x q f (supported L l w b.ok f a) hx dp.le
    (fun tx => u fit L l op x tx (enlarge_range r z) v) (R.bound a)).trans
  change 2*err L β q f + 2*(M^2*D) ≤ _
  linarith only [y,dp,e]

theorem apply_sum {ι : Type} [Fintype ι] (A : ι → Reader ℝ)
    {ε a : ℝ} (ep : 0 < ε) (p : 8*a^2 ≤ ε/2) :
    ∀ᶠ q : ℕ in atTop, ∀ {N : ℕ} [NeZero N], 2*q+3 < N →
    ∀ L : Slab N, L.a = 5 → L.opposed → t+1 < L.b →
    ∀ S, Box t k (d+1) S → ∀ w : ι → Obs G N, (∀ j, (A j).uses S (w j)) →
    ∀ x : Site N, (x 2).val < L.b → withinRange d x → ∀ r : ι → Fin 4 → G.Carrier,
    ∀ f : Obs G N, (∀ U, |f U - ∑ j, sendUp L β (r j) x (w j) U| ≤ a) →
      err L β q f ≤ ε := by
  obtain ⟨D,u,b⟩ := error_budget ι ep p
  filter_upwards [eventually_all.mpr (fun j => apply_move β h d (A j) u)] with q v
  intro N _ fit L l op e S c w g x z r a f t
  exact (combine L β q f (fun j => sendUp L β (a j) x (w j)) t
    (fun j => v j fit L l op e S c (w j) (g j) x z r (a j))).trans b

#print axioms apply_move
#print axioms apply_sum
end ObliqueWilson.Time.LocalTrial
