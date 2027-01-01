import Thermal.OddTests

/-! Sum over vertices before paying for a single time step. -/

namespace GapChain.Thermal
open Wilson
noncomputable section
variable {L : ℕ}

def windingData (x : Vertex (cube L)) (u : Slice (cube L)) : Triple :=
  fun i => line u x i L

theorem winding_continuous (x : Vertex (cube L)) : Continuous (windingData x) := by
  have hc (y : Vertex (cube L)) (i : Fin 3) (n : ℕ) :
      Continuous (fun u : Slice (cube L) => line u y i n) := by
    induction n generalizing y with
    | zero => exact continuous_const
    | succ n ih => exact (continuous_apply (y,i)).mul (ih _)
  exact continuous_pi fun i => hc _ i _

def lineTest (p : Probe) (x : Vertex (cube L)) : C(Slice (cube L), ℝ) :=
  ⟨_,(odd_continuous p).comp (winding_continuous x)⟩

theorem test_flip (p : Probe) (x : Vertex (cube L)) (u : Slice (cube L)) :
    lineTest p x (seam (cube L) p.2 * u) = -lineTest p x u := by
  have he : windingData x (seam (cube L) p.2 * u) = changeSigns p.2 (windingData x u) := by
    funext i
    have h := line_loop u p.2 x i
    rw [show spatialSides (cube L) i = L by fin_cases i <;> rfl] at h
    exact h
  exact (congrArg (oddTest p) he).trans (odd_flip ..)

theorem test_gauge (p : Probe) (x : Vertex (cube L)) (v : Slice (cube L)) (g : Gauges (cube L)) :
    lineTest p x (gaugeAction (cube L) (v,g)) = lineTest p x v := by
  have he : windingData x (gaugeAction (cube L) (v,g)) = turns (g x) (windingData x v) := by
    funext i
    have h := line_gauge v g x i (spatialSides (cube L) i)
    rw [walk_loop,show spatialSides (cube L) i = L by fin_cases i <;> rfl] at h
    exact h
  exact (congrArg (oddTest p) he).trans (odd_turn ..)

theorem test_cost (p : Probe) (u v : Slice (cube L)) (g : Gauges (cube L)) :
    ∑ x, (lineTest p x u - lineTest p x v)^2 ≤
      192 * (L:ℝ)^2 * temporalAction (u,gaugeAction (cube L) (v,g)) := by
  let w := gaugeAction (cube L) (v,g)
  have h (x : Vertex (cube L)) :
      (lineTest p x u - lineTest p x v)^2 ≤
        192 * separation (windingData x w) (windingData x u) := by
    rw [← test_gauge p x v g,sub_sq_comm]
    exact odd_change ..
  refine (Finset.sum_le_sum (s := Finset.univ) fun x _ => h x).trans ?_
  rw [← Finset.mul_sum,mul_assoc]
  exact mul_le_mul_of_nonneg_left (all_lines u w L) (by norm_num)

#print axioms winding_continuous
#print axioms test_flip
#print axioms test_gauge
#print axioms test_cost
end
end GapChain.Thermal
