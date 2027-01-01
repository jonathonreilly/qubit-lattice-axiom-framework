import Thermal.FreeSquare

namespace GapChain.Thermal
open MeasureTheory
noncomputable section

variable {I : Type*}

def bypass [DecidableEq I] (c : I → I → ℝ) (k i j : I) : ℝ :=
  if j = k then 0 else c i j + c i k * c k j

def budget [Fintype I] (c : I → I → ℝ) (u b : I → ℝ) :=
  ∀ i, ∑ j, c i j * u j ≤ b i

theorem bypass_pos [DecidableEq I] {c : I → I → ℝ} (hc : ∀ i j, 0 ≤ c i j) (k i j : I) :
    0 ≤ bypass c k i j := by
  unfold bypass
  split
  · exact le_rfl
  · exact add_nonneg (hc _ _) (mul_nonneg (hc _ _) (hc _ _))

theorem bypass_budget [DecidableEq I] [Fintype I] {c : I → I → ℝ} {u b : I → ℝ}
    (hc : ∀ i j, 0 ≤ c i j) (hu : ∀ i, 0 ≤ u i) (h : budget c u b)
    {k : I} (hk : b k ≤ u k) : budget (bypass c k) u b := by
  intro i
  have he : (∑ j, (bypass c k i j * u j + if j = k then c i k * u k else 0)) ≤
      ∑ j, (c i j * u j + c i k * (c k j * u j)) := by
    refine Finset.sum_le_sum fun j _ => ?_
    by_cases hj : j = k
    · subst j
      simp only [bypass,if_true,zero_mul,zero_add]
      exact le_add_of_nonneg_right (mul_nonneg (hc _ _) (mul_nonneg (hc _ _) (hu _)))
    · simp only [bypass,if_neg hj,add_zero,add_mul,mul_assoc,le_refl]
  simp only [Finset.sum_add_distrib,Finset.sum_ite_eq',Finset.mem_univ,if_true,
    ← Finset.mul_sum] at he
  linarith only [he,h i,mul_le_mul_of_nonneg_left ((h k).trans hk) (hc i k)]

variable {G X : Type*} [Group G] [TopologicalSpace G] [TopologicalSpace X]

structure Changes (I G X : Type*) [Group G] [TopologicalSpace G] [TopologicalSpace X] where
  act : I → G → X → X
  cont : ∀ i, Continuous (fun p : X × G => act i p.2 p.1)
  seq : ∀ i g h x, act i g (act i h x) = act i (h*g) x
  swap : ∀ i j, i ≠ j → ∀ g h x, act i g (act j h x) = act j h (act i g x)

def mixed (A : Changes I G X) (f : C(X,ℝ)) (c : I → I → ℝ) :=
  ∀ i j, i ≠ j → ∀ g h x,
    f (A.act i g (A.act j h x)) - f (A.act j h x) - (f (A.act i g x) - f x) ≤ 4*c i j

variable [MeasurableSpace G] [OpensMeasurableSpace G] [CompactSpace G] [CompactSpace X] [FirstCountableTopology X]
  (μ : Measure G) [IsProbabilityMeasure μ] [μ.IsOpenPosMeasure]
  (A : Changes I G X)

def linkSection (f : C(X,ℝ)) (k : I) (x : X) : C(G,ℝ) :=
  ⟨fun g => f (A.act k g x),
    f.continuous.comp ((A.cont k).comp (continuous_const.prodMk continuous_id))⟩

def averageLog (k : I) (f : C(X,ℝ)) : C(X,ℝ) :=
  ⟨fun x => freeLog μ (linkSection A f k x), by
    let w : C(X,ℝ) := ⟨fun x => Real.exp (f x), by fun_prop⟩
    have hh : Continuous (fun x => ∫ g, w (A.act k g x) ∂μ) := by
      apply continuous_of_dominated (bound := fun _ => ‖w‖)
      · intro x
        exact ((w.continuous.comp (A.cont k)).comp
          (continuous_const.prodMk continuous_id)).aestronglyMeasurable
      · exact fun x => ae_of_all _ fun g => w.norm_coe_le_norm _
      · exact integrable_const _
      · exact ae_of_all _ fun g => (w.continuous.comp (A.cont k)).comp
          (continuous_id.prodMk continuous_const)
    exact hh.log fun x => (tilt_pos μ (linkSection A f k x)).ne'⟩

theorem average_exp (k : I) (f : C(X,ℝ)) (x : X) :
    Real.exp (averageLog μ A k f x) = ∫ g, Real.exp (f (A.act k g x)) ∂μ :=
  Real.exp_log (tilt_pos μ (linkSection A f k x))

variable [μ.IsMulLeftInvariant] [MeasurableMul G]

theorem average_invariant (k : I) (f : C(X,ℝ)) (h : G) (x : X) :
    averageLog μ A k f (A.act k h x) = averageLog μ A k f x := by
  apply Real.exp_injective
  rw [average_exp,average_exp]
  simp_rw [A.seq]
  exact integral_mul_left_eq_self (fun g => Real.exp (f (A.act k g x))) h

#print axioms bypass_pos
#print axioms bypass_budget
#print axioms average_exp
#print axioms average_invariant
end
end GapChain.Thermal
