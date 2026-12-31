import WilsonPlaneSpread
import WilsonPlaneFiniteRadius

/-! Translate a centered predictor into a larger common patch.
All moves at distance at most q fit simultaneously. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.LocalTrial
open Fold Wave Information Information.Junction Information.Patch Overlap.Two
open Response Cylinder
attribute [local instance] Response.countable Response.prob Cylinder.suCompact

variable {N : ℕ} [NeZero N]

def window (N q : ℕ) [NeZero N] := patch N (3*q+3)

variable (β : ℝ) (L : Slab N) (l : L.a = 5) (op : L.opposed) (r : Fin 4 → G.Carrier)

include l op in
theorem nearby {q : ℕ} (x : Site N) (t : (x 2).val = 5) (h : withinRange q x) :
    discarded ct β r x L (window N q) ≤ Patch.loss ct β r L (2*q+3) := by
  let z := x-Time.point 5
  have a := Tangent.point_time L l
  have u : z 2 = 0 := sub_eq_zero.mpr (ZMod.val_injective _ (t.trans a.symm))
  have v : withinRange q z := by
    intro i e
    simpa only [z,Pi.sub_apply,Time.point,Pi.single_eq_of_ne e,sub_zero] using h i e
  let A := patch N (2*q+3)
  let f := wallRatio ct β r (Time.point 5) L
  let g := A.given ct β f
  have k : (window N q).reads (Patch.pull z g) := by
    apply Patch.pull_reads (R:=A) (project_kept _ _ _ _ _)
    intro y hy
    obtain ⟨d,b⟩ := (patch_at _ _).mp hy
    exact (patch_at _ _).mpr ⟨by rw [Pi.add_apply,u,zero_add,d],add_range v b (by omega)⟩
  have m : (both L).has (Time.point 5) := (at_both L _).mpr (Or.inl (a.trans l.symm))
  have e : Patch.pull z f = wallRatio ct β r x L :=
    (translated_ratio β L op r z _ u m).trans (by rw [show z+Time.point 5=x from sub_add_cancel _ _])
  refine (Time.optimal ct β _ _ (wallRatio ct β r x L) _ k).trans ?_
  rw [← e]
  change energyOf β (Patch.pull z f - Patch.pull z g) ≤ energyOf β (f-g)
  exact (translate_int z ct β (fun U => (f U-g U)*(f U-g U))).le

theorem near_limit {D : ℝ} (p : 0 < D) :
    ∀ᶠ q : ℕ in atTop, ∀ {N : ℕ} [NeZero N], 2*q+3 < N →
      ∀ W : Slab N, W.a = 5 → W.opposed →
      ∀ x : Site N, (x 2).val = 5 → withinRange q x →
      ∀ r : Fin 4 → G.Carrier, discarded ct β r x W (window N q) ≤ D := by
  obtain ⟨k,d⟩ := exists_nat_gt (110592 * |β| * Junction.cap β ^ 2 / D^2)
  filter_upwards [eventually_ge_atTop 3,eventually_ge_atTop k] with q a b
  intro N _ fit W l op x e m r
  have c := finite_radius ct β r W l op (su_symm 2 (by decide)) (su_cyclic 2 (by decide))
    (su_bound 2 (by decide)) a fit
  have y := (div_lt_iff₀ (by positivity : 0 < D^2)).mp
    (d.trans_le (show (k:ℝ) ≤ q by exact_mod_cast b))
  exact (nearby β W l op r x e m).trans
    (le_of_sq_le_sq (le_of_mul_le_mul_left (c.trans y.le) (by positivity)) p.le)

#print axioms nearby
#print axioms near_limit
end ObliqueWilson.Time.LocalTrial
