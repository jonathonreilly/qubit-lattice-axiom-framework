import Thermal.FrameBound
import Thermal.ModeSymmetry

namespace GapChain.Thermal
open Wilson
noncomputable section

def five (u : Triple) : Fin 5 → SU2 := ![1,u 0,u 1,u 2,u 0 * u 1]

def parityOf : Fin 5 → Fin 3 → Bool :=
  ![fun _ => false,axisFlip 0,axisFlip 1,axisFlip 2,fun i => decide (i ≠ 2)]

theorem five_sign (i : Fin 5) (k : Fin 3) (u : Triple) :
    five (changeSigns (axisFlip k) u) i =
      (if parityOf i k then centerMinus else 1) * five u i := by
  fin_cases i <;> fin_cases k <;>
    simp [five,parityOf,changeSigns,axisFlip,signAt,← mul_assoc,flip_comm]

theorem five_turn (i : Fin 5) (g : SU2) (u : Triple) :
    five (turns g u) i = g * five u i * g⁻¹ := by
  fin_cases i <;> simp [five,turns,mul_assoc]

theorem five_continuous (i : Fin 5) : Continuous (fun u => five u i) := by
  fin_cases i <;> simp [five] <;> fun_prop

def wordPair (i j : Fin 5) (u : Triple) := offTrace (five u) i j

theorem wordPair_turn (i j : Fin 5) (u : Triple) (g : SU2) :
    wordPair i j (turns g u) = wordPair i j u := by
  unfold wordPair offTrace
  split
  · rfl
  rw [five_turn,five_turn,show g*five u i*g⁻¹*(g*five u j*g⁻¹)⁻¹ =
    g*(five u i*(five u j)⁻¹)*g⁻¹ by group,tr_cycle,inv_mul_cancel_left]

theorem wordPair_odd (i j : Fin 5) :
    ∃ k, ∀ u, wordPair i j (changeSigns (axisFlip k) u) = -wordPair i j u := by
  by_cases h : i = j
  · exact ⟨0,fun u => by simp [wordPair,offTrace,h]⟩
  have hi : ∀ x y, x ≠ y → ∃ k, parityOf x k ≠ parityOf y k := by decide
  obtain ⟨k,hk⟩ := hi i j h
  refine ⟨k,fun u => ?_⟩
  simp only [wordPair,offTrace,if_neg h,five_sign]
  cases ha : parityOf i k <;> cases hb : parityOf j k <;> simp [ha,hb] at hk
  · simp only [if_true,Bool.false_eq_true,if_false,one_mul,mul_inv_rev,flip_inv,← mul_assoc]
    rw [tr_cycle,tr_flip]
  · simp only [if_true,Bool.false_eq_true,if_false,one_mul,mul_assoc,tr_flip]

theorem wordPair_continuous (i j : Fin 5) : Continuous (wordPair i j) := by
  have ht : Continuous tr2 := by
    have hv : Continuous (fun g : SU2 => g.val) := continuous_subtype_val
    unfold tr2 Matrix.trace
    exact continuous_finsetSum _ fun a _ => hv.matrix_elem a a
  unfold wordPair offTrace
  by_cases h : i = j
  · simp only [if_pos h]
    exact continuous_const
  · simp only [if_neg h]
    exact ht.comp ((five_continuous i).mul (five_continuous j).inv)

#print axioms five_sign
#print axioms five_turn
#print axioms five_continuous
#print axioms wordPair_turn
#print axioms wordPair_odd
#print axioms wordPair_continuous
end
end GapChain.Thermal
