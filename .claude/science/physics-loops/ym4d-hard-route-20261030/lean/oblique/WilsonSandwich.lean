import WilsonProfile

/-!
Compress the powers of the lazy walk to the even walls. In quadratic
form order they decrease. On nonnegative functions the compression
is pointwise positive, including for inputs depending on both walls.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ)
namespace Orbit

theorem project_mono (K : ℕ → Bool) : Monotone (project d K ct β) := by
  intro x y h U
  apply div_le_div_of_nonneg_right _ (marginal_pos d K (weight_cont ct β)
    (fun _ => Real.exp_pos _) U).le
  have c : Continuous (sew (G := G) d K U) :=
    (sew_cont d K).comp (continuous_const.prodMk continuous_id)
  have i (a : Obs G N) : Integrable
      (fun V => weight β (sew d K U V) * a (sew d K U V)) (base G N) :=
    (((weight_cont ct β).mul a.continuous).comp c).integrable_of_hasCompactSupport
      (HasCompactSupport.of_compactSpace _)
  exact integral_mono (i x) (i y) (fun V => mul_le_mul_of_nonneg_left (h _)
    (Real.exp_pos _).le)

variable (b : ℕ)

def compress (j : ℕ) : Op G N :=
  (sweep d ct β b)^j * project d (walls b 0) ct β

theorem compress_mono (j : ℕ) : Monotone (compress d ct β b j) := by
  induction j with
  | zero => simpa [compress] using project_mono d ct β (walls b 0)
  | succ j ih =>
    intro x y h
    rw [compress,pow_succ',mul_assoc]
    exact project_mono d ct β _ (project_mono d ct β _ (ih h))

theorem compress_kept (j : ℕ) (x : Obs G N) :
    Kept d (walls b 0) (compress d ct β b j x) := by
  cases j with
  | zero => simp only [compress,pow_zero,one_mul]; exact project_kept d _ ct β _
  | succ j =>
    rw [compress,pow_succ',mul_assoc]
    exact project_kept d _ ct β _

theorem compress_one (j : ℕ) : compress d ct β b j 1 = 1 := by
  have one (K : ℕ → Bool) : project d K ct β 1 = 1 :=
    fixed d ct β (fun _ _ => rfl)
  induction j with
  | zero => simp [compress,one]
  | succ j ih =>
    rw [compress,pow_succ',mul_assoc,Module.End.mul_apply]
    unfold compress at ih
    rw [ih,sweep,Module.End.mul_apply,one,one]

theorem compress_sq (j : ℕ) (x : Obs G N) :
    compress d ct β b j x * compress d ct β b j x ≤ compress d ct β b j (x*x) := by
  intro U
  let B := compress d ct β b j
  let t := B x U
  have h : (2*t) • x ≤ x*x + t^2 • (1 : Obs G N) := by
    intro V
    change 2*t*x V ≤ x V*x V + t^2*1
    linarith only [sq_nonneg (t - x V)]
  have p := compress_mono d ct β b j h
  rw [map_smul,map_add,map_smul,compress_one] at p
  have e := p U
  change 2*t*t ≤ B (x*x) U + t^2*1 at e
  change t*t ≤ B (x*x) U
  linarith only [e]

theorem compress_lazy (j : ℕ) (x : Obs G N) :
    compress d ct β b j x =
      (lazyStep (walk d ct β b) (backward d ct β b)^j) (project d (walls b 0) ct β x) := by
  let P := project d (walls b 0) ct β
  let Q := project d (walls b 1) ct β
  induction j with
  | zero => simp [compress]
  | succ j ih =>
    let g := compress d ct β b j x
    have a : P g = g := fixed d ct β (compress_kept d ct β b j x)
    have e (v) : backward d ct β b (walk d ct β b v) = v := by
      simp only [backward,walk,Module.End.mul_apply,twice]
    rw [pow_succ',Module.End.mul_apply,← ih]
    rw [compress,pow_succ',mul_assoc,Module.End.mul_apply]
    change P (Q g) = half (backward d ct β b) (half (walk d ct β b) g)
    simp only [half,LinearMap.smul_apply,LinearMap.add_apply,Module.End.one_apply,map_smul,map_add,e]
    change _ = (1/2:ℝ) • ((1/2:ℝ) • (g + ((2:ℝ) • Q ((2:ℝ) • P g - g) - ((2:ℝ) • P g - g))) +
        (1/2:ℝ) • (((2:ℝ) • P ((2:ℝ) • Q g - g) - ((2:ℝ) • Q g - g)) + g))
    rw [a,show (2:ℝ) • g - g = g by module,map_sub,map_smul,a]
    module

variable [IsProbabilityMeasure (law G N β)]

theorem compress_pair (j : ℕ) (x y : Obs G N) :
    test (law G N β) x (compress d ct β b j y) =
      test (law G N β) (project d (walls b 0) ct β x)
        ((lazyStep (walk d ct β b) (backward d ct β b)^j) (project d (walls b 0) ct β y)) := by
  rw [← compress_lazy,symmetry,symmetry _ (project _ _ _ _ _),project_test _ _ _ _ _ _
    (compress_kept d ct β b j y)]

theorem compress_adj (j : ℕ) : adj (law G N β) (compress d ct β b j) (compress d ct β b j) := by
  intro x y
  rw [symmetry,compress_pair,compress_pair,← (inverse d ct β b).self.pow j, symmetry]

theorem compress_anti (x : Obs G N) :
    Antitone (fun j => test (law G N β) x (compress d ct β b j x)) := by
  intro i j le
  dsimp only
  rw [compress_pair,compress_pair]
  exact (inverse d ct β b).decreasing _ le

theorem compress_nn (j : ℕ) (x : Obs G N) :
    0 ≤ test (law G N β) x (compress d ct β b j x) := by
  rw [compress_pair]
  let y := project d (walls b 0) ct β x
  change 0 ≤ moment (lazyStep (walk d ct β b) (backward d ct β b)) y (test (law G N β) y) j
  rw [(inverse d ct β b).moment_sq]
  exact (square _).pos _

#print axioms compress_sq
#print axioms compress_adj
#print axioms compress_anti
#print axioms compress_nn
end Orbit
end ObliqueWilson.Wave
