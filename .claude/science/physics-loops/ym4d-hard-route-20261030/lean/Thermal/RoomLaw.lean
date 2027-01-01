import Thermal.RoomTwo
import Thermal.PinWitness

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
open Kernel Wilson.Periodic Wilson.Assembly ShortSteps
variable {R : Box} {β : ℝ} {t : ℕ} {k : PairFn (Slice R)}

def roomLift (t : ℕ) (H : PairFn (Slice R))
    (z : Config (sides (t+t+2) R) × Config (sides (t+t+2) R)) :=
  H ((pinEnds t R z.1).1,(pinEnds t R z.2).2)

theorem room_lift_reads {r l d : ℕ} (hs : l+d ≤ t+1) (H : PairFn (Slice R)) :
    roomReads (N := sides (t+t+2) R) (fun e => ribbonHeight (pinMid t t) e.1 ≤ r)
      (fun e => l+d ≤ ribbonHeight (pinMid t t) e.1) (roomLift t H) := by
  intro X Y V W ha hb
  apply congrArg H
  refine Prod.ext ?_ ?_
  · funext e
    exact ha (site (t+t+2) R (pinMid t t,e.1),e.2.succ)
      ((pin_height_mid R t _ rfl).trans_le (Nat.zero_le _))
  funext e
  exact hb (site (t+t+2) R (Fin.last _,e.1),e.2.succ)
    (hs.trans_eq (pin_height_last R t _ rfl).symm)

def roomRow (k H : PairFn (Slice R)) : C(Slice R,ℝ) :=
  ⟨fun y => ∫ x, marginal k x ^ 2 * H (x,y) ∂sliceHaar R,by
    simpa only [Measure.restrict_univ] using
      continuous_parametric_integral_of_continuous (μ := sliceHaar R)
        (f := fun y x => marginal k x ^ 2 * H (x,y))
        (by unfold Function.uncurry; fun_prop) (isCompact_univ : IsCompact (Set.univ : Set (Slice R)))⟩

theorem room_independent (hb : 0 < β) (t : ℕ) (H : PairFn (Slice R)) :
    let K := cylinder β R t
    wilsonMean β (fun Y => wilsonMean β (fun X => roomLift t H (X,Y))) =
      weighted (pinRef K) H / costMass K := by
  let K := cylinder β R t
  let M := costMass K
  have hm : M ≠ 0 := (cost_pos (cylinder_strict β R t)).ne'
  have hx (Y : Config (sides (t+t+2) R)) :
      wilsonMean β (fun X => roomLift t H (X,Y)) = pinRight t (roomRow K H) Y / M := by
    let f : C(Slice R,ℝ) := ⟨fun x => H (x,(pinEnds t R Y).2),
      H.continuous.comp (continuous_id.prodMk continuous_const)⟩
    change wilsonMean β (pinLeft t f) = _
    rw [pin_left_mean hb,← weighted_sides,pin_last_weight]
    rfl
  have hy (f : Config (sides (t+t+2) R) → ℝ) :
      wilsonMean β (fun Y => f Y / M) = wilsonMean β f / M := by
    simp only [wilsonMean,← mul_div_assoc,integral_div]
    exact div_right_comm ..
  dsimp only
  simp_rw [hx]
  rw [hy,pin_right_mean hb,pin_last_weight]
  change (∫ y, marginal K y ^ 2 * roomRow K H y ∂sliceHaar R) / M / M = weighted (pinRef K) H / M
  congr 1
  rw [div_eq_iff hm,weighted,← integral_mul_const,integral_prod_symm _ (ribbon_int (by fun_prop))]
  refine integral_congr_ae (ae_of_all _ fun y => ?_)
  simp only [roomRow,ContinuousMap.coe_mk,← integral_const_mul]
  refine integral_congr_ae (ae_of_all _ fun x => ?_)
  have he : M * pinRef K (x,y) ^ 2 = marginal K x ^ 2 * marginal K y ^ 2 :=
    pin_ref_eq (cylinder_strict β R t) _
  linear_combination -H (x,y) * he

theorem room_bias_law (hb : 0 < β) (t : ℕ) (H : PairFn (Slice R)) :
    let K := cylinder β R t
    roomBias β (roomLift t H) = (weighted K H - weighted (pinRef K) H) / costMass K := by
  dsimp only [roomBias]
  rw [room_independent hb t H,sub_div]
  exact congrArg (· - weighted (pinRef (cylinder β R t)) H / costMass (cylinder β R t))
    (pin_law hb t H)

#print axioms room_lift_reads
#print axioms room_independent
#print axioms room_bias_law
end
end GapChain.Thermal
