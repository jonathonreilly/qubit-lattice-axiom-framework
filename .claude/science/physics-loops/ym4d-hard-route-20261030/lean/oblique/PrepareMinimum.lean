import PrepareMidpoint

/-! A Hilbert-space minimization for arbitrary maps preserving
midpoints. The vector sequence need not have a convergent subsequence.
The selections are finite averages, even before taking the image. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Preparation
open StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]

variable {X : Type} [Add X] [SMul ℂ X] (x : ℕ → X)

def tailPool (n : ℕ) : Set X := {a | Pool (x '' Set.Ici n) a}

theorem tailPool.nest {m n : ℕ} (h : m ≤ n) : tailPool x n ⊆ tailPool x m :=
  fun _ a => Pool.mono a (Set.image_mono (Set.Ici_subset_Ici.mpr h))

omit [CompleteSpace H] in
theorem mid_identity (a b : H) :
    4 * ‖bisect a b‖^2 + ‖a-b‖^2 = 2 * (‖a‖^2 + ‖b‖^2) := by
  rw [bisect,norm_smul,norm_inv,Complex.norm_ofNat]
  linarith only [parallelogram_law_with_norm ℂ a b]

omit [CompleteSpace H] in
theorem choose_tail (f : X → H) (linear : ∀ a b, f (bisect a b) = bisect (f a) (f b))
    {M : ℝ} (b : ∀ n, ‖f (x n)‖^2 ≤ M) :
    ∃ y : ℕ → X, (∀ n, y n ∈ tailPool x n) ∧ CauchySeq (fun n => f (y n)) := by
  let s (n : ℕ) := (fun a => ‖f a‖^2) '' tailPool x n
  have h (n) : ‖f (x n)‖^2 ∈ s n :=
    ⟨_,Pool.take ⟨n,Set.self_mem_Ici,rfl⟩,rfl⟩
  have d (n) : BddBelow (s n) := by
    refine ⟨0,?_⟩
    rintro _ ⟨a,_,rfl⟩
    exact sq_nonneg _
  let v (n) := sInf (s n)
  have w : BddAbove (Set.range v) := by
    refine ⟨M,?_⟩
    rintro _ ⟨n,rfl⟩
    exact (csInf_le (d n) (h n)).trans (b n)
  let U := sSup (Set.range v)
  have sel (n : ℕ) : ∃ a ∈ tailPool x n, ‖f a‖^2 < U + 1/((n:ℝ)+1) := by
    have a : v n ≤ U := le_csSup w (Set.mem_range_self _)
    obtain ⟨_,⟨c,k,rfl⟩,e⟩ := exists_lt_of_csInf_lt (Set.nonempty_of_mem (h n))
      (lt_add_of_le_of_pos a (by positivity : (0:ℝ) < 1/((n:ℝ)+1)))
    exact ⟨c,k,e⟩
  choose y hy e using sel
  refine ⟨y,hy,Metric.cauchySeq_iff.mpr ?_⟩
  intro ε he
  have p : 0 < ε^2/9 := by positivity
  obtain ⟨_,⟨k,rfl⟩,l⟩ := exists_lt_of_lt_csSup (Set.range_nonempty v) (sub_lt_self U p)
  obtain ⟨j,g⟩ := exists_nat_gt (1/(ε^2/9))
  have a (n : ℕ) (hn : max k j ≤ n) : ‖f (y n)‖^2 < U + ε^2/9 := by
    apply (e n).trans
    apply add_lt_add_right
    rw [div_lt_iff₀ (by positivity)]
    have t := (div_lt_iff₀ p).mp (g.trans_le (show (j:ℝ) ≤ n by exact_mod_cast (le_max_right k j).trans hn))
    linarith
  refine ⟨max k j, fun m hm n hn => ?_⟩
  have r : v k ≤ ‖f (bisect (y m) (y n))‖^2 :=
    csInf_le (d k) ⟨_,Pool.pair (tailPool.nest x ((le_max_left k j).trans hm) (hy m))
      (tailPool.nest x ((le_max_left k j).trans hn) (hy n)),rfl⟩
  rw [linear] at r
  rw [dist_eq_norm,← sq_lt_sq₀ (norm_nonneg _) he.le]
  linarith only [r,l,a m hm,a n hn,mid_identity (f (y m)) (f (y n)),sq_pos_of_pos he]

#print axioms mid_identity
#print axioms choose_tail
end StressCharge.Preparation
