import Thermal.FluxCluster
import Thermal.SignRegion

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides}

def bitUnit (r : ZMod 2) : SU2 := if r = 0 then 1 else centerMinus

theorem bitUnit_add (r s : ZMod 2) : bitUnit (r+s) = bitUnit r * bitUnit s := by
  have h : ∀ x : ZMod 2, x = 0 ∨ x = 1 := by decide
  have hh : centerMinus * centerMinus = 1 := by
    simpa only [flip_inv] using mul_inv_cancel centerMinus
  rcases h r with rfl|rfl <;> rcases h s with rfl|rfl <;>
    simp [bitUnit,show (1:ZMod 2) + 1 = 0 by decide,hh]

theorem bitUnit_comm (u : SU2) (r : ZMod 2) : u * bitUnit r = bitUnit r * u := by
  unfold bitUnit
  split
  · simp
  exact flip_comm _

theorem bitUnit_inv (r : ZMod 2) : (bitUnit r)⁻¹ = bitUnit (-r) := by
  rw [ZMod.neg_eq_self_mod_two]
  unfold bitUnit
  split <;> simp [flip_inv]

theorem bitUnit_mul (u v : SU2) (r s : ZMod 2) :
    bitUnit r * u * (bitUnit s * v) = bitUnit (r+s) * (u*v) := by
  rw [bitUnit_add,mul_assoc (bitUnit r) u,← mul_assoc u,bitUnit_comm u s]
  simp only [mul_assoc]

theorem bitUnit_back (u : SU2) (r : ZMod 2) :
    (bitUnit r * u)⁻¹ = bitUnit (-r) * u⁻¹ := by
  rw [mul_inv_rev,bitUnit_inv,bitUnit_comm]

def liftBy (c : BitLink N) (U : Config N) : Config N :=
  fun e => bitUnit (c e.1 e.2) * U e

theorem lift_twice (c d : BitLink N) (U : Config N) :
    liftBy c (liftBy d U) = liftBy (c+d) U := by
  funext e
  simp only [liftBy,Pi.add_apply,bitUnit_add,mul_assoc]

theorem lift_undo (c : BitLink N) (U : Config N) : liftBy c (liftBy c U) = U := by
  have he : c+c = 0 := by
    funext x i
    change c x i + c x i = 0
    simpa only [ZMod.neg_eq_self_mod_two] using add_neg_cancel (c x i)
  rw [lift_twice,he]
  funext e
  simp [liftBy,bitUnit]

theorem lift_cont (c : BitLink N) : Continuous (liftBy c) :=
  continuous_pi fun e => continuous_const.mul (continuous_apply e)

theorem lift_integral (c : BitLink N) (f : Config N → ℝ) :
    (∫ U, f (liftBy c U) ∂haar N) = ∫ U, f U ∂haar N := by
  let e := MeasurableEquiv.mulLeft (fun p : Link N => bitUnit (c p.1 p.2))
  have h : MeasurePreserving e (haar N) (haar N) :=
    measurePreserving_pi _ _ (f := fun p : Link N => fun u => bitUnit (c p.1 p.2) * u)
      (fun _ => measurePreserving_mul_left linkHaar _)
  exact h.integral_comp' f

theorem lift_transport (c : BitLink N) (U : Config N) (x : Site N) (i j : Dir) :
    transport (liftBy c U) x i j = bitUnit (bitCurl c x i j) * transport U x i j := by
  simp only [transport,liftBy,bitUnit_back,bitUnit_mul]
  congr 2
  unfold bitCurl
  abel

theorem lift_value (c : BitLink N) (U : Config N) (p : Site N × Plane) :
    plaquetteValue (liftBy c U) p =
      if p ∈ fluxSupport c then -plaquetteValue U p else plaquetteValue U p := by
  simp only [plaquetteValue,lift_transport,support_mem,bitAt,bitUnit]
  split <;> simp_all [halfTrace_centerMinus]

#print axioms bitUnit_add
#print axioms bitUnit_comm
#print axioms bitUnit_inv
#print axioms bitUnit_mul
#print axioms bitUnit_back
#print axioms lift_twice
#print axioms lift_undo
#print axioms lift_cont
#print axioms lift_integral
#print axioms lift_transport
#print axioms lift_value
end
end GapChain.Thermal
