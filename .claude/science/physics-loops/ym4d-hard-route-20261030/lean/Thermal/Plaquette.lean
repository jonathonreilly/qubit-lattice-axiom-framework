import Thermal.LocalForm
import Thermal.Variance
import Thermal.Alternating

/-! A gauge-invariant observable with a nontrivial one-link orbit
in every valid rectangular spatial box. -/

namespace GapChain.Thermal
open Wilson Kernel
noncomputable section
variable {R : Box}

def squareTest (z : Vertex R) : C(Slice R, ℝ) :=
  fourTrace (z,0) (spatialStep z 0,1) (z,1) (spatialStep z 1,0)

theorem square_control (z : Vertex R) :
    ∃ s : Finset (Edge R), s.card ≤ 4 ∧ Controls (localDot s ^ 4) 4096 (squareTest z) := by
  let s : Finset (Edge R) := {(z,0),(spatialStep z 0,1),(z,1),(spatialStep z 1,0)}
  refine ⟨s,?_,four_control (by simp [s]) (by simp [s]) (by simp [s]) (by simp [s])⟩
  unfold s
  apply le_trans (Finset.card_insert_le _ _)
  apply Nat.add_le_add_right
  apply le_trans (Finset.card_insert_le _ _)
  apply Nat.add_le_add_right
  apply le_trans (Finset.card_insert_le _ _)
  simp

theorem square_abs (z : Vertex R) (x : Slice R) : |squareTest z x| ≤ 1 := by
  rw [squareTest,fourTrace_apply,abs_le]
  refine ⟨?_,halfTrace_le_one _⟩
  have hl (g : SU2) : -1 ≤ halfTrace g := by
    have h := halfTrace_le_one (centerMinus*g)
    rw [halfTrace_centerMinus] at h
    linarith only [h]
  exact hl _

theorem square_gauge (z : Vertex R) (x : Slice R) (g : Gauges R) :
    squareTest z (gaugeAction R (x,g)) = squareTest z x := by
  let a (x : Slice R) := x (z,0) * x (spatialStep z 0,1) *
    (x (z,1) * x (spatialStep z 1,0))⁻¹
  have he : a (gaugeAction R (x,g)) = g z * a x * (g z)⁻¹ := by
    simp [a,gaugeAction,step_square,mul_assoc]
  rw [squareTest,fourTrace_apply,fourTrace_apply]
  change halfTrace (a _) = halfTrace (a x)
  rw [he,halfTrace_conjugate]

theorem square_orbit (hR : R.Valid) (z : Vertex R) (x : Slice R) :
    ∃ a : SU2, ∀ g : SU2, squareTest z (rotateLink (z,0) g * x) = halfTrace (g*a) := by
  have hn : 2 ≤ spatialSides R 1 := le_trans (by decide : 2 ≤ 3) hR.2.1
  have hm : spatialStep z 1 ≠ z := by
    intro h
    have hr : finRotate (spatialSides R 1) (z 1) = z 1 := by
      simpa [spatialStep] using congrFun h 1
    let : NeZero (spatialSides R 1) := ⟨by omega⟩
    rw [finRotate_apply] at hr
    have hv := congrArg Fin.val (show (1 : Fin (spatialSides R 1)) = 0 from add_eq_left.mp hr)
    change 1 % spatialSides R 1 = 0 at hv
    rw [Nat.mod_eq_of_lt hn] at hv
    contradiction
  refine ⟨x (z,0) * x (spatialStep z 0,1) * (x (z,1)*x (spatialStep z 1,0))⁻¹,fun g => ?_⟩
  simp [squareTest,fourTrace_apply,rotateLink,hm,mul_assoc]

theorem has_vertex (hR : R.Valid) : Nonempty (Vertex R) := by
  refine ⟨fun i => ⟨0,?_⟩⟩
  obtain ⟨hx,hy,hz⟩ := hR
  fin_cases i <;> simp [spatialSides] <;> omega

#print axioms square_control
#print axioms square_abs
#print axioms square_gauge
#print axioms square_orbit
#print axioms has_vertex
end
end GapChain.Thermal
