import WilsonGaugeLayers

/-!
The optimal squared correlation bound in the odd sector of
separated layers is unchanged by restricting both functions
to be gauge invariant. No maximizer or division by a norm is needed.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Wave.Band
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G)
  (cy : Cyclic G) (β : ℝ) [IsProbabilityMeasure (law G N β)]

def comparisonOn (E O : ℕ → Bool) (r : ℝ) (I : Obs G N → Prop) : Prop :=
  let μ := law G N β
  ∀ f g : Obs G N, Kept d E f → Kept d O g → antisymmetric f → antisymmetric g →
    I f → I g → (test μ f g)^2 ≤ r * test μ f f * test μ g g

theorem peel {a b : ℝ} (h0 : 0 ≤ b) (h : a^2 ≤ b*a) : a ≤ b := by
  by_contra! t
  exact (not_lt.mpr h) (by rw [sq]; exact mul_lt_mul_of_pos_right t (h0.trans_lt t))

include ct cy s in
theorem restrict_gauge {E O : ℕ → Bool} {r : ℝ} (hr : 0 ≤ r) (sep : apart E O 3) :
    comparisonOn d β E O r (invariant (G := G)) ↔
      comparisonOn (G := G) d β E O r (fun _ => True) := by
  refine ⟨?_,fun h f g kf kg af ag _ _ => h f g kf kg af ag trivial trivial⟩
  intro h f g kf kg _ ag _ _
  let μ := law G N β
  let u := project d E ct β g
  let v := project d O ct β u
  have rev : apart O E 3 := by
    intro i j a b
    rw [Nat.dist_comm]
    exact sep j i b a
  have ku : Kept d E u := project_kept d E ct β _
  have kv : Kept d O v := project_kept d O ct β _
  have au : antisymmetric u := project_odd d ct β s E ag
  have av : antisymmetric v := project_odd d ct β s O au
  have e := h u v ku kv au av (projected_invariant d ct cy β sep kg)
    (projected_invariant d ct cy β rev ku)
  have uu : 0 ≤ test μ u u := (square μ).pos _
  have gg : 0 ≤ test μ g g := (square μ).pos _
  have ff : 0 ≤ test μ f f := (square μ).pos _
  have a : test μ u v = test μ v v :=
    (symmetry μ u v).trans (project_test d O ct β u v kv).symm
  have b : test μ g v = test μ u u :=
    (project_test d O ct β u g kg).trans
      ((symmetry μ g u).trans (project_test d E ct β g u ku).symm)
  have t : test μ v v ≤ r * test μ u u := peel (mul_nonneg hr uu) (a ▸ e)
  have x : test μ u u ≤ r * test μ g g := by
    apply peel (mul_nonneg hr gg)
    rw [← b]
    exact (Orbit.cs β g v).trans ((mul_le_mul_of_nonneg_left t gg).trans_eq (by rw [← b]; ring))
  rw [← project_test d E ct β g f kf]
  exact (Orbit.cs β f u).trans ((mul_le_mul_of_nonneg_left x ff).trans_eq (by ring))

#print axioms restrict_gauge
end ObliqueWilson.Wave.Band
