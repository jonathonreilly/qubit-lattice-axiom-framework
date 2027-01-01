import RadiusSeparation

/-! A forecast with very little resampling loss resists
approximation by any function on a small set of sites and the
pin. It suffices for the Haar average of the approximant
on those sites to depend only on the pin. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Spatial
open Response.Screen
open Sweep

namespace Links
open Overlap.Two
variable {a j : ℕ} {v : Obs G N}

variable (D : Finset (Site N))

theorem avg_bound (v : Obs G N) : Q β (avg D v) ≤ price β D * Q β v := by
  exact jensen β (fun U X => v (mask D X * U))
    (v.continuous.comp (((mask_cont D).comp continuous_snd).mul continuous_fst)) _
    (fun _ => rfl) (fun X => shift β (supported D X) v)

theorem avg_sub (v u : Obs G N) : avg D (v-u) = avg D v - avg D u := by
  ext U
  have c (g : Obs G N) : Continuous (fun X => g (mask D X*U)) :=
    g.continuous.comp ((mask_cont D).mul continuous_const)
  exact integral_sub (integrable _ (c v)) (integrable _ (c u))

def localTo (a : ℕ) (u : Obs G N) :=
  ∀ U V : Field G N, (∀ x, (x 2).val = a → U x = V x) → (∀ x ∈ D, U x = V x) → u U = u V

theorem pin {u : Obs G N} (e : localTo D a u) : (planes N {a}).reads (avg D u) := by
  intro U V
  let W := (planes N {a}).join U V
  let Y : Field G N := fun x => if x ∈ D then W x else U x
  refine Eq.trans ?_ (omit_sites D Y U (fun _ m => if_neg m) u)
  change (∫ X, u (mask D X * W) ∂base G N) = ∫ X, u (mask D X * Y) ∂base G N
  apply integral_congr_ae
  filter_upwards with X
  apply e
  · intro x m
    have t : W x = U x := if_pos ((Strip.has _ _).mpr (mem_singleton.mpr m))
    simp [Y,t]
  exact fun x m => by simp [Y,m]

#print axioms avg_bound
#print axioms avg_sub
#print axioms pin
end Links
end Spatial
end ObliqueWilson.Time.Staple.Radius
