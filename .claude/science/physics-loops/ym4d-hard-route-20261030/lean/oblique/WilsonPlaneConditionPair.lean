import WilsonPlanePast

/-! An error bound for replacing a joint expectation by an
inner product of one-plane conditional expectations. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Smeared
open Fold Wave
open Information Cylinder Response
attribute [local instance] Response.countable Response.prob
attribute [local instance] Cylinder.suCompact
open Information.Junction

variable {N : ℕ} [NeZero N] (B : Slab N) (β : ℝ)

def estimate (f g : Obs G N) :=
  test (law G N β) ((Strip.one N 5).given ct β g) ((Strip.one N 5).given ct β f)

theorem past_read {n : ℕ} {T : Reader ℝ} {g : Obs G N}
    (l : B.a = 5) (op : B.opposed) (fit : 2*n+12 < N)
    (b : T.uses (links N n false) g) : B.around.reads g := by
  intro U V
  apply agrees b
  intro e h
  have m := (ends_low B).lo e.1 (off_strip B l op fit e h)
  unfold Region.has at m
  simp [fetch,sew,m]
  rfl

theorem price {f g : Obs G N} (a : forward B f) (b : B.around.reads g) :
    (test (law G N β) g f - estimate β f g)^2 ≤
      energyOf β g * energyOf β (remainder ct β B f) := by
  let μ := law G N β
  let Y := Strip.one N 5
  have y : Y.reads (Y.given ct β f) := project_kept _ _ _ _ _
  have eq : estimate β f g = test μ g (Y.given ct β f) := by
    rw [symmetry μ g,pair_project ct β Y _ y g,symmetry]
    rfl
  rw [eq,pair_project ct β B.around g b f,two_walls B β f a,← map_sub]
  exact Orbit.cs β _ _

theorem reader_bound {T : Reader ℝ} {g : Obs G N} {S : Finset (Link N)}
    (h : T.uses S g) : energyOf β g ≤ ‖T.expr‖^2 := by
  have t := integral_mono (mul_int (law G N β) g g) (integrable_const (‖T.expr‖^2))
    (fun U => by
      have a := pow_le_pow_left₀ (abs_nonneg _) (T.bound h U) 2
      rw [sq_abs,sq (g U)] at a
      exact a)
  rw [integral_const,probReal_univ,one_smul] at t
  exact t

#print axioms past_read
#print axioms price
#print axioms reader_bound
end ObliqueWilson.Time.Smeared
