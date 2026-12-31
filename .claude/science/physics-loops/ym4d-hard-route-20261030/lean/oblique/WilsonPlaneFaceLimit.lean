import WilsonPlaneFace

/-!
Thermodynamic limit of the error for the actual Wilson energy.
The quantifier on q follows that on β, also in the scaled variant.
No convergence of the Gibbs laws is presumed.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Temporal
open Fold Wave Information Information.Junction Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob

variable (β : ℝ) (bp : 0 < β)
include bp

theorem sites {D : ℝ} (dp : 0 < D) :
    ∀ᶠ q : ℕ in atTop, ∀ {N : ℕ} [NeZero N], N = 8*q →
      ∀ r : Fin 4 → G.Carrier, errorAt ct β r N 2 ≤ D := by
  obtain ⟨k,m⟩ := exists_nat_gt (12800 * β * cap β ^ 2 / D^2)
  filter_upwards [eventually_ge_atTop 2,eventually_ge_atTop k] with q h qk
  intro N _ per r
  have j := local_bound ct β (su_bound 2 (by decide)) r (su_symm 2 (by decide))
    (su_cyclic 2 (by decide)) bp (t:=2) (q:=q) (N:=N) (by decide)
    (by omega) (by omega) (by omega)
  have a := (div_lt_iff₀ (by positivity : 0 < D^2)).mp
    (m.trans_le (show (k:ℝ) ≤ q by exact_mod_cast qk))
  exact le_of_sq_le_sq (le_of_mul_le_mul_left (j.trans a.le) (by positivity)) dp.le

theorem vanishing {ε : ℝ} (ep : 0 < ε) :
    ∀ᶠ q : ℕ in atTop, ∀ {N : ℕ} [NeZero N], N = 8*q →
      ∀ L : Slab N, L.a = 5 → L.opposed →
      ∀ x : Site N, (x 2).val = 5 → ∀ {i : Fin 4} (hi : i < 2), loss L x hi β < ε := by
  let a := Real.sqrt ε / 4
  have ap : 0 < a := by unfold a; positivity
  obtain ⟨ι,b,u,c,t⟩ := TraceApprox.approximate_trace β bp ap
  let B := Junction.bill c (cap β)
  have nn : 0 ≤ B := by
    unfold B Junction.bill
    exact mul_nonneg (mul_nonneg (sum_nonneg fun _ _ => sq_nonneg _) (Nat.cast_nonneg _))
      (sq_nonneg _)
  let D := ε / (4*(B+1))
  have dp : 0 < D := by unfold D; positivity
  have e : D * (4*(B+1)) = ε := div_mul_cancel₀ _ (by positivity)
  have k : 8*a^2 = ε/2 := by
    unfold a
    rw [div_pow,Real.sq_sqrt ep.le]
    ring
  filter_upwards [sites β bp dp] with q all
  intro N _ per L l op x h i hi
  refine (face_le L x hi l h β op c u t (D:=D) (fun j => all per _)).trans_lt ?_
  change 8*a^2 + 2*B*D < ε
  linarith only [k,e,dp]

theorem scaled (w : ℝ) {ε : ℝ} (ep : 0 < ε) :
    ∀ᶠ q : ℕ in atTop, ∀ {N : ℕ} [NeZero N], N = 8*q →
      ∀ L : Slab N, L.a = 5 → L.opposed →
      ∀ x : Site N, (x 2).val = 5 → ∀ {i : Fin 4} (hi : i < 2),
        w^2 * loss L x hi β < ε := by
  have p : 0 < w^2+1 := by positivity
  filter_upwards [vanishing β bp (div_pos ep p)] with q all
  intro N _ per L l op x h i hi
  have b := (lt_div_iff₀ p).mp (all per L l op x h hi)
  have z : 0 ≤ loss L x hi β := (Wave.square (law G N β)).pos _
  linarith only [b,z]

#print axioms sites
#print axioms vanishing
#print axioms scaled
end ObliqueWilson.Time.Temporal
