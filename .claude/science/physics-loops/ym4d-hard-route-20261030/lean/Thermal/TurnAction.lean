import Thermal.TwoTurns
import Thermal.FlipBands

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box}

def turnLine (S : Finset (Edge R)) (g : SU2) : Slice R :=
  fun e => if e ∈ S then g else 1

def lineMark (S : Finset (Edge R)) (e : Edge R) : ℝ := if e ∈ S then 1 else 0

def straight (S : Finset (Edge R)) (i : Fin 3) :=
  ∀ e ∈ S, e.2 = i ∧ ∀ j, j ≠ i → (e.1 j).val + 1 = spatialSides R j

theorem loss_turn (a b g : SU2) :
    loss (g*a) b + loss (g⁻¹*a) b ≤ 2 * loss a b + 2 * (1-halfTrace g) := by
  simp only [loss,mul_assoc]
  linarith only [turn_difference g (a*b⁻¹)]

theorem loss_turn_inner (a b c g : SU2) :
    loss (a*(g*b)) c + loss (a*(g⁻¹*b)) c ≤ 2 * loss (a*b) c + 2 * (1-halfTrace g) := by
  have h (u : SU2) : loss (a*u) c = loss u (a⁻¹*c) := by
    rw [loss,loss,mul_inv_rev,inv_inv,← mul_assoc u]
    have he (v w : SU2) : halfTrace (v*w) = halfTrace (w*v) :=
      congrArg (fun z : ℂ => z.re/2) (Matrix.trace_mul_comm v.val w.val)
    rw [he _ a,mul_assoc]
  simp only [h]
  exact loss_turn _ _ _

theorem turn_pair_loss (S : Finset (Edge R)) (g : SU2) (x : Slice R) (a b : Edge R)
    (h : a ∈ S → b ∉ S) (c : SU2) :
    loss ((turnLine S g * x) a * (turnLine S g * x) b) c +
    loss ((turnLine S g⁻¹ * x) a * (turnLine S g⁻¹ * x) b) c ≤
    2 * loss (x a * x b) c + 2 * (1-halfTrace g) * (lineMark S a + lineMark S b) := by
  by_cases ha : a ∈ S
  · simpa [turnLine,lineMark,ha,h ha,mul_assoc] using loss_turn (x a*x b) c g
  by_cases hb : b ∈ S
  · simpa [turnLine,lineMark,ha,hb] using loss_turn_inner (x a) (x b) c g
  simp [turnLine,lineMark,ha,hb,two_mul]

theorem straight_other (hv : R.Valid) {S : Finset (Edge R)} {d : Fin 3}
    (hs : straight S d) (z : Vertex R) (i j : Fin 3) (hne : i ≠ j) (h : (z,i) ∈ S) :
    (spatialStep z j,i) ∉ S := by
  have hi : i = d := (hs _ h).1
  subst d
  intro he
  have h₁ : (z j).val + 1 = spatialSides R j := (hs _ h).2 j hne.symm
  have h₂ : (spatialStep z j j).val + 1 = spatialSides R j := (hs _ he).2 j hne.symm
  exact step_coord_ne hv z j (Fin.ext (by omega))

#print axioms loss_turn
#print axioms loss_turn_inner
#print axioms turn_pair_loss
#print axioms straight_other
end
end GapChain.Thermal
