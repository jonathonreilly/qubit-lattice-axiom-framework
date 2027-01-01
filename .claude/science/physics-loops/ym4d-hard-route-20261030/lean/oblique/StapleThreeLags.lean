import StapleThreePlanes

/-! Dyadic decay from three-plane questions on arbitrarily
fine cutoffs of the same mesh. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Response Columns Shear Shear.Ward Shear.Ward.Arm
attribute [local instance] Response.countable Response.prob
namespace Triple
open Strip
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery
open Shear.Ward.Arm.Distant
variable (L : Mesh)

def Tests (d : ℕ) (k : ℝ) : Prop :=
  ∃ᶠ n in atTop, 1 ≤ (step L n:ℝ)^d * unitLag L n (step L n) ∧
    Outward (L.β n) (side L n) (L.B n+1) (step L n) k ∧
    Returning (L.β n) (side L n) (L.B n+1) (step L n) d

variable {d : ℕ} {k : ℝ} (p : 1 ≤ k) (w : Tests L d k)
  (room : ∀ᶠ n in atTop, 2*(step L n*step L n) ≤ L.B n+1)

include p w room

theorem readings_bound (j : ℕ) (ok : R j^10 * Binary.factor k^(2^j-1 : ℕ) ≤ 1) :
    ∃ᶠ n in atTop, R j^10 * unitLag L n (height L n j) ≤ 2 * unitLag L n (step L n) := by
  let m : ℕ := 2^j-1
  have a := R_pos j
  have e : m+1 = 2^j := Nat.sub_add_cancel (one_le_pow₀ (by decide : 1 ≤ (2:ℕ)))
  have t : Tendsto (fun n => (step L n:ℝ)) atTop atTop :=
    tendsto_natCast_atTop_atTop.comp (Mixing.long L)
  refine (w.and_eventually (room.and ((room_all L j).and
    (t.eventually_ge_atTop (R j^10 * (4*(m:ℝ))))))).mono ?_
  rintro n ⟨⟨v,f,b⟩,r,⟨l,u⟩,z⟩
  have c := u j le_rfl
  have low : 4 ≤ height L n j := l.trans (Nat.le_mul_of_pos_left _ (by positivity))
  unfold Shear.Probe.height at c low
  have g := Triple.finite (N:=side L n) (B:=L.B n+1) (L.β n) rfl l r p f b v m
    (by rw [e]; omega)
  rw [e] at g
  change (step L n:ℝ) * unitLag L n (height L n j) ≤ _ * unitLag L n (step L n) at g
  have h : 0 < (step L n:ℝ) := by exact_mod_cast (show 0 < step L n by omega)
  have y : 0 < unitLag L n (step L n) :=
    pos_of_mul_pos_right (zero_lt_one.trans_le v) (by positivity)
  have d : R j^10 * ((step L n:ℝ)*Binary.factor k^m + 4*m) ≤ 2*step L n := by
    change R j^10 * Binary.factor k^m ≤ 1 at ok
    linarith only [mul_le_mul_of_nonneg_left ok h.le,z]
  apply le_of_mul_le_mul_left _ h
  linarith only [mul_le_mul_of_nonneg_left g (pow_nonneg a.le 10),
    mul_le_mul_of_nonneg_right d y.le]

theorem dyadic : OneLag L (Circle.localBlock L) := by
  obtain ⟨l,u⟩ := Binary.range_factor p
  refine ⟨2,(Strip.late l u).frequently.mono fun j a => ?_⟩
  refine (readings_bound L p w room j a).mono fun n v => ?_
  have e : lag L (Circle.localBlock L) n 1 = L.Z n^2 * Shear.Ward.Arm.bare L n 0 :=
    Shear.Ward.Arm.sample_eq L n 0
  rw [e,Shear.Ward.Arm.sample_eq,at_step,at_step,show height L n 0 = step L n by
    simp [Shear.Probe.height]]
  linarith only [mul_le_mul_of_nonneg_left v
    (mul_nonneg (sq_nonneg (L.Z n)) (sq_nonneg (L.β n)))]

#print axioms readings_bound
#print axioms dyadic

end Triple
end ObliqueWilson.Time.Staple
