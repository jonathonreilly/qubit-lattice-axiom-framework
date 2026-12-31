import WilsonShearLocalOrder

/-! A nonconstant nonnegative real polynomial attains its minimum.
Removing it leaves a double real root. The quotient is still
nonnegative and the degree drops by at least two. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear
namespace Moments
open Polynomial

theorem minimum {p : ℝ[X]} (hp : 0 < p.natDegree) (h : ∀ x, 0 ≤ p.eval x) :
    ∃ a, ∀ x, p.eval a ≤ p.eval x := by
  apply p.continuous.exists_forall_le' 0
  have t : Tendsto (fun x : ℝ => ‖x‖) (cocompact ℝ) atTop :=
    Metric.cobounded_eq_cocompact (α:=ℝ) ▸ tendsto_norm_cobounded_atTop
  have q := p.tendsto_norm_atTop (natDegree_pos_iff_degree_pos.mp hp) (z:=id) t
  filter_upwards [q.eventually_ge_atTop (p.eval 0)] with x a
  simpa only [Real.norm_eq_abs,id,abs_of_nonneg (h x)] using a

theorem peel {p : ℝ[X]} (hp : 0 < p.natDegree) (h : ∀ x, 0 ≤ p.eval x) :
    ∃ (a : ℝ) (q : ℝ[X]), p = C (p.eval a) + (X-C a)^2*q ∧
      2+q.natDegree ≤ p.natDegree ∧ ∀ x, 0 ≤ q.eval x := by
  obtain ⟨a,b⟩ := minimum hp h
  have l : IsLocalMin (fun x => p.eval x) a :=
    (show IsMinOn (fun x => p.eval x) Set.univ a from fun x _ => b x).isLocalMin univ_mem
  have d : (derivative p).eval a = 0 := l.hasDerivAt_eq_zero (p.hasDerivAt _)
  have f : X - C a ∣ p - C (p.eval a) := by
    rw [dvd_iff_isRoot,IsRoot,eval_sub,eval_C,sub_self]
  obtain ⟨s,e⟩ := f
  have v := congrArg (fun r : ℝ[X] => (derivative r).eval a) e
  simp [derivative_mul,d] at v
  obtain ⟨q,g⟩ := dvd_iff_isRoot.mpr (show IsRoot s a from v.symm)
  rw [g,← mul_assoc,← sq] at e
  refine ⟨a,q,by rw [← e]; ring,?_,?_⟩
  · have ne : q ≠ 0 := by
      intro z
      rw [z,mul_zero] at e
      rw [sub_eq_zero.mp e,natDegree_C] at hp
      omega
    have k := natDegree_sub_le p (C (p.eval a))
    rw [e,natDegree_mul (pow_ne_zero 2 (X_sub_C_ne_zero a)) ne,natDegree_pow,
      natDegree_X_sub_C,natDegree_C,max_eq_left (Nat.zero_le _),mul_one] at k
    exact k
  intro x
  have t : ∀ y : ℝ, y ≠ a → 0 ≤ q.eval y := by
    intro y yn
    apply nonneg_of_mul_nonneg_right _ (sq_pos_of_ne_zero (sub_ne_zero.mpr yn))
    have r := congrArg (eval y) e
    rw [eval_sub,eval_C,eval_mul,eval_pow,eval_sub,eval_X,eval_C] at r
    exact r ▸ sub_nonneg.mpr (b y)
  by_cases z : x = a
  · subst x
    refine ge_of_tendsto (q.continuous.continuousAt.continuousWithinAt
      (s:=Set.Ioi a) (x:=a)) ?_
    exact (eventually_mem_nhdsWithin).mono fun y hy => t y (ne_of_gt hy)
  exact t x z

#print axioms minimum
#print axioms peel
end Moments
end ObliqueWilson.Time.Shear.Probe.LocalTime
