import WilsonSliceCurvatureSum

/-!
Any continuous function of one time plane can test the difference
of two aligned predictions. The inputs use ordinary Wilson correlations
with the two translated marks and a single second moment.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time.Curvature
open Fold Wave

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)
  (β : ℝ)

def wall (g : Obs G N) :=
  ∀ U V : Field G N, (∀ x : Site N, x 2 = 0 → U x = V x) → g U = g V

def read (g : Obs G N) (a : ℕ) :=
  ∫ U, mark G (-point a) U * g U ∂law G N β

def evidence (g : Obs G N) (a b : ℕ) :=
  (read β g a - read β g b)^2 / energyOf β g

variable {H' a b : ℕ} (per : N = 2*H') (x : Ready H' a) (y : Ready H' b)

omit [SecondCountableTopology G.Carrier] in
theorem translated {g : Obs G N} (h : wall g) :
    Kept (cut per x).depth (tailMask 3) (fun U => g (move (point a) U)) := by
  intro U V
  apply h
  intro z hz
  have r : 3 ≤ (cut per x).depth.r (point a + z) := by
    rw [Slab.exterior,Pi.add_apply,hz,add_zero,point,Pi.single_eq_same,
      ZMod.val_natCast,Nat.mod_eq_of_lt (by unfold Ready at x; omega)]
    simp [cut]
  simp [Fold.move,sew,tailMask,r]

theorem reading [IsProbabilityMeasure (law G N β)] {g : Obs G N} (h : wall g) :
    test (law G N β) g (aligned per x ct β) = read β g a := by
  change (∫ U, aligned per x ct β U * g U ∂law G N β) = _
  rw [← translate_int (point a) ct β (fun U => aligned per x ct β U * g U),
    read,← translate_int (point a) ct β (fun U => mark G (-point a) U * g U)]
  have k (U : Field G N) : move (-point a) (move (point a) U) = U := by
    simpa using undo (-point a) U
  simp only [aligned,ContinuousMap.coe_mk,k,translate_mark,add_neg_cancel]
  exact (test_prediction (cut per x).depth ct β 3 (g.continuous.comp (move_cont _))
    (translated per x h)).symm

include ct s cy per x y in
theorem bounds {g : Obs G N} (h : wall g) :
    evidence β g a b ≤ corr G N β (2*a) - 2*corr G N β (a+b) + corr G N β (2*b) := by
  let := probability (N := N) G ct β
  let μ := law G N β
  let v := aligned per x ct β
  let u := aligned per y ct β
  have e : test μ (v-u) (v-u) =
      corr G N β (2*a) - 2*corr G N β (a+b) + corr G N β (2*b) := by
    rw [map_sub,symmetry μ (v-u) v,symmetry μ (v-u) u,map_sub,map_sub,symmetry μ u v]
    simp only [μ,v,u,gram per _ _ ct β s cy,corr,two_mul]
    ring
  rw [← e,evidence]
  rcases ((Wave.square μ).pos g).eq_or_lt with z|z
  · rw [show energyOf β g = 0 from z.symm,div_zero]
    exact (Wave.square μ).pos _
  apply (div_le_iff₀' z).mpr
  rw [← reading ct β per x h,← reading ct β per y h,← map_sub]
  exact Orbit.cs β g (v-u)

#print axioms translated
#print axioms reading
#print axioms bounds
end ObliqueWilson.Time.Curvature
