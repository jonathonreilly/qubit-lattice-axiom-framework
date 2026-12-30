import WilsonBandSmall
import WilsonBandLimit

/-!
For box depth there is a common design on all sufficiently large
dyadic annuli. The bound uses the original Wilson law. No limit,
matching, reference bound or assumption of a gap is used.
-/
noncomputable section
open MeasureTheory YangMills.Wilson StressCharge
namespace ObliqueWilson.Wave.Band
open Fold

theorem volume_budget (t : ℕ) (big : 128 ≤ t) :
    4 * (((4096:ℝ)*t+1)^4) ≤ 2^t := by
  induction t, big using Nat.le_induction with
  | base => norm_num
  | succ t ht ih =>
    have a : 128 ≤ (t:ℝ) := by exact_mod_cast ht
    have u : 4096*((t:ℝ)+1)+1 ≤ (9/8)*(4096*(t:ℝ)+1) := by linarith only [a]
    rw [Nat.cast_succ,pow_succ (2:ℝ) t]
    have m := pow_le_pow_left₀ (by positivity) u 4
    rw [mul_pow] at m
    linarith only [ih,m,show (0:ℝ) ≤ (4096*t+1)^4 by positivity]

def grid (t i : ℕ) := 1024*t+i*t

theorem grid_inc {t : ℕ} (p : 0 < t) : StrictMono (grid t) :=
  fun _ _ h => Nat.add_lt_add_left (Nat.mul_lt_mul_of_pos_right h p) _

theorem grid_gap (t k : ℕ) : apart (mask (grid t) k 0) (mask (grid t) k 1) t := by
  intro x y e o
  obtain ⟨i,_,rfl⟩ := of_decide_eq_true e
  obtain ⟨j,_,rfl⟩ := of_decide_eq_true o
  unfold grid Nat.dist
  rcases Nat.lt_or_ge i (j+1) with l|l
  · have h := Nat.mul_le_mul_right t (show 2*i+0+1 ≤ 2*j+1 by omega)
    rw [Nat.succ_mul] at h
    simp only [Nat.add_zero] at h ⊢
    omega
  · have h := Nat.mul_le_mul_right t (show 2*j+1+1 ≤ 2*i+0 by omega)
    rw [Nat.succ_mul] at h
    simp only [Nat.add_zero] at h ⊢
    omega

theorem grid_budget (N t : ℕ) [NeZero N] (big : 128 ≤ t) :
    4 * (volumeOn (box N) (mask (grid t) 9 1) : ℝ) ≤ 2^t := by
  have limit (i : ℕ) (hi : mask (grid t) 9 1 i) : i ≤ 2048*t := by
    have u := (within (grid_inc (by omega : 0 < t)) (by decide) hi).2
    norm_num [grid] at u
    omega
  have h := box_volume (N := N) _ limit
  have a : (volumeOn (box N) (mask (grid t) 9 1) : ℝ) ≤
      (2 * (2048*(t:ℝ)) + 1)^4 := by exact_mod_cast h
  rw [show (2:ℝ)*(2048*t)=4096*t by ring] at a
  exact (mul_le_mul_of_nonneg_left a (by norm_num)).trans (volume_budget t big)

variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G)
  (tr : ∀ x, |G.normalizedRealTrace x| ≤ 1)

include ct s tr in
theorem grid_drop (N : ℕ) [NeZero N] {β : ℝ} (small : |β| ≤ 1/64000)
    {t : ℕ} (big : 128 ≤ t) :
    powerAt (box N) β G (2048*t) ≤ powerAt (box N) β G (1024*t) / 1024 := by
  let := probability (N := N) G ct β
  have h := small_absolute (box N) ct s β tr small (k := 9) (by norm_num [R])
    (grid_gap t 9) (grid_budget N t big)
  have z := zero_price (box N) β (k := 9) (by norm_num [R]) h
  have far : grid t (2*2^9) ≤ 2048*t := by norm_num [grid]; omega
  have a : 2 < grid t 0 := by simp only [grid]; omega
  simpa only [grid,zero_mul,add_zero,zero_add] using
    step (box N) ct β s (grid_inc (by omega : 0 < t)) a far le_rfl z

include ct s tr in
theorem small_drop (c : Cutoff) (small : |c.beta| ≤ 1/64000) {k : ℕ} (large : 10 ≤ k) :
    power c G (k+1) ≤ power c G k / 1024 := by
  obtain ⟨j,rfl⟩ := Nat.exists_eq_add_of_le large
  have a : 128 ≤ shell c j := by
    have p : 0 < c.L^c.K := pow_pos (NeZero.pos _) _
    have z : 128 ≤ index j := pow_le_pow_right₀ (by decide : 1 ≤ (2:ℕ)) (show 7 ≤ j+7 by omega)
    exact z.trans (Nat.le_mul_of_pos_left _ p)
  have e : shell c (10+j) = 1024 * shell c j := by
    rw [shell,shell,index,index,show 10+j+7=j+7+10 by omega,pow_add]
    ring
  have u : shell c (10+j+1) = 2048 * shell c j := by
    rw [shell,shell,index,index,show 10+j+1+7=j+7+11 by omega,pow_add]
    ring
  rw [power,power,e,u]
  exact grid_drop ct s tr _ small a

#print axioms volume_budget
#print axioms grid_gap
#print axioms grid_budget
#print axioms grid_drop
#print axioms small_drop
end ObliqueWilson.Wave.Band
