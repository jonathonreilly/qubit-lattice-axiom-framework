import Thermal.WordCost

namespace GapChain.Thermal
open Wilson
noncomputable section

abbrev WordIndex := Fin 5 × Fin 5 × Fin 2

def component (i : Fin 2) (z : ℂ) : ℝ := if i = 0 then z.re else z.im

theorem component_sum (z : ℂ) : ∑ i, component i z ^ 2 = ‖z‖^2 := by
  rw [Complex.sq_norm,Complex.normSq_apply]
  simp [Fin.sum_univ_two,component,sq]

def testWord (p : WordIndex) (u : Triple) : ℝ :=
  component p.2.2 (wordPair p.1 p.2.1 u)

theorem word_mass (u : Triple) : 5 ≤ ∑ p, testWord p u ^ 2 := by
  simp only [WordIndex,Fintype.sum_prod_type,testWord,component_sum]
  exact off_diagonal (five u)

theorem word_step (u v : Triple) :
    ∑ p, (testWord p u - testWord p v)^2 ≤ 480 * separation u v := by
  have hh (i : Fin 2) (x y : ℂ) :
      component i x - component i y = component i (x-y) := by
    unfold component
    split <;> rfl
  simp only [WordIndex,Fintype.sum_prod_type,testWord,hh,component_sum]
  exact words_cost u v

theorem word_continuous (p : WordIndex) : Continuous (testWord p) := by
  unfold testWord component
  by_cases h : p.2.2 = 0
  · simp only [if_pos h]
    exact Complex.continuous_re.comp (wordPair_continuous ..)
  · simp only [if_neg h]
    exact Complex.continuous_im.comp (wordPair_continuous ..)

variable {L : ℕ}

def wordTest (p : WordIndex) (x : Vertex (cube L)) : C(Slice (cube L), ℝ) :=
  ⟨_,(word_continuous p).comp (winding_continuous x)⟩

theorem word_shift (p : WordIndex) (x : Vertex (cube L)) :
    ∃ k, ∀ u, wordTest p x (seam (cube L) (axisFlip k) * u) = -wordTest p x u := by
  obtain ⟨k,hk⟩ := wordPair_odd p.1 p.2.1
  refine ⟨k,fun u => ?_⟩
  have he : windingData x (seam (cube L) (axisFlip k) * u) =
      changeSigns (axisFlip k) (windingData x u) := by
    funext i
    have h := line_loop u (axisFlip k) x i
    rw [show spatialSides (cube L) i = L by fin_cases i <;> rfl] at h
    exact h
  change testWord p (windingData x _) = -testWord p (windingData x _)
  rw [he,testWord,testWord,hk]
  unfold component
  split <;> rfl

theorem word_gauge (p : WordIndex) (x : Vertex (cube L))
    (v : Slice (cube L)) (g : Gauges (cube L)) :
    wordTest p x (gaugeAction (cube L) (v,g)) = wordTest p x v := by
  have he : windingData x (gaugeAction (cube L) (v,g)) = turns (g x) (windingData x v) := by
    funext i
    have h := line_gauge v g x i (spatialSides (cube L) i)
    rw [walk_loop,show spatialSides (cube L) i = L by fin_cases i <;> rfl] at h
    exact h
  change testWord p (windingData x _) = testWord p (windingData x v)
  rw [he,testWord,testWord,wordPair_turn]

#print axioms component_sum
#print axioms word_mass
#print axioms word_step
#print axioms word_continuous
#print axioms word_shift
#print axioms word_gauge
end
end GapChain.Thermal
