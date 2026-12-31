import WilsonPlaneThermodynamic

/-! A countable exhaustion of all continuous compact tests.
The required number of cells is allowed to depend on K. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Smeared
open Fold Wave

def tame (j : ℕ) (f : Point → ℝ) :=
  (∀ x, |f x| ≤ j) ∧ ∀ x, f x ≠ 0 → ‖x‖ ≤ j

theorem eventually_tame (f : Point → ℝ) (c : Continuous f) (h : HasCompactSupport f) :
    ∀ᶠ j : ℕ in atTop, tame j f := by
  obtain ⟨b,v⟩ := h.isCompact.exists_bound_of_continuousOn c.continuousOn
  obtain ⟨a,w⟩ := h.isCompact.isBounded.exists_norm_le
  filter_upwards [tendsto_natCast_atTop_atTop.eventually (eventually_ge_atTop (max a b))]
    with j p
  constructor
  · intro x
    by_cases z : f x = 0
    · simp [z]
    rw [← Real.norm_eq_abs]
    exact (v x (subset_tsupport f z)).trans ((le_max_right _ _).trans p)
  exact fun x z => (w x (subset_tsupport f z)).trans ((le_max_left _ _).trans p)

variable (L K j : ℕ) [NeZero L]

def frame := cubes (j * L^K + 1)

theorem in_frame (f : Point → ℝ) (t : tame j f) :
    covers L K f (frame L K j) := by
  intro v hv
  refine mem_cubes.mpr (fun i => ?_)
  have d := (norm_le_pi_norm (bary L K v) i).trans (t.2 _ hv)
  rw [Real.norm_eq_abs,abs_le] at d
  have q := pow_nonneg (Nat.cast_nonneg (α:=ℝ) L) K
  obtain ⟨x,y⟩ := pitch L K v i
  constructor
  · exact_mod_cast (show -((j:ℝ)*L^K+1) ≤ (v.1 i:ℝ) by
      linarith only [y,mul_le_mul_of_nonneg_right d.1 q])
  exact_mod_cast (show (v.1 i:ℝ) ≤ (j:ℝ)*L^K+1 by
    linarith only [x,mul_le_mul_of_nonneg_right d.2 q])

#print axioms eventually_tame
#print axioms in_frame
end ObliqueWilson.Time.Smeared
