import WilsonPlanePathRatio

/-!
If both half ratios can be read on their respective short strips,
the deficit in the trial is a nonnegative variance. Here the
conditional mean is under the true Wilson density.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Junction
open Fold Wave Split Strip

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)
variable (r : Fin 4 → G.Carrier) (x : Site N) (L : Slab N)
  (hx : (both L).has x) (op : L.opposed) (s : SymmTrace G) (cy : Cyclic G)

def discarded (R : Region N) :=
  let f := wallRatio ct β r x L
  energyOf β (f - R.given ct β f)

variable [IsProbabilityMeasure (law G N β)]

theorem pair_project (R : Region N) (f : Obs G N) (a : R.reads f) (g : Obs G N) :
    test (law G N β) f g = test (law G N β) f (R.given ct β g) :=
  (project_test R.d R.k ct β g f a).symm

include hx op s cy in
theorem loss_eq (m : Diagram N) (wall : m.E.sub (both L))
    (a : m.D.reads (halfRatio ct β r x L false))
    (b : m.A.reads (halfRatio ct β r x L true)) :
    1 - trial m ct β (relative ct β r x) = discarded ct β r x L m.E := by
  let f := wallRatio ct β r x L
  let u := halfRatio ct β r x L false
  let v := halfRatio ct β r x L true
  let w := m.E.given ct β f
  let g := m.E.given ct β v
  let μ := law G N β
  have kw : m.E.reads w := project_kept _ _ _ _ _
  have kg : m.E.reads g := project_kept _ _ _ _ _
  have t : test μ w f = energyOf β w := pair_project ct β m.E w kw f
  have e : test μ u g = energyOf β w := by
    rw [symmetry,pair_project ct β (both L) g (m.E.reads_mono _ wall kg) u]
    have k : (both L).given ct β u = f := predict_half ct β r x L hx op s cy false
    rw [k,pair_project ct β m.E g kg f]
    change test μ g w = _
    rw [symmetry]
    change test μ w (m.E.given ct β v) = _
    rw [← pair_project ct β m.E w kw v,pair_project ct β (both L) w (m.E.reads_mono _ wall kw) v]
    have j : (both L).given ct β v = f := predict_half ct β r x L hx op s cy true
    rw [j]
    exact t
  rw [relative_product ct β r x L,separated m ct β a b,e]
  unfold discarded
  rw [split_norm β f w t,wall_unit ct β r x L hx op s cy]

omit [IsProbabilityMeasure (law G N β)] [SecondCountableTopology G.Carrier] in
theorem changed_half (up : Bool) (R : Region N) (a : R.reads (part L.depth ct β up))
    (h : R.has x) : R.reads (halfRatio ct β r x L up) := by
  intro U V
  have e : changeLinks r x (R.join U V) = R.join (changeLinks r x U) V := by
    funext y i
    by_cases z : y = x
    · subst y
      unfold Region.has at h
      simp [Region.join,sew,h,changeLinks]
    by_cases k : R.k (R.d.r y) <;> simp [Region.join,sew,changeLinks,z,k]
  change piece L.depth β up (changeLinks r x (R.join U V)) / _ = _
  rw [e]
  exact congrArg₂ (· / ·) (a (changeLinks r x U) V) (a U V)

#print axioms loss_eq
#print axioms changed_half
end ObliqueWilson.Time.Information.Junction
