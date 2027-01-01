import CircleLimit
import RecoveryMean

/-! The comparison entries pass the short-table matches, yet the
mean condition fails on the same mesh in the prescribed limit order. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear
namespace Circle
variable (L : Mesh)

theorem tables (j i : ℕ) :
    Tendsto (fun n => rescale L n * pairAt L n (dist L n j i))
      atTop (𝓝 (Control.data.u (time j i)).V) :=
  match_heat L (fun n => dist L n j i) (by unfold time tick R; positivity) (placed L j i)

def sample (n j : ℕ) := pairAt L n (2 * height L n j)

theorem long (j : ℕ) :
    Tendsto (fun n => rescale L n * sample L n j) atTop (𝓝 (Control.data.u (R j)).V) := by
  apply match_heat L (fun n => 2 * height L n j) (R_pos j)
  simpa only [Nat.cast_mul,Nat.cast_ofNat] using physical L j

def signed (j n : ℕ) := R j ^ 8 * (sample L n j - 64 * sample L n (j+1))

theorem signed_limit (j : ℕ) :
    Tendsto (fun n => rescale L n * signed L j n) atTop (𝓝 (1/4)) := by
  have k := ((long L j).sub ((long L (j+1)).const_mul 64)).const_mul (R j ^ 8)
  have e := Recovery.Example.quarter j
  unfold Recovery.fall Recovery.scaled at e
  rw [R_succ] at e k
  have a : R j^8 * ((Control.data.u (R j)).V - 64 * (Control.data.u (2*R j)).V) = 1/4 :=
    by linarith only [e]
  rw [a] at k
  exact k.congr' (.of_forall fun n => by dsimp [signed]; ring)

def total (m n : ℕ) := ∑ j ∈ range m, signed L j n

theorem limit_sum (m : ℕ) :
    Tendsto (fun n => rescale L n * total L m n) atTop (𝓝 (m/4:ℝ)) := by
  have h := tendsto_finsetSum (range m) (fun j _ => signed_limit L j)
  simpa only [total,mul_sum,sum_const,card_range,nsmul_eq_mul,mul_one_div] using h

theorem lower {c : ℝ} (hc : c < 3/4) (m : ℕ) (hm : 0 < m) :
    ∀ᶠ n in atTop, m * c * sample L n 0 < total L m n := by
  have h := (long L 0).const_mul ((m:ℝ)*c)
  have e : (Control.data.u (R 0)).V = 1/3 := by simpa [Control.data,R] using Control.value 1
  rw [e] at h
  have a : (m:ℝ)*c*(1/3) < (m:ℝ)/4 := by
    linarith only [mul_lt_mul_of_pos_left hc (show 0 < (m:ℝ) by positivity)]
  filter_upwards [h.eventually_lt (limit_sum L m) a] with n hn
  rw [mul_left_comm] at hn
  have p := L.pos n
  exact lt_of_mul_lt_mul_left hn (by unfold rescale; positivity)

theorem no_small_mean :
    ¬ (∀ ε : ℝ, 0 < ε → ∃ᶠ m : ℕ in atTop, ∃ᶠ n in atTop,
      total L m n ≤ m * ε * sample L n 0) := by
  intro h
  obtain ⟨m,k,hm⟩ := ((h (1/2) (by norm_num)).and_eventually (eventually_gt_atTop 0)).exists
  obtain ⟨_,x,y⟩ := (k.and_eventually (lower L (c:=1/2) (by norm_num) m hm)).exists
  exact y.not_ge x

#print axioms tables
#print axioms long
#print axioms signed_limit
#print axioms limit_sum
#print axioms lower
#print axioms no_small_mean
end Circle
end ObliqueWilson.Time.Shear.Probe.LocalTime
