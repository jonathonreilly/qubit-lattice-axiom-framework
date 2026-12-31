import WilsonPlaneRemainder
import WilsonPlaneFaceLimit

/-! The one-site estimate holds for every sufficiently large
even period, in particular when the half-period is odd. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Junction
open Fold Wave Split Strip

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)

theorem even_bound (s : SymmTrace G) (cy : Cyclic G) (bp : 0 < β)
    (tr : ∀ a, |G.normalizedRealTrace a| ≤ 1) (r : Fin 4 → G.Carrier)
    {q H : ℕ} (hq : 1 ≤ q) (per : N = 2*H) (fit : 4*q+2 ≤ H) :
    q * errorAt ct β r N 2 ^ 2 ≤ 12800 * β * cap β ^ 2 := by
  let p := setup per (by omega)
  have k := (spare_area ct β s cy p (spatial_gain ct β tr r 2) hq fit).trans
    (mul_le_mul_of_nonneg_left (density ct β p tr bp) (by norm_num))
  have pos : 0 < cap β := Real.exp_pos _
  field_simp at k
  apply le_of_mul_le_mul_left _ (show 0 < (N:ℝ)^3 by have : 0 < N := NeZero.pos N; positivity)
  linarith only [k]

#print axioms even_bound
end ObliqueWilson.Time.Information.Junction

open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Temporal
open Fold Wave Information Information.Junction Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob

open Filter

theorem even_sites (β : ℝ) (bp : 0 < β) {D : ℝ} (dp : 0 < D) :
    ∀ᶠ q : ℕ in atTop, ∀ {N : ℕ} [NeZero N], (∃ H, N = 2*H ∧ 4*q+2 ≤ H) →
      ∀ r : Fin 4 → G.Carrier, errorAt ct β r N 2 ≤ D := by
  obtain ⟨k,m⟩ := exists_nat_gt (12800 * β * cap β ^ 2 / D^2)
  filter_upwards [eventually_ge_atTop 1,eventually_ge_atTop k] with q h qk
  rintro N _ ⟨H,per,fit⟩ r
  have j := even_bound ct β (su_symm 2 (by decide)) (su_cyclic 2 (by decide)) bp
    (su_bound 2 (by decide)) r h per fit
  have a := (div_lt_iff₀ (by positivity : 0 < D^2)).mp
    (m.trans_le (show (k:ℝ) ≤ q by exact_mod_cast qk))
  exact le_of_sq_le_sq (le_of_mul_le_mul_left (j.trans a.le) (by positivity)) dp.le

#print axioms even_sites
end ObliqueWilson.Time.Temporal
