import WilsonTimeDyadic

/-!
In the absence of a spectral gap the transverse stress signal
has linear cumulative cost. Only the diagonal dyadic values occur.
The rotation and continuum field data remain hypotheses.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset StressCharge Filter
namespace ObliqueWilson.Time.Dyadic
open Wave.Band.Transverse

variable {A : Axis} {D : ℕ} (P : Rotation A D) (hd : 6 ≤ D)
  {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)

def Z (k : ℕ) := (p.u (R (k+8))).pair 0 0

def cumulative (m : ℕ) := ∑ k ∈ range m, 256^k * Z p k

theorem Z_nn (k : ℕ) : 0 ≤ Z p k := by
  have t := (p.u (R (k+8))).bounds.2.1
  simpa [Z,FaceRay.Shell.pair] using t

include curl hd

theorem step (k : ℕ) :
    4 * W P (k+8+1) ≤ W P (k+8) + factor 8 * (256^k * Z p k) := by
  have t := scale_step P hd (k+8) 0
  simp only [pow_zero,one_mul,mul_one,Nat.add_zero,Nat.zero_add,pow_one] at t
  have v : 4096 * reading A (k+8) ≤ factor 8 * (256^k * Z p k) := by
    apply le_of_mul_le_mul_left _ (by positivity : (0:ℝ) < 4^k)
    have h := transverse_read p curl 8 k
    rw [Nat.add_comm 8 k,show (1024:ℝ)^k = 4^k * 256^k by rw [← mul_pow]; norm_num] at h
    unfold Z
    linarith only [h]
  exact t.trans (max_le (le_add_of_nonneg_right
    (mul_nonneg (factor_pos _).le (mul_nonneg (by positivity) (Z_nn p k))))
    (v.trans (le_add_of_nonneg_left (W_nonnegative P _))))

theorem linear (low : ¬Gap A) (m : ℕ) :
    4*W P (m+8) + 3*m*floorW P ≤ 4*W P 8 + factor 8 * cumulative p m := by
  induction m with
  | zero => simp [cumulative]
  | succ m ih =>
    have a := step P hd p curl m
    have b := sustained P low (m+8)
    rw [Nat.cast_succ,show m+1+8=m+8+1 by omega,cumulative,sum_range_succ,← cumulative]
    linarith only [a,b,ih]

theorem growth (low : ¬Gap A) :
    ∀ᶠ m : ℕ in atTop, m*floorW P < factor 8 * cumulative p m := by
  obtain ⟨k,h⟩ := exists_nat_gt (4*W P 8 / floorW P)
  filter_upwards [eventually_ge_atTop k] with m large
  have x : 4*W P 8 < m*floorW P :=
    (div_lt_iff₀ (floor_pos P)).mp (h.trans_le (by exact_mod_cast large))
  have y : (0:ℝ) ≤ m*floorW P := mul_nonneg (by positivity) (floor_pos P).le
  linarith only [x,y,linear P hd p curl low m,W_nonnegative P (m+8)]

#print axioms step
#print axioms linear
#print axioms growth
end ObliqueWilson.Time.Dyadic
