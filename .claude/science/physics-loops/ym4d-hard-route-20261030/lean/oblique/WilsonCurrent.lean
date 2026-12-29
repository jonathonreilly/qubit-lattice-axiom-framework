import WilsonDynamics

/-!
An upper bound on the integrated moments of the source, valid
for every finite summation length. A witness has prescribed
pairings on two families of test functions.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
  [IsProbabilityMeasure (law G N β)] {b : ℕ}

def series (b n : ℕ) :=
  ∑ j ∈ range n, moment (sweep d ct β b) (source d ct β b)
    (test (law G N β) (source d ct β b)) j

omit [IsProbabilityMeasure (law G N β)] in
theorem source_even (bp : 0 < b) :
    Kept d (walls b 0) (source d ct β b) := by
  intro U V
  apply predict_layer d ct β (by omega : 2 < 4*b)
  intro x hx
  have a : walls b 0 (4*b) := by
    classical
    exact decide_eq_true (show ∃ i, 4*b = (0+2*i)*b from ⟨2,rfl⟩)
  simp [sew,hx,a]

omit [IsProbabilityMeasure (law G N β)] in
theorem sum_even (bp : 0 < b) (n : ℕ) :
    Kept d (walls b 0) (sums (sweep d ct β b) n (source d ct β b)) := by
  let S := sweep d ct β b
  let f := source d ct β b
  have k (j : ℕ) : Kept d (walls b 0) ((S^j) f) := by
    cases j with
    | zero => simpa using source_even d ct β bp
    | succ j =>
      rw [pow_succ',Module.End.mul_apply]
      exact project_kept d _ ct β _
  intro U V
  change sums S n f (sew d (walls b 0) U V) = sums S n f U
  simp only [sums,LinearMap.sum_apply,ContinuousMap.sum_apply]
  exact sum_congr rfl fun j _ => k j U V

theorem sum_tail (bp : 0 < b) (n : ℕ) :
    0 ≤ test (law G N β) (sums (sweep d ct β b) n (source d ct β b))
      (((sweep d ct β b)^n) (source d ct β b)) := by
  let μ := law G N β
  let f := source d ct β b
  let T := walk d ct β b
  let A := lazyStep T (backward d ct β b)
  have inv := inverse d ct β b
  rw [symmetry]
  simp only [sums,LinearMap.sum_apply,map_sum,← sweeps d ct β b bp]
  apply sum_nonneg
  intro j _
  change 0 ≤ test μ ((A^n) f) ((A^j) f)
  rw [inv.self.pow n,← Module.End.mul_apply,← pow_add]
  change 0 ≤ moment A f (test μ f) (n+j)
  rw [inv.moment_sq]
  exact (square μ).pos _

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem solve_sum (S : Op G N) (f : Obs G N) (n : ℕ) :
    sums S n f - S (sums S n f) = f - (S^n) f := by
  induction n with
  | zero => simp [sums]
  | succ n ih =>
    rw [sums,sum_range_succ,LinearMap.add_apply,map_add,pow_succ',Module.End.mul_apply]
    unfold sums at ih
    rw [add_sub_add_comm,ih]
    abel

theorem energy {z : Obs G N} (hz : Kept d (walls b 0) z) :
    let μ := law G N β
    let Q := project d (walls b 1) ct β
    test μ (z-Q z) (z-Q z) = test μ z (z - sweep d ct β b z) := by
  let μ := law G N β
  let w := project d (walls b 1) ct β z
  have q : test μ w w = test μ w z :=
    project_test d (walls b 1) ct β z w (project_kept d _ ct β _)
  have p : test μ z (sweep d ct β b z) = test μ z w :=
    project_test d (walls b 0) ct β w z hz
  change test μ (z-w) (z-w) = test μ z (z - sweep d ct β b z)
  rw [map_sub,map_sub,p,symmetry μ (z-w) z,symmetry μ (z-w) w,map_sub,map_sub,q,sub_self,sub_zero]

theorem series_bound (bp : 0 < b) (n : ℕ) (v : Obs G N)
    (ev : ∀ g : Obs G N, Kept d (walls b 0) g →
      test (law G N β) g v = 2 * test (law G N β) g (source d ct β b))
    (od : ∀ g : Obs G N, Kept d (walls b 1) g → test (law G N β) g v = 0) :
    4 * series d ct β b n ≤ test (law G N β) v v := by
  let μ := law G N β
  let S := sweep d ct β b
  let f := source d ct β b
  let z := sums S n f
  let w := project d (walls b 1) ct β z
  have hz := sum_even d ct β bp n
  have e : test μ z f = series d ct β b n := by
    rw [symmetry]
    simp only [series,moment,z,sums,LinearMap.sum_apply,map_sum]
    rfl
  have a : test μ (z-w) (z-w) = test μ z (z-S z) := energy d ct β hz
  rw [show z-S z = f-(S^n) f from solve_sum S f n,map_sub (test μ z),e] at a
  have p : 0 ≤ test μ z ((S^n) f) := sum_tail d ct β bp n
  have q : 0 ≤ test μ (v-(2:ℝ) • (z-w)) (v-(2:ℝ) • (z-w)) := (square μ).pos _
  rw [map_sub,map_smul,symmetry _ (_ - _) v,symmetry _ (_ - _) (z-w),map_sub,map_smul,
    map_sub (test μ (z-w)),map_smul,symmetry μ v (z-w)] at q
  have t : test μ (z-w) v = 2 * series d ct β b n := by
    have a₁ : test μ z v = 2 * test μ z f := ev z hz
    have a₂ : test μ w v = 0 := od w (project_kept d _ ct β z)
    rw [symmetry,map_sub,symmetry μ v z,symmetry μ v w,a₁,a₂,e,sub_zero]
  simp only [smul_eq_mul,t] at q
  change _ ≤ test μ v v
  linarith only [a,p,q]

#print axioms sum_tail
#print axioms energy
#print axioms series_bound
end ObliqueWilson.Wave
