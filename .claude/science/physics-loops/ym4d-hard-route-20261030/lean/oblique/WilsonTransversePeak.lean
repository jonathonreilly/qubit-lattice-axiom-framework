import WilsonTransverse

/-!
An arbitrarily soft positive excitation forces a large
renormalized prediction at some k on every long enough list.
Take the physical limit at each fixed index on that list.
-/
noncomputable section
open MeasureTheory YangMills.Wilson StressCharge Filter Topology
namespace ObliqueWilson.Wave.Band.Transverse
open Fold
variable {A : Axis} {D : ℕ} (P : Rotation A D) (hd : 6 ≤ D)

include hd in
theorem scale_step (a k : ℕ) :
    4^(k+1) * W P (a+k+1) ≤ max (4^k * W P (a+k))
      (4096 * 4^k * reading A (a+k)) := by
  have u := W_nonnegative P (a+k)
  have t : 4096 ≤ R (2*D) := calc
    (4096:ℝ) = 2^12 := by norm_num
    _ ≤ _ := pow_le_pow_right₀ (by norm_num) (by omega)
  rw [W,mul_max_of_nonneg _ _ (by positivity)]
  apply max_le_max
  · rw [← mul_div_assoc,div_le_iff₀ (R_pos _),pow_succ]
    linarith only [mul_le_mul_of_nonneg_left t (mul_nonneg (by positivity : (0:ℝ) ≤ 4^k) u)]
  · rw [reading,A.realize _ (R_pos _),pow_succ (4:ℝ)]
    exact le_of_eq (by ring)

include hd in
theorem scale_hit (a m : ℕ) {B : ℝ} (early : W P a ≤ B) (late : B < 4^m * W P (a+m)) :
    ∃ k < m, B < 4096 * 4^k * reading A (a+k) := by
  induction m with
  | zero => simp at late; exact (not_le.mpr late early).elim
  | succ m ih =>
    rw [← Nat.add_assoc] at late
    rcases lt_max_iff.mp (late.trans_le (scale_step P hd a m)) with h|h
    · obtain ⟨k,hk,v⟩ := ih h
      exact ⟨k,by omega,v⟩
    · exact ⟨m,by omega,h⟩

theorem sustained (low : ¬Gap A) (n : ℕ) : floorW P < W P n := by
  by_contra e
  have r := R_pos n
  refine low ⟨A.excited,1/(4*R n),by positivity,?_⟩
  intro x hx xp
  exact le_of_not_gt fun lt => e (paid P n x hx xp lt n le_rfl)

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)

def factor (a : ℕ) : ℝ := 20480 * (R a)^8

theorem factor_pos (a : ℕ) : 0 < factor a :=
  mul_pos (by norm_num) (pow_pos (R_pos _) _)

include curl in
theorem transverse_read (a k : ℕ) :
    4096 * 4^k * reading A (a+k) ≤ factor a * 1024^k * (p.u (R (a+k))).pair 0 0 := by
  rw [reading,curl _ (R_pos _)]
  have h := charge_le (p.u (R (a+k)))
  apply (mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left h
    (pow_pos (R_pos _) 8).le) (by positivity : (0:ℝ) ≤ 4096 * 4^k)).trans
  have e : (4:ℝ)^k * (R k)^8 = 1024^k := by
    rw [R,← pow_mul,Nat.mul_comm, pow_mul,← mul_pow]
    norm_num
  rw [factor,show R (a+k) = R a * R k from pow_add _ _ _,mul_pow,← e]
  exact le_of_eq (by ring)

variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) {ι : Type*} (u : ι → Cutoff) (l : Filter ι)
  (w : ι → ℝ) (space : ∀ k, ∀ᶠ i in l, room (u i) k) (matchAxis : matched p G u l w)

include ct matchAxis space in
theorem transfer (j k : ℕ) {b : ℝ}
    (hit : b < factor (j+8) * 1024^k * (p.u (R (j+8+k))).pair 0 0) :
    ∀ᶠ i in l, b < factor (j+8) * (1024^k * (w i ^ 2 * power (u i) G (j+k))) := by
  rw [show j+8+k=j+k+8 by omega] at hit
  have h := ((matchAxis (j+k)).const_mul (factor (j+8) * 1024^k)).eventually
    (lt_mem_nhds hit)
  filter_upwards [h,space (j+k)] with i a y
  rw [← mul_assoc]
  have t := factor_pos (j+8)
  exact lt_of_lt_of_le a (mul_le_mul_of_nonneg_left
    (mul_le_mul_of_nonneg_left ((le_abs_self _).trans (lattice _ ct _ y)) (sq_nonneg _))
    (by positivity))

include P hd curl ct matchAxis space in
theorem peaks (low : ¬Gap A) (j : ℕ) :
    ∀ᶠ m : ℕ in atTop, ∃ k < m, ∀ᶠ i in l,
      4^m * floorW P < factor (j+8) * (1024^k * (w i ^ 2 * power (u i) G (j+k))) := by
  let a := j+8
  have t : Tendsto (fun m : ℕ => (4:ℝ)^m) atTop atTop :=
    tendsto_pow_atTop_atTop_of_one_lt (by norm_num)
  filter_upwards [t.eventually (eventually_ge_atTop (W P a / floorW P))] with m large
  have early := (div_le_iff₀ (floor_pos P)).mp large
  have late := mul_lt_mul_of_pos_left (sustained P low (a+m)) (by positivity : (0:ℝ) < 4^m)
  obtain ⟨k,hk,e⟩ := scale_hit P hd a m early late
  exact ⟨k,hk,transfer p ct u l w space matchAxis j k (e.trans_le (transverse_read p curl a k))⟩

#print axioms scale_step
#print axioms scale_hit
#print axioms sustained
#print axioms transverse_read
#print axioms peaks
end ObliqueWilson.Wave.Band.Transverse
