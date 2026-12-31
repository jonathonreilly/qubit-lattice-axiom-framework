import WilsonPlaneRadius

/-! A lower estimate on every sampled deficit in terms of
the same mean-square error on the centered patch. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Patch
open Fold Wave Split Strip Junction

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
variable {ct : Continuous G.normalizedRealTrace} {β : ℝ}
  [IsProbabilityMeasure (law G N β)] (Q : Plan ct N β)
variable (r : Fin 4 → G.Carrier) (L : Slab N)
  (l : L.a = 5) (op : L.opposed) (sy : SymmTrace G) (cy : Cyclic G)

def loss (ct : Continuous G.normalizedRealTrace) (β : ℝ)
    (r : Fin 4 → G.Carrier) (L : Slab N) (s : ℕ) :=
  discarded ct β r (Time.point 5) L (patch N s)

include l op sy cy

theorem recover_cost (s : ℕ) :
    loss ct β r L s =
      1 - energyOf β ((patch N s).given ct β (wallRatio ct β r (Time.point 5) L)) := by
  have := L.span
  have := L.right
  have x : (both L).has (Time.point 5) := by
    rw [at_both]
    left
    simp only [Time.point,Pi.single_eq_same,ZMod.val_natCast_of_lt (by omega : 5 < N),l]
  let f := wallRatio ct β r (Time.point 5) L
  let g := (patch N s).given ct β f
  have h : test (law G N β) g f = energyOf β g :=
    pair_project ct β (patch N s) g (project_kept _ _ _ _ _) f
  exact (split_norm β f g h).trans
    (congrArg (· - energyOf β g) (wall_unit ct β r _ L x op sy cy))

theorem deficit {s j : ℕ} {x : Site N} (fit : s < N)
    (c : central s x) (hj : 1 ≤ j) (t : (x 2).val = time j)
    (a : captures Q s j) :
    loss ct β r L s ≤ 1 - Q.val (relative ct β r x) := by
  have := L.span
  have := L.right
  have big : 6 < N := by omega
  have hx : (both L).has (Time.point 5) := by
    rw [at_both]
    left
    simp only [Time.point,Pi.single_eq_same,ZMod.val_natCast_of_lt (by omega : 5 < N),l]
  have eq (b : Bool) (g : Obs G N) (h : (patch N s).reads g) :
      test (law G N β) g (halfRatio ct β r (Time.point 5) L b) =
      test (law G N β) g (wallRatio ct β r (Time.point 5) L) := by
    rw [pair_project ct β (both L) g ((patch N s).reads_mono _ (contained s L l) h),
      predict_half ct β r _ L hx op sy cy b]
  rw [recover_cost r L l op sy cy,measured Q r L fit big c hj t l a]
  exact sub_le_sub le_rfl (shrink ct β (back big c t) _ _ _ (eq false) (eq true))

#print axioms recover_cost
#print axioms deficit
end ObliqueWilson.Time.Information.Patch
