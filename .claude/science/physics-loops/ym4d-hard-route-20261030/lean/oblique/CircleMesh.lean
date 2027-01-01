import CircleSource

/-! An aligned physical mesh for arbitrary nonnegative bare
couplings and arbitrary normalizations. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear
namespace Circle
open Moments

def units (n : ℕ) := 4 * before n
def sites (n : ℕ) (r : ℝ) := ⌊r * units n⌋₊

theorem units_pos (n : ℕ) : 0 < units n := by unfold units before; positivity

theorem grows : Tendsto (fun n => (units n:ℝ)) atTop atTop := by
  refine tendsto_atTop_mono (f:=fun n : ℕ => (n:ℝ)) ?_ tendsto_natCast_atTop_atTop
  intro n
  apply Nat.cast_le.mpr
  have h : 2^n ≤ (2^n:ℕ)^5 := le_self_pow₀ (by exact Nat.one_le_pow _ _ (by decide)) (by decide)
  unfold units before
  have := Nat.lt_two_pow_self (n:=n)
  omega

theorem round {r : ℝ} (hr : 0 < r) :
    Tendsto (fun n => (units n:ℝ)⁻¹ * sites n r) atTop (𝓝 r) := by
  have h := (tendsto_const_nhds (x:=r)).sub grows.inv_tendsto_atTop
  rw [sub_zero] at h
  have u (n : ℕ) : 0 < (units n:ℝ) := by exact_mod_cast units_pos n
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le h tendsto_const_nhds ?_ ?_
  · intro n
    have l := Nat.lt_floor_add_one (r * units n)
    dsimp only [sites,Pi.inv_apply]
    rw [inv_mul_eq_div,le_div_iff₀ (u n),sub_mul,inv_mul_cancel₀ (u n).ne']
    linarith
  intro n
  dsimp only [sites]
  rw [inv_mul_eq_div,div_le_iff₀ (u n)]
  exact Nat.floor_le (by positivity)

theorem room {r : ℝ} (hr : 0 < r) :
    ∀ᶠ n in atTop, 14 ≤ sites n r ∧ sites n r ≤ units n ^ 2 + 1 := by
  filter_upwards [grows.eventually (eventually_ge_atTop (14/r)),
    grows.eventually (eventually_ge_atTop r)] with n a b
  constructor
  · apply Nat.le_floor
    push_cast
    rw [mul_comm]
    exact (div_le_iff₀ hr).mp a
  apply Nat.le_succ_of_le
  apply Nat.cast_le (α:=ℝ) |>.mp
  rw [Nat.cast_pow,sq]
  exact (Nat.floor_le (by positivity : 0 ≤ r * units n)).trans
    (mul_le_mul_of_nonneg_right b (Nat.cast_nonneg _))

def mesh (β Z : ℕ → ℝ) (bp : ∀ n, 0 ≤ β n) : Mesh where
  B n := units n ^ 2
  β := β
  a n := (units n:ℝ)⁻¹
  Z := Z
  t := sites
  bp := bp
  pos n := inv_pos.mpr (Nat.cast_pos.mpr (units_pos n))
  fine := grows.inv_tendsto_atTop
  fits _ h := room h
  scale _ h := round h

#print axioms grows
#print axioms round
#print axioms room
#print axioms mesh
end Circle
end ObliqueWilson.Time.Shear.Probe.LocalTime
