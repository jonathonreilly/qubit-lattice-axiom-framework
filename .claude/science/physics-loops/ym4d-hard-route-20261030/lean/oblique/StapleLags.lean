import StapleSeries
import StapleCollapse
import ArmPhysicalScale

/-! A fixed physical width and enough room on the return arc
give the tenth-power dyadic test for the unfiltered field. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Response Columns Shear Shear.Ward Shear.Ward.Arm
attribute [local instance] Response.countable Response.prob
open Shear.Smear Shear.Probe Shear.Probe.LocalTime StressCharge Filter Topology
open Shear.Probe.LocalTime.Recovery
variable (L : Mesh)
namespace Strip
open Shear.Ward.Arm.Distant
variable {q : ℝ}

def Fits (q : ℝ) : Prop :=
  ∀ M : ℝ, 0 < M → ∃ᶠ n in atTop,
    Window (L.β n) (side L n) (step L n) q ∧
    ∃ m : ℕ, 2*(m*step L n) ≤ L.B n+1 ∧ M * double q ^ m ≤ unitLag L n (step L n)

theorem late (p : 0 < q) (h : q < 1) :
    ∀ᶠ j : ℕ in atTop, R j^10 * q^(2^j-1 : ℕ) ≤ 1 := by
  have e : Tendsto (fun j : ℕ => (2:ℕ)^j) atTop atTop :=
    tendsto_pow_atTop_atTop_of_one_lt (by decide)
  have v := (tendsto_pow_const_mul_const_pow_of_lt_one 10 p.le h).comp e
  filter_upwards [v.eventually (gt_mem_nhds p)] with j t
  have a : R j^10 * q^((2:ℕ)^j) < q := by
    simpa only [R,Function.comp_apply,Nat.cast_pow,Nat.cast_ofNat] using t
  apply le_of_mul_le_mul_right _ p
  rw [mul_assoc,← pow_succ,Nat.sub_add_cancel (one_le_pow₀ (by decide : 1 ≤ (2:ℕ))),one_mul]
  exact a.le

theorem raw_lag (p : 0 < q) (h : q < 1) (fit : Fits L q) (j : ℕ)
    (ok : R j^10 * q^(2^j-1 : ℕ) ≤ 1) : ∃ᶠ n in atTop,
    R j^10 * unitLag L n (height L n j) ≤ 2 * unitLag L n (step L n) := by
  let k : ℕ := 2^j-1
  let M := R j^10 * (4*((k:ℝ)+1))
  have a := R_pos j
  have b : k+1 = 2^j := Nat.sub_add_cancel (one_le_pow₀ (by decide : 1 ≤ (2:ℕ)))
  refine ((fit M (by unfold M; positivity)).and_eventually (room_all L j)).mono ?_
  rintro n ⟨⟨w,m,r,z⟩,l,v⟩
  have d := v j le_rfl
  have g : 4 ≤ height L n j := l.trans (Nat.le_mul_of_pos_left _ (by positivity))
  unfold Shear.Probe.height at g d
  have y := ratio (N:=side L n) (B:=L.B n+1) (L.β n) rfl w p.le h.le m k l
    (by rw [b]; omega) r
  rw [b] at y
  change unitLag L n (height L n j) ≤ q^k * unitLag L n (step L n) + _ at y
  have nn := pow_nonneg (double_range p.le h).1 m
  have x := (mul_nonneg (show 0 ≤ M by unfold M; positivity) nn).trans z
  have c := mul_le_mul_of_nonneg_left y (pow_nonneg a.le 10)
  have u := mul_le_mul_of_nonneg_right ok x
  change R j^10 * q^k * _ ≤ _ at u
  unfold M at z
  linarith only [u,c,z,mul_nonneg (pow_nonneg a.le 10) nn]

theorem dyadic (p : 0 < q) (h : q < 1) (fit : Fits L q) :
    OneLag L (Circle.localBlock L) := by
  refine ⟨2,(late p h).frequently.mono fun j a => ?_⟩
  refine (raw_lag L p h fit j a).mono fun n u => ?_
  have e : lag L (Circle.localBlock L) n 1 = L.Z n^2 * Shear.Ward.Arm.bare L n 0 :=
    Shear.Ward.Arm.sample_eq L n 0
  rw [e,Shear.Ward.Arm.sample_eq,at_step,at_step,show height L n 0 = step L n by
    simp [Shear.Probe.height]]
  linarith only [mul_le_mul_of_nonneg_left u
    (mul_nonneg (sq_nonneg (L.Z n)) (sq_nonneg (L.β n)))]

#print axioms late
#print axioms raw_lag
#print axioms dyadic
end Strip
end ObliqueWilson.Time.Staple
