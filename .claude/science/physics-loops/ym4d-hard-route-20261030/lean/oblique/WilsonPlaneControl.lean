import WilsonPlaneLevel
import WilsonPlaneEven

/-! State convergence uniformly in locations and reader parameters.
At each fixed layer count it persists under any one forward move. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Cylinder
open Fold Wave Information Information.Junction Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob
open Temporal
attribute [local instance] suCompact

open Filter
variable (β : ℝ) (bp : 0 < β) {t k : ℕ}

def control (t k : ℕ) := ∀ (R : Reader ℝ) {ε : ℝ}, 0 < ε →
  ∀ᶠ q : ℕ in atTop, ∀ {N : ℕ} [NeZero N], (∃ H, N = 2*H ∧ 4*q+2 ≤ H) →
    ∀ L : Slab N, L.a = 5 → L.opposed → t+1 < L.b →
    ∀ (S : Finset (Link N)), Level t k S → ∀ f : Obs G N, R.uses S f → extra L β f ≤ ε

def clear (t : ℕ) := ∀ (R : Reader ℝ) {ε : ℝ}, 0 < ε →
  ∀ᶠ q : ℕ in atTop, ∀ {N : ℕ} [NeZero N], (∃ H, N = 2*H ∧ 4*q+2 ≤ H) →
    ∀ L : Slab N, L.a = 5 → L.opposed → t+1 < L.b →
    ∀ (S : Finset (Link N)), inRange t S → ∀ f : Obs G N, R.uses S f → extra L β f ≤ ε

theorem clear_of_all (h : ∀ n, control β t n) : clear β t := by
  intro R ε ep
  filter_upwards [h (Fintype.card R.I) R ep] with q a
  intro N _ per L l op fit S b f k
  obtain ⟨T,w,d⟩ := thicken k b
  exact a per L l op fit T w f d

theorem initial_control (h : clear β t) : control β (t+1) 0 := by
  intro R ε ep
  filter_upwards [h R ep] with q a
  intro N _ per L l op fit S b
  exact a per L l op (by omega) S (lower_level b)

theorem supported {N : ℕ} [NeZero N] (L : Slab N) (l : L.a = 5) (fit : t+1 < L.b)
    {S : Finset (Link N)} (b : inRange t S) {R : Reader ℝ} (f : Obs G N) (h : R.uses S f) :
    forward L f := by
  intro U V w
  apply agrees h
  intro e he
  have a := b e he
  have z := w e.1 ((Information.upper _ _).mpr (by omega))
  exact congrFun z e.2

include bp in
theorem one_more (h : control β t k) (R : Reader ℝ) {ε : ℝ} (ep : 0 < ε) :
    ∀ᶠ q : ℕ in atTop, ∀ {N : ℕ} [NeZero N], (∃ H, N = 2*H ∧ 4*q+2 ≤ H) →
      ∀ L : Slab N, L.a = 5 → L.opposed → t+1 < L.b →
      ∀ S, Level t k S → ∀ f : Obs G N, R.uses S f →
      ∀ x : Site N, (x 2).val < L.b → ∀ r : Fin 4 → G.Carrier,
        extra L β (sendUp L β r x f) ≤ ε := by
  let M := ‖R.expr‖
  let D := ε / (4*(M^2+1))
  have dp : 0 < D := by unfold D; positivity
  have e : D * (4*(M^2+1)) = ε := div_mul_cancel₀ _ (by positivity)
  filter_upwards [h R (show 0 < ε/4 by positivity),Temporal.even_sites β bp dp] with q a u
  intro N _ per L l op fit S b f k x hx r
  refine (propagation L β r x f (supported L l fit b.ok f k) l op hx dp.le (u per r)
    (R.bound k)).trans ?_
  change 2 * extra L β f + 2 * (M^2*D) ≤ _
  linarith only [a per L l op fit S b f k,dp,e]

#print axioms clear_of_all
#print axioms initial_control
#print axioms one_more
end ObliqueWilson.Time.Cylinder
