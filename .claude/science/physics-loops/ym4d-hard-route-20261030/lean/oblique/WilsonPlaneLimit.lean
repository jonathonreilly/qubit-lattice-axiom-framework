import WilsonPlaneGrid
import WilsonSliceThermalGap

/-!
At fixed grid size the same thermal hypothesis as for the remote
buffer now suffices to discard every forward plane except time zero.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Curvature
open Fold Wave ObliqueWilson.Time.Dyadic
open Response
attribute [local instance] Response.countable Response.prob

variable {ι : Type*} (u : ι → Cutoff) (l : Filter ι) (w : ι → ℝ)

theorem negligible (s : sublinear_cost u l w) (m : ℕ) {ε : ℝ} (ep : 0 < ε) :
    ∀ᶠ i in l, room (u i) (m+1) → w i ^ 2 * missed (u i) ct m ≤ ε := by
  have v : 0 < (index m : ℝ) := by unfold index; positivity
  have nn := mass_nn m
  let δ := ε / (16 * index m * (256 * mass m+1))
  have dp : 0 < δ := by unfold δ; positivity
  have e : 16 * index m * (256 * mass m+1) * δ = ε := mul_div_cancel₀ _ (by positivity)
  filter_upwards [s δ dp] with i hi
  intro h
  let c := u i
  let q := multiples c m
  let a := quarter c (available c h)
  have z := missed_le c ct (su_symm 2 (by decide)) (su_cyclic 2 (by decide))
    (su_bound 2 (by decide)) h
  have k : (length c:ℝ) ≤ 16*index m*(q:ℝ) := by exact_mod_cast (many c h).2
  have b : w i ^ 2 * a.cost ct c.beta ≤ (length c : ℝ)*δ := hi _
  have r := b.trans (mul_le_mul_of_nonneg_right k dp.le)
  have y : (0:ℝ) < q := Nat.cast_pos.mpr (many c h).1
  apply le_of_mul_le_mul_left _ y
  change (q:ℝ) * (w i^2 * missed c ct m) ≤ _
  change (q:ℝ) * missed c ct m ≤ 256*mass m*a.cost ct c.beta at z
  linarith only [mul_le_mul_of_nonneg_left z (sq_nonneg (w i)),
    mul_le_mul_of_nonneg_left r (show 0 ≤ 256*mass m by positivity),
    congrArg (fun x : ℝ => x*q) e,show 0 ≤ (index m:ℝ)*q*δ by positivity]

theorem recover (s : sublinear_cost u l w) (m : ℕ)
    (space : ∀ᶠ i in l, room (u i) (m+1)) :
    Tendsto (fun i => w i ^ 2 * missed (u i) ct m) l (nhds 0) := by
  apply tendsto_order.2
  constructor
  · intro x hx
    filter_upwards [space] with i hi
    exact hx.trans_le (mul_nonneg (sq_nonneg (w i))
      (missed_nn (u i) ct (su_symm 2 (by decide)) (su_cyclic 2 (by decide)) hi))
  intro x hx
  filter_upwards [space,negligible u l w s m (half_pos hx)] with i hi y
  exact (y hi).trans_lt (half_lt_self hx)

#print axioms negligible
#print axioms recover
end ObliqueWilson.Time.Curvature
