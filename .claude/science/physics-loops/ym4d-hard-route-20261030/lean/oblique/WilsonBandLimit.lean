import WilsonBandEvents
import WilsonBandGap

/-!
If the limiting physical data admit low energies arbitrarily
close to zero, there must be arbitrarily late annuli with
nearly agreeing events for every choice of alternating lists.
This uses a bound at one fixed radius.
-/
noncomputable section
open MeasureTheory YangMills.Wilson StressCharge Filter Finset
namespace ObliqueWilson.Wave.Band
open Fold
variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (c : Cutoff)

include ct in
theorem power_anti : Antitone (power c G) := by
  intro j k jk
  let := probability (N := periodN c) G ct c.beta
  let d := box (periodN c)
  let μ := law G (periodN c) c.beta
  let v := fun j => probe d ct c.beta (shell c j)
  have e (j : ℕ) : power c G j = (square μ).q (v j) := by
    change (∫ U, v j U ^ 2 ∂μ) = ∫ U, v j U * v j U ∂μ
    simp only [sq]
  have keep : Kept d (tailMask (shell c k)) (v k) := predict_keep _ _ _
  have early : Kept d (tailMask (shell c j)) (v k) := by
    apply Kept.mono d keep
    simp only [tailMask,decide_eq_true_eq]
    exact fun _ h => ((growing c).monotone jk).trans h
  rw [e,e]
  apply min_square
  change (∫ U, v j U * v k U ∂μ) = ∫ U, v k U * v k U ∂μ
  exact (test_prediction d ct c.beta _ (v k).continuous early).symm.trans
    (test_prediction d ct c.beta _ (v k).continuous keep)

include ct in
theorem start_bound (k : ℕ) : power c G k ≤ power c G 0 :=
  power_anti ct c (Nat.zero_le k)

def expanded (G : GaugeModel) (k : ℕ) : Prop :=
  ∃ (r : ℕ → ℕ) (j : ℕ), StrictMono r ∧ r 0 = shell c k ∧
    r (2*2^j) ≤ shell c (k+1) ∧ 32 ≤ R j ∧ eventGap (box (periodN c)) c.beta G r j

include ct s in
theorem shrink {k : ℕ} (ok : expanded c G k) :
    power c G (k+1) ≤ power c G k / 1024 := by
  let := probability (N := periodN c) G ct c.beta
  obtain ⟨r,j,inc,e,h,p,b⟩ := ok
  have t : fits ct c (k+1) 0 := by
    rw [fits]
    exact ⟨le_rfl,r,j,inc,e,h,zero_price _ _ p (from_events _ _ b)⟩
  simpa only [zero_add] using next_le ct s c t

def earlyCost (K : ℕ) := 2 * ∑ j ∈ range (K+1), coeff j

include ct s in
theorem eventual_cost (K m : ℕ) (ok : ∀ k < m, K ≤ k → expanded c G k) :
    cost (power c G) m ≤ earlyCost K * power c G 0 := by
  let P := power c G
  let B := fun k => if k ≤ K then P 0 else 0
  have first : 0 < m → P 0 ≤ B 0 := fun _ => by simp [B]
  have bound (k) (h : k+1 < m) : P (k+1) ≤ B (k+1) + P k / 1024 := by
    by_cases b : k+1 ≤ K
    · rw [show B (k+1) = P 0 from if_pos b]
      exact (start_bound ct c _).trans (le_add_of_nonneg_right
        (div_nonneg (power_nn c G _) (by norm_num)))
    · rw [show B (k+1) = 0 from if_neg b,zero_add]
      exact shrink ct s c (ok k (by omega) (by omega))
  have sum : cost B m ≤ (∑ k ∈ range (K+1), coeff k) * P 0 := by
    rw [cost,sum_mul]
    let I := (range m).filter fun j => j ≤ K
    have sub : I ⊆ range (K+1) :=
      fun k hk => mem_range.mpr (by have := (mem_filter.mp hk).2; omega)
    simp only [B,mul_ite,mul_zero,← sum_filter]
    exact sum_le_sum_of_subset_of_nonneg sub (fun j _ _ => mul_nonneg (cp j).le (power_nn _ _ _))
  rw [earlyCost,mul_assoc]
  exact (twice_cost P B m (power_nn _ _) first bound).trans
    (mul_le_mul_of_nonneg_left sum (by norm_num))

variable {ι : Type*} (u : ι → Cutoff) (l : Filter ι) [l.NeBot]
  (space : ∀ k, ∀ᶠ i in l, room (u i) k) (C : ℝ)
  (base : ∀ᶠ i in l, power (u i) G 0 ≤ C * |bare G u 1 (index 0) i|)

include ct s space base in
theorem test_of_events (ok : ∀ᶠ k in atTop, ∀ᶠ i in l, expanded (u i) G k) :
    powerTest u l G := by
  obtain ⟨K,h⟩ := eventually_atTop.1 ok
  intro ε ep
  obtain ⟨M,big⟩ := pow_unbounded_of_one_lt (earlyCost K * C / ε) (by norm_num : (1:ℝ)<2)
  refine ((eventually_ge_atTop M).mono ?_).frequently
  intro m hm
  have cond : ∀ᶠ i in l, ∀ k ∈ range m, K ≤ k → expanded (u i) G k := by
    apply (eventually_all_finset _).mpr
    intro k _
    by_cases a : K ≤ k
    · exact (h k a).mono fun i hi _ => hi
    · exact Eventually.of_forall fun _ g => (a g).elim
  have room' : ∀ᶠ i in l, ∀ k ∈ range m, room (u i) k :=
    (eventually_all_finset _).mpr (fun k _ => space k)
  apply Eventually.frequently
  filter_upwards [cond,room',base] with i hi r b
  have t : earlyCost K * C ≤ ε * R m := by
    rw [mul_comm ε]
    exact (div_le_iff₀ ep).mp (big.le.trans (pow_le_pow_right₀ (by norm_num) hm))
  have p : 0 ≤ earlyCost K := mul_nonneg (by norm_num) (sum_nonneg fun k _ => (cp k).le)
  refine ⟨fun k hk => r k (mem_range.mpr hk),?_⟩
  apply (eventual_cost ct s (u i) K m (fun k hk => hi k (mem_range.mpr hk))).trans
  refine (mul_le_mul_of_nonneg_left b p).trans ?_
  rw [← mul_assoc]
  exact mul_le_mul_of_nonneg_right t (abs_nonneg _)

variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  {A : Axis} {D : ℕ} (P : Rotation A D)
  (hd : 6 ≤ D) (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
  (matchPair : Bridge.matchOne p l G u)

include ct s space base P hd curl matchPair in
theorem gap_of_events (ok : ∀ᶠ k in atTop, ∀ᶠ i in l, expanded (u i) G k) : Gap A :=
  gap ct s u l p P hd curl matchPair
    ((tests ct s u l).mpr (test_of_events ct s u l space C base ok))

include ct s space base P hd curl matchPair in
theorem forced (low : ¬Gap A) :
    ∃ᶠ k in atTop, ∃ᶠ i in l, ¬expanded (u i) G k := by
  by_contra bad
  simp only [not_frequently,not_not] at bad
  exact low (gap_of_events ct s u l space C base p P hd curl matchPair bad)

#print axioms shrink
#print axioms eventual_cost
#print axioms test_of_events
#print axioms gap_of_events
#print axioms forced
end ObliqueWilson.Wave.Band
