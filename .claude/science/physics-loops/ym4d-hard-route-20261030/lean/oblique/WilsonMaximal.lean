import WilsonSandwich
import WilsonFourth

/-!
One estimate for all nonnegative costs. The telescope runs on the
sum of the remaining costs, using quadratic form order for the time
step and positivity for the cross term. No independence of costs.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
namespace Orbit
variable [IsProbabilityMeasure (law G N β)] (b : ℕ)

private theorem test_order {x y r : Obs G N} (hr : 0 ≤ r) (h : x ≤ y) :
    test (law G N β) r x ≤ test (law G N β) r y :=
  integral_mono (mul_int _ x r) (mul_int _ y r)
    (fun U => mul_le_mul_of_nonneg_right (h U) (hr U))

def formAt (j : ℕ) (x : Obs G N) :=
  test (law G N β) x (compress d ct β b j x)

theorem drop (j : ℕ) (f s r : Obs G N) (hs : 0 ≤ s) (hr : 0 ≤ r)
    {t : ℝ} (ht : 0 ≤ t) :
    let g := compress d ct β b j f
    2*t * test (law G N β) r (g*g) + formAt d ct β b (j+1) (t • (f*f) + s) ≤
      formAt d ct β b j (t • (f*f) + s + r) := by
  let μ := law G N β
  let B := compress d ct β b j
  let v := t • (f*f) + s
  have a := test_order β hr (compress_sq d ct β b j f)
  have p : 0 ≤ test μ r (B s) := by
    have x := test_order β hr (compress_mono d ct β b j hs)
    rw [map_zero,map_zero] at x
    exact x
  have e : test μ (v+r) (B (v+r)) =
      test μ v (B v) + 2 * test μ r (B v) + test μ r (B r) := by
    have h : test μ v (B r) = test μ r (B v) :=
      ((compress_adj d ct β b j v r).symm.trans (symmetry μ _ _))
    rw [symmetry,map_add,symmetry μ _ v,symmetry μ _ r,map_add B v r,
      map_add (test μ v) (B v) (B r),map_add (test μ r) (B v) (B r),h]
    ring
  have u : test μ r (B v) = t * test μ r (B (f*f)) + test μ r (B s) := by
    simp only [v,map_add,map_smul,smul_eq_mul]
  have z := compress_anti d ct β b v (Nat.le_succ j)
  change 2*t * test μ r (B f * B f) + test μ v (compress d ct β b (j+1) v) ≤
    test μ (v+r) (B (v+r))
  rw [e,u]
  linarith only [z,compress_nn d ct β b j r,p,mul_le_mul_of_nonneg_left a ht]

theorem tail_cost (f : Obs G N) (r : ℕ → Obs G N) (hr : ∀ j, 0 ≤ r j)
    (n : ℕ) {t : ℝ} (ht : 0 ≤ t) :
    2*t * (∑ j ∈ range n, test (law G N β) (r j)
      (compress d ct β b j f * compress d ct β b j f)) ≤
      formAt d ct β b 0 (t • (f*f) + ∑ j ∈ range n, r j) := by
  let S := fun k => ∑ j ∈ range k, r j
  let y := fun k => t • (f*f) + (S n - S k)
  let p := fun j => test (law G N β) (r j) (compress d ct β b j f * compress d ct β b j f)
  have step (k : ℕ) (hk : k ≤ n) :
      2*t * (∑ j ∈ range k, p j) + formAt d ct β b k (y k) ≤
        formAt d ct β b 0 (t • (f*f) + S n) := by
    induction k with
    | zero => simp [y,S]
    | succ k ih =>
      have hs : 0 ≤ S n - S (k+1) :=
        sub_nonneg.mpr (sum_le_sum_of_subset_of_nonneg (range_mono hk) (fun j _ _ => hr j))
      have e : t • (f*f) + (S n - S (k+1)) + r k = y k := by
        simp only [y,S,sum_range_succ]
        abel
      have a := drop d ct β b k f _ _ hs (hr k) ht
      dsimp only at a
      rw [e] at a
      rw [sum_range_succ,mul_add,add_assoc]
      exact (add_le_add_right a _).trans (ih (by omega))
  exact (le_add_of_nonneg_right (compress_nn d ct β b n (y n))).trans (step n le_rfl)

theorem maximal (f : Obs G N) (r : ℕ → Obs G N) (hr : ∀ j, 0 ≤ r j) (n : ℕ) :
    (∑ j ∈ range n, test (law G N β) (r j)
      (compress d ct β b j f * compress d ct β b j f))^2 ≤
    4 * fourth β f * formAt d ct β b 0 (∑ j ∈ range n, r j) := by
  let μ := law G N β
  let E := square μ
  let S := ∑ j ∈ range n, r j
  let P := project d (walls b 0) ct β
  let g := fun j => compress d ct β b j f
  let a := ∑ j ∈ range n, test μ (r j) (g j * g j)
  have fp : 0 ≤ fourth β f := E.pos _
  have sp : 0 ≤ formAt d ct β b 0 S := compress_nn d ct β b 0 S
  have proj (x : Obs G N) : formAt d ct β b 0 x = E.q (P x) := by
    rw [formAt,compress,pow_zero,one_mul,symmetry]
    exact (project_test d _ ct β x _ (project_kept d _ ct β x)).symm
  have ap : 0 ≤ a := by
    apply sum_nonneg
    intro j _
    exact integral_nonneg fun U => mul_nonneg (mul_self_nonneg _) (hr j U)
  apply quad (by positivity)
  intro u
  change 0 ≤ 4 * fourth β f * u^2 - 2*a*u + formAt d ct β b 0 S
  rcases le_total 0 u with hu|hu
  · have h := tail_cost d ct β b f r hr n (show 0 ≤ 2*u by positivity)
    change 2*(2*u) * a ≤ formAt d ct β b 0 ((2*u) • (f*f) + S) at h
    rw [proj,map_add,map_smul] at h
    have p := E.para ((2*u) • P (f*f)) (P S)
    rw [E.scale,← proj S] at p
    have l : E.q (P (f*f)) ≤ fourth β f := by
      apply min_square
      exact (project_test d _ ct β _ _ (project_kept d _ ct β (f*f))).symm
    linarith only [h,p,E.pos ((2*u) • P (f*f) - P S),
      mul_le_mul_of_nonneg_left l (sq_nonneg (2*u))]
  · linarith only [mul_nonpos_of_nonneg_of_nonpos ap hu,sp,mul_nonneg fp (sq_nonneg u)]

#print axioms drop
#print axioms tail_cost
#print axioms maximal
end Orbit
end ObliqueWilson.Wave
