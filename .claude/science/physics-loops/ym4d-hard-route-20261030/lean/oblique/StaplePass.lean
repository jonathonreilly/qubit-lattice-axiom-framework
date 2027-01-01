import StapleExtend

/-! Propagation through conditional expectation uses only weight
ratios on the destination. Shared links are free at every step. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Local
variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ) [IsProbabilityMeasure (law G N β)]
open scoped Classical
variable {A B H : Region N} {u w : Site N → ℝ} {f : Obs G N}
  (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1) (small : |β| ≤ 1/64000)

omit [NeZero N] [SecondCountableTopology G.Carrier] in
theorem trim {h : Obs G N} {c : Site N → ℝ} (r : A.reads h) (o : Osc h c) :
    Osc h (inside A c) := by
  have e : freeze A h = h := by ext U; exact r U 1
  rw [← e]
  exact freeze_osc A o

include ct tr small

theorem initial (hw : Weight A w) (hf : A.reads f)
    (zero : ∀ g : Obs G N, H.reads g → test (law G N β) f g = 0)
    (onA : ∀ i, A.has i → ¬ H.has i → 1 ≤ w i) :
    Bound β f w (Band.mass β f) := by
  have mp : 0 ≤ Band.mass β f := integral_nonneg fun _ => abs_nonneg _
  apply extend ct β tr small hw hf mp
  intro h c r o
  have e := pairing_error β H f (trim r o)
  rw [zero _ (freeze_reads _ _),zero_add,mul_comm] at e
  refine e.trans (mul_le_mul_of_nonneg_left (sum_le_sum ?_) mp)
  intro i _
  have p := mul_nonneg (hw.1 i) (o.pos i)
  unfold outside inside
  split
  · exact p
  next a =>
    split
    next b => exact le_mul_of_one_le_left (o.pos i) (onA _ b a)
    exact p

theorem transfer (hw : Weight B w)
    {r K : ℝ} (rp : 0 ≤ r) (kp : 0 ≤ K) (a : Bound β f u K)
    (step : ∀ i, B.has i → u i ≤ r * w i) :
    Bound β (B.given ct β f) w (K*r) := by
  apply extend ct β tr small hw (project_kept _ _ _ _ _) (mul_nonneg kp rp)
  intro h c k o
  rw [symmetry,project_test _ _ _ _ _ _ k,symmetry,mul_assoc]
  refine (a h _ (trim k o)).trans (mul_le_mul_of_nonneg_left ?_ kp)
  rw [Local.cost,Local.cost,mul_sum]
  refine sum_le_sum fun i _ => ?_
  rw [← mul_assoc]
  unfold inside
  split
  next b => exact mul_le_mul_of_nonneg_right (step i b) (o.pos i)
  rw [mul_zero]
  exact mul_nonneg (mul_nonneg rp (hw.1 i)) (o.pos i)

#print axioms initial
#print axioms transfer
end ObliqueWilson.Time.Staple
