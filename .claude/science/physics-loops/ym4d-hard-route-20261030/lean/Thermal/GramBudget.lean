import Thermal.GaussianShift

/-! Domination of a rank one kernel by a finite Gram sum. -/

namespace GapChain.Thermal
open Wilson Kernel
noncomputable section
variable {X : Type*} [TopologicalSpace X]

def Controls (q : PairFn X) (c : ℝ) (f : C(X, ℝ)) :=
  FiniteGram (c • q - gram f)

variable {q r : PairFn X} {c d : ℝ} {f g : C(X, ℝ)}

theorem controls_add (hf : Controls q c f) (hg : Controls q d g) :
    Controls q (2*(c+d)) (f+g) := by
  have he := ((FiniteGram.add hf hg).smul (by norm_num : (0:ℝ) ≤ 2)).add
    (FiniteGram.atom (f-g))
  unfold Controls
  convert he using 1
  ext z
  simp only [ContinuousMap.smul_apply,smul_eq_mul,ContinuousMap.sub_apply,
    ContinuousMap.add_apply,gram,ContinuousMap.coe_mk]
  ring

theorem controls_scale (hf : Controls q c f) (a : ℝ) :
    Controls q (a^2*c) (a • f) := by
  unfold Controls
  convert FiniteGram.smul hf (sq_nonneg a) using 1
  ext z
  simp only [ContinuousMap.smul_apply,smul_eq_mul,ContinuousMap.sub_apply,
    gram,ContinuousMap.coe_mk]
  ring

theorem controls_sub (hf : Controls q c f) (hg : Controls q d g) :
    Controls q (2*(c+d)) (f-g) := by
  simpa [sub_eq_add_neg] using controls_add hf (controls_scale hg (-1))

theorem controls_mul (hf : Controls q c f) (hg : Controls r d g) :
    Controls (q*r) (c*d) (f*g) := by
  have hh : FiniteGram (d • r) := by
    simpa using FiniteGram.add hg (FiniteGram.atom g)
  have he := (FiniteGram.mul hf hh).add ((FiniteGram.atom f).mul hg)
  unfold Controls
  convert he using 1
  ext z
  simp only [ContinuousMap.smul_apply,smul_eq_mul,ContinuousMap.sub_apply,
    ContinuousMap.mul_apply,ContinuousMap.add_apply,gram,ContinuousMap.coe_mk]
  ring

theorem gram_summand {I : Type*} (s : Finset I) (a : I → PairFn X)
    (ha : ∀ i ∈ s, FiniteGram (a i)) {i : I} (hi : i ∈ s)
    (h : Controls (a i) 1 f) : Controls (∑ j ∈ s, a j) 1 f := by
  classical
  unfold Controls at *
  rw [← Finset.add_sum_erase s a hi,smul_add,one_smul ℝ (∑ j ∈ s.erase i, a j),add_sub_right_comm]
  exact h.add (FiniteGram.sum _ _ fun j hj => ha j (Finset.mem_of_mem_erase hj))

theorem control_two {a : Fin 2 → C(X, ℝ)} (ha : ∀ i, Controls q c (a i)) :
    Controls q (4*c) (∑ i, a i) := by
  rw [Fin.sum_univ_two,show 4*c = 2*(c+c) by ring]
  exact controls_add (ha 0) (ha 1)

#print axioms controls_add
#print axioms controls_scale
#print axioms controls_sub
#print axioms controls_mul
#print axioms gram_summand
#print axioms control_two
end
end GapChain.Thermal
