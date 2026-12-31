import WilsonPlaneClamp
import WilsonPlaneMove

/-! Repeated boundary changes may be adjacent or overlap. Split
the error before paying for an additional change. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Junction
open Fold Wave Split Strip

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)

include ct in
theorem multiply (f g : Obs G N) {a : ℝ} (h : ∀ U, |g U| ≤ a) :
    energyOf β (f*g) ≤ a^2 * energyOf β f := by
  let := probability (N:=N) G ct β
  let μ := law G N β
  unfold energyOf
  rw [← integral_const_mul]
  apply integral_mono (mul_int μ (f*g) (f*g)) ((mul_int μ f f).const_mul _)
  intro U
  simp only [ContinuousMap.mul_apply,← sq,mul_pow,mul_comm (f U ^ 2)]
  exact mul_le_mul_of_nonneg_right (by
    simpa using pow_le_pow_left₀ (abs_nonneg _) (h U) 2) (sq_nonneg _)

variable (L : Slab N) (r : Fin 4 → G.Carrier) (x : Site N)

def step (g : Obs G N) :=
  (one N 5).given ct β (wallRatio ct β r x L) * moved r x g

theorem step_read {g : Obs G N} (hg : (one N 5).reads g) :
    (one N 5).reads (step ct β L r x g) :=
  product (project_kept _ _ _ _ _) (keep_move r x _ hg)

variable (l : L.a = 5) (op : L.opposed) (s : SymmTrace G) (cy : Cyclic G)
  (h : (x 2).val = 5)

include l op s cy h

theorem step_le (tr : ∀ a, |G.normalizedRealTrace a| ≤ 1)
    (g : Obs G N) {a : ℝ} (hg : ∀ U, |g U| ≤ a) (U : Field G N) :
    |step ct β L r x g U| ≤ cost β * a := by
  have w : (both L).has x := (at_both _ _).mpr (Or.inl (h.trans l.symm))
  rw [step,ContinuousMap.mul_apply,abs_mul]
  exact mul_le_mul (given_abs ct β _ _ (bound_wall ct β L r x w op s cy tr) U)
    (hg _) (abs_nonneg _) (zero_le_one.trans (cost_ge β))

theorem add_move (f g : Obs G N) (hf : (both L).reads f) (hg : (one N 5).reads g)
    {a : ℝ} (bd : ∀ U, |g U| ≤ a) :
    energyOf β (act ct β L r x f - step ct β L r x g) ≤
      2*energyOf β (f-g) + 2*(a^2 * discarded ct β r x L (one N 5)) := by
  have w : (both L).has x := (at_both _ _).mpr (Or.inl (h.trans l.symm))
  have k : (one N 5).sub (both L) := fun y hy =>
    (at_both _ _).mpr (Or.inl (((has _ _).mp hy).trans l.symm))
  let b := wallRatio ct β r x L
  let t := b - (one N 5).given ct β b
  have e : act ct β L r x f - step ct β L r x g =
      act ct β L r x (f-g) + t * moved r x g := by
    ext U
    simp only [act,step,moved,ContinuousMap.mul_apply,ContinuousMap.sub_apply,
      ContinuousMap.add_apply,ContinuousMap.coe_mk,t,b]
    ring
  rw [e]
  refine (SlabEnergy.triangle ct β _ _).trans ?_
  rw [isometry ct β L r x w op s cy _ (Diagram.sub_reads hf ((one N 5).reads_mono _ k hg))]
  exact add_le_add le_rfl (mul_le_mul_of_nonneg_left
    (multiply ct β t (moved r x g) (a:=a) (fun U => bd _)) (by norm_num))

#print axioms multiply
#print axioms step_le
#print axioms add_move
end ObliqueWilson.Time.Information.Junction
