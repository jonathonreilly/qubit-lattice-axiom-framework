import Thermal.SpectralMass
import Thermal.LinkCoordinates

namespace GapChain.Thermal
open Wilson Kernel MeasureTheory
noncomputable section

variable {R : Box}

variable {β : ℝ}

def spine (β : ℝ) (n : ℕ) (u : Fin (n+2) → Slice R) :=
  ∏ i : Fin (n+1), transferKernel β R (u i.castSucc,u i.succ)

theorem spine_cont (β : ℝ) (n : ℕ) :
    Continuous (spine (R := R) β n) := by
  unfold spine
  fun_prop

theorem spine_integrable (β : ℝ) (n : ℕ) (p : PairFn (Slice R)) :
    Integrable (fun u : Fin (n+2) → Slice R =>
      spine β n u * p (u (Fin.last _),u 0)) (copies (sliceHaar R) (n+2)) :=
  Continuous.integrable_of_hasCompactSupport ((spine_cont β n).mul (by fun_prop))
    (HasCompactSupport.of_compactSpace _)

def markedCycle (β : ℝ) (R : Box) (n : ℕ) : PairFn (Slice R) →ₗ[ℝ] ℝ where
  toFun p := ∫ u, spine β n u * p (u (Fin.last _),u 0) ∂copies (sliceHaar R) (n+2)
  map_add' p q := by
    simp only [ContinuousMap.add_apply,mul_add]
    exact integral_add (spine_integrable β n p) (spine_integrable β n q)
  map_smul' c p := by
    simp only [ContinuousMap.smul_apply,RingHom.id_apply,smul_eq_mul]
    simp_rw [mul_left_comm _ c,integral_const_mul]

theorem marked_mono (β : ℝ) (n : ℕ) {p q : PairFn (Slice R)}
    (h : ∀ x y, p (x,y) ≤ q (x,y)) :
    markedCycle β R n p ≤ markedCycle β R n q := by
  refine integral_mono (spine_integrable β n p) (spine_integrable β n q) fun u =>
    mul_le_mul_of_nonneg_left (h _ _) ?_
  exact Finset.prod_nonneg fun _ _ => (transferKernel_pos β R _).le

theorem spine_reindex {X : Type*} (k : X × X → ℝ) (n : ℕ) (u : Fin (n+2) → X) :
    (∏ i : Fin (n+1), k (u i.castSucc,u (finRotate (n+2) i.castSucc))) =
      ∏ i : Fin (n+1), k (u i.castSucc,u i.succ) := by
  apply Finset.prod_congr rfl
  intro i _
  rw [show finRotate (n+2) i.castSucc = i.succ from finRotate_of_lt i.isLt]

theorem marked_total (β : ℝ) (R : Box) (n : ℕ) :
    markedCycle β R n (transferKernel β R) = Z β (n+2) R := by
  rw [Periodic.Z_eq_cyclic]
  refine integral_congr_ae (ae_of_all _ fun u => ?_)
  dsimp only
  rw [Fin.prod_univ_castSucc,finRotate_last]
  rw [spine_reindex]
  rfl

#print axioms spine_cont
#print axioms spine_integrable
#print axioms marked_mono
#print axioms spine_reindex
#print axioms marked_total
end
end GapChain.Thermal
