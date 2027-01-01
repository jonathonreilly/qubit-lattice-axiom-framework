import PrepareWave

/-! The approximate transport times and coefficients can be chosen
before seeing the Hilbert space, the energy scale or the vector. -/

noncomputable section
open Filter Topology Complex Set
open scoped NNReal BoundedContinuousFunction
namespace StressCharge.Preparation

abbrev Short := {t : ℝ // |t| < 9}
def startWave (t : Short) : Waves := beam (↑t.val)
def smallSpan := Submodule.span ℂ (range startWave)

theorem in_span (t : ℝ) : beam t ∈ smallSpan.topologicalClosure := by
  let P := smallSpan.topologicalClosure
  have : IsClosed (P : Set Waves) := isClosed_closure
  by_contra bad
  have h : P.mkQL (beam t) ≠ 0 := fun h => bad ((Submodule.Quotient.mk_eq_zero P).mp h)
  obtain ⟨L,_,e⟩ := exists_dual_vector ℂ (P.mkQL (beam t)) (norm_ne_zero_iff.mpr h)
  let A := L.comp P.mkQL
  have c : ContinuousOn (fun z => A (beam z)) roof := A.continuous.comp_continuousOn beam_cont
  have d : DifferentiableOn ℂ (fun z => A (beam z)) sky :=
    A.differentiable.comp_differentiableOn beam_diff
  have s (x : ℝ) (hx : |x| < 9) : A (beam x) = 0 := by
    have w : beam x ∈ smallSpan := Submodule.subset_span ⟨⟨x,hx⟩,rfl⟩
    have v : P.mkQL (beam x) = 0 :=
      (Submodule.Quotient.mk_eq_zero P).mpr (smallSpan.le_topologicalClosure w)
    exact (congrArg L v).trans (map_zero L)
  exact (Complex.ofReal_ne_zero.mpr (norm_ne_zero_iff.mpr h)) (e.symm.trans (unique_ray c d s t))

theorem approximate (t : ℝ) {ε : ℝ} (he : 0 < ε) :
    ∃ (s : Finset Short) (a : Short → ℂ), ∀ p : ℝ, 0 ≤ p →
      ‖osc t p - ∑ i ∈ s, a i * osc i.val p‖ ≤ ε * (1+p) := by
  have h : beam t ∈ closure (smallSpan : Set Waves) := in_span t
  obtain ⟨f,hf,b⟩ := Metric.mem_closure_iff.mp h ε he
  obtain ⟨l,rfl⟩ := Finsupp.mem_span_range_iff_exists_finsupp.mp
    (show f ∈ Submodule.span ℂ (range startWave) from hf)
  refine ⟨l.support,l,?_⟩
  intro p hp
  let q : ℝ≥0 := ⟨p,hp⟩
  rw [dist_eq_norm,Finsupp.sum] at b
  have w := (BoundedContinuousFunction.norm_coe_le_norm _ q).trans b.le
  have e (x : ℝ) : beam x q = osc x p / ↑(1+p) :=
    beam_apply (show (x:ℂ) ∈ roof from (ofReal_im x).ge) q
  let ev := BoundedContinuousFunction.evalCLM ℂ q (β := ℂ)
  change ‖ev (beam t - ∑ i ∈ l.support, l i • startWave i)‖ ≤ ε at w
  rw [map_sub,map_sum] at w
  have k (x : Short) : ev (l x • startWave x) = l x * osc x.val p / ↑(1+p) := by
    rw [map_smul]
    change l x * beam x.val q = _
    rw [e,mul_div_assoc]
  simp_rw [k] at w
  rw [show ev (beam t) = beam t q from rfl] at w
  rw [e,← Finset.sum_div,← sub_div,norm_div,Complex.norm_real,Real.norm_of_nonneg
    (show 0 ≤ 1+p by positivity)] at w
  exact (div_le_iff₀ (by positivity : 0 < 1+p)).mp w

#print axioms in_span
#print axioms approximate
end StressCharge.Preparation
