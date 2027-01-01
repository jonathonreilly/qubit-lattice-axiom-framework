import PrepareAverages

/-! Extract one subsequence for countably many bounded operator
families. The limit is first taken on a countable set of pairs. -/
noncomputable section
open Filter Topology
open scoped InnerProductSpace
namespace StressCharge.Preparation

variable {ι : Type} [Countable ι]

theorem diagonal (z : ℕ → ι → ℂ) (M : ι → ℝ) (b : ∀ n i, ‖z n i‖ ≤ M i) :
    ∃ φ : ℕ → ℕ, StrictMono φ ∧ ∀ i, CauchySeq (fun n => z (φ n) i) := by
  have k : IsCompact (Set.univ.pi fun i => Metric.closedBall (0:ℂ) (M i)) :=
    isCompact_univ_pi (fun i => isCompact_closedBall _ _)
  obtain ⟨y,_,φ,a,h⟩ := k.tendsto_subseq (x:=z) (by
    intro n i _
    simpa only [Metric.mem_closedBall,dist_zero_right] using b n i)
  exact ⟨φ,a,fun i => (tendsto_pi_nhds.mp h i).cauchySeq⟩

theorem cauchy_extend {X : Type} [MetricSpace X] {v : ℕ → X} (d : DenseRange v)
    (f : ℕ → X → ℂ) {C : ℝ} (hC : 0 ≤ C)
    (b : ∀ n x y, dist (f n x) (f n y) ≤ C * dist x y)
    (h : ∀ i, CauchySeq (fun n => f n (v i))) (x : X) :
    CauchySeq (fun n => f n x) := by
  apply Metric.cauchySeq_iff.mpr
  intro ε he
  obtain ⟨i,l⟩ := Metric.denseRange_iff.mp d x (ε/3/(C+1)) (by positivity)
  have a (n : ℕ) : dist (f n x) (f n (v i)) < ε/3 := by
    refine (b n _ _).trans_lt ?_
    rw [lt_div_iff₀ (by positivity : 0 < C+1)] at l
    linarith [show 0 ≤ dist x (v i) from dist_nonneg]
  obtain ⟨N,k⟩ := Metric.cauchySeq_iff.mp (h i) (ε/3) (by positivity)
  refine ⟨N,fun m hm n hn => ?_⟩
  have t := dist_triangle4 (f m x) (f m (v i)) (f n (v i)) (f n x)
  rw [dist_comm (f n (v i))] at t
  linarith only [t,a m,a n,k m hm n hn]

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H]

theorem select_matrices [TopologicalSpace.SeparableSpace H]
    (A : ι → ℕ → Op H) (M : ι → ℝ) (b : ∀ i n, ‖A i n‖ ≤ M i) :
    ∃ φ : ℕ → ℕ, StrictMono φ ∧ ∀ i x y, CauchySeq
      (fun n => ⟪x,A i (φ n) y⟫_ℂ) := by
  let d := TopologicalSpace.denseSeq H
  have hd : DenseRange d := TopologicalSpace.denseRange_denseSeq H
  let z := fun n (p : ι × ℕ × ℕ) => ⟪d p.2.1,A p.1 n (d p.2.2)⟫_ℂ
  let B := fun p : ι × ℕ × ℕ => ‖d p.2.1‖ * (M p.1 * ‖d p.2.2‖)
  have c (i : ι) (n : ℕ) (y : H) : ‖A i n y‖ ≤ M i * ‖y‖ :=
    ((A i n).le_opNorm y).trans (mul_le_mul_of_nonneg_right (b i n) (norm_nonneg _))
  obtain ⟨φ,a,h⟩ := diagonal z B (fun n p => (norm_inner_le_norm _ _).trans
    (mul_le_mul_of_nonneg_left (c p.1 n _) (norm_nonneg _)))
  refine ⟨φ,a,fun i x y => ?_⟩
  have m := (norm_nonneg _).trans (b i 0)
  refine cauchy_extend hd (fun n v => ⟪x,A i (φ n) v⟫_ℂ)
    (C:=‖x‖ * M i) (by positivity) ?_ ?_ y
  · intro n v w
    rw [dist_eq_norm,dist_eq_norm,← inner_sub_right,← map_sub,mul_assoc]
    exact (norm_inner_le_norm _ _).trans (mul_le_mul_of_nonneg_left (c _ _ _) (norm_nonneg _))
  · intro j
    apply cauchy_extend hd (fun n v => ⟪v,A i (φ n) (d j)⟫_ℂ)
      (C:=M i * ‖d j‖) (by positivity) _ (fun k => h (i,k,j)) x
    intro n v w
    rw [dist_eq_norm,dist_eq_norm,← inner_sub_left,mul_comm (M i * ‖d j‖)]
    exact (norm_inner_le_norm _ _).trans (mul_le_mul_of_nonneg_left (c _ _ _) (norm_nonneg _))

#print axioms select_matrices
#print axioms diagonal
#print axioms cauchy_extend
end StressCharge.Preparation
