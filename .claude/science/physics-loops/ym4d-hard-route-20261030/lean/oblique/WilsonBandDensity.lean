import WilsonBandLimit

/-!
Count exceptions on a single lattice before taking any limits.
A successful interval pays for the next term at no increase in
a finite sum with an endpoint term. An exception costs at most
a factor of 513. We round this up to 2^10 for the count.
-/
noncomputable section
open MeasureTheory YangMills.Wilson StressCharge Filter Finset
open scoped Classical
namespace ObliqueWilson.Wave.Band
open Fold

def failures (ok : ℕ → Prop) (m : ℕ) := ((range m).filter (fun k => ¬ok k)).card

theorem count_step (ok : ℕ → Prop) (m : ℕ) :
    failures ok (m+1) = failures ok m + if ok m then 0 else 1 := by
  rw [failures,failures,range_add_one,filter_insert]
  by_cases h : ok m <;> simp [h]

def augmented (x : ℕ → ℝ) (m : ℕ) := cost x m + 2 * coeff m * x m

theorem count_bound (x : ℕ → ℝ) (ok : ℕ → Prop) (nn : ∀ j, 0 ≤ x j)
    (anti : Antitone x) (drop : ∀ j, ok j → x (j+1) ≤ x j / 1024) (m : ℕ) :
    cost x m ≤ R (10 * failures ok m) * (2 * coeff 0 * x 0) := by
  have s (i : ℕ) : 0 ≤ cost x i :=
    sum_nonneg fun j _ => mul_nonneg (cp _).le (nn _)
  have h (i : ℕ) : augmented x i ≤ R (10 * failures ok i) * (2 * coeff 0 * x 0) := by
    induction i with
    | zero => simp [failures,R,augmented,cost]
    | succ i ih =>
      have e : augmented x (i+1) =
          cost x i + coeff i * x i + 1024 * coeff i * x (i+1) := by
        rw [augmented,cost,cost,sum_range_succ,shifted]
        ring
      rw [count_step]
      split
      next yes =>
        rw [add_zero]
        apply le_trans _ ih
        rw [e,augmented]
        linarith only [mul_le_mul_of_nonneg_left (drop i yes) (cp i).le]
      next =>
        have a : augmented x (i+1) ≤ 513 * augmented x i := by
          rw [e,augmented]
          linarith only [s i,mul_le_mul_of_nonneg_left
            (anti (Nat.le_succ i)) (cp i).le,mul_nonneg (cp i).le (nn i)]
        have z : 0 ≤ augmented x i :=
          add_nonneg (s i) (mul_nonneg (mul_nonneg (by norm_num) (cp i).le) (nn i))
        rw [Nat.mul_add,Nat.mul_one,show R (10 * failures ok i + 10) =
          1024 * R (10 * failures ok i) by unfold R; rw [pow_add]; ring,mul_assoc]
        linarith only [a,z,ih]
  exact (le_add_of_nonneg_right
    (mul_nonneg (mul_nonneg (by norm_num) (cp m).le) (nn m))).trans (h m)

variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G)
  {ι : Type*} (u : ι → Cutoff) (l : Filter ι)
  (space : ∀ k, ∀ᶠ i in l, room (u i) k) (C : ℝ)
  (base : ∀ᶠ i in l, power (u i) G 0 ≤ C * |bare G u 1 (index 0) i|)

include space in
theorem test_of_majorant (G : GaugeModel) [SecondCountableTopology G.Carrier]
    (ok : ι → ℕ → Prop)
    (bound : ∀ᶠ i in l, ∃ x : ℕ → ℝ, power (u i) G ≤ x ∧
      x 0 ≤ C * |bare G u 1 (index 0) i| ∧ Antitone x ∧
      ∀ k, ok i k → x (k+1) ≤ x k / 1024)
    (good : ∀ L : ℕ, ∃ᶠ m in atTop, ∃ᶠ i in l,
      10 * failures (ok i) m + L ≤ m) :
    powerTest u l G := by
  intro ε ep
  obtain ⟨L,hl⟩ := pow_unbounded_of_one_lt (2 * coeff 0 * C / ε) (by norm_num : (1:ℝ) < 2)
  have lt : 2 * coeff 0 * C ≤ R L * ε := (div_le_iff₀ ep).mp hl.le
  refine (good L).mono ?_
  intro m hits
  have avail : ∀ᶠ i in l, ∀ k ∈ range m, room (u i) k :=
    (eventually_all_finset _).mpr (fun k _ => space k)
  refine (hits.and_eventually (avail.and bound)).mono ?_
  rintro i ⟨large,h,x,dom,b,anti,drop⟩
  let j := 10 * failures (ok i) m
  let v := |bare G u 1 (index 0) i|
  have vp : 0 ≤ v := abs_nonneg _
  have a : R j * R L ≤ R m := by
    rw [show R j * R L = R (j+L) from (pow_add _ _ _).symm]
    exact pow_le_pow_right₀ (by norm_num) large
  refine ⟨fun k hk => h k (mem_range.mpr hk),?_⟩
  have nn (k) := (power_nn (u i) G k).trans (dom k)
  have upper : cost (power (u i) G) m ≤ cost x m :=
    sum_le_sum (fun k _ => mul_le_mul_of_nonneg_left (dom k) (cp k).le)
  refine upper.trans ((count_bound x (ok i) nn anti drop m).trans ?_)
  calc
    _ ≤ R j * (2 * coeff 0 * (C * v)) := mul_le_mul_of_nonneg_left
      (mul_le_mul_of_nonneg_left b (mul_nonneg (by norm_num) (cp 0).le)) (R_pos _).le
    _ = R j * (2 * coeff 0 * C) * v := by ring
    _ ≤ R j * (R L * ε) * v := mul_le_mul_of_nonneg_right
      (mul_le_mul_of_nonneg_left lt (R_pos j).le) vp
    _ = ε * (R j * R L) * v := by ring
    _ ≤ ε * R m * v := mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left a ep.le) vp

include ct s space base in
theorem test_of_counts
    (good : ∀ L : ℕ, ∃ᶠ m in atTop, ∃ᶠ i in l,
      10 * failures (expanded (u i) G) m + L ≤ m) :
    powerTest u l G := by
  refine test_of_majorant u l space C G (fun i => expanded (u i) G) ?_ good
  exact base.mono fun i h => ⟨_,le_rfl,h,power_anti ct (u i),fun _ => shrink ct s (u i)⟩

include ct s space base in
theorem many_failures {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
    {A : Axis} {D : ℕ} (P : Rotation A D) (hd : 6 ≤ D)
    (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
    (matchPair : Bridge.matchOne p l G u) (low : ¬Gap A) :
    ∃ L : ℕ, ∀ᶠ m in atTop, ∀ᶠ i in l,
      m < 10 * failures (expanded (u i) G) m + L := by
  by_contra bad
  have good : ∀ L : ℕ, ∃ᶠ m in atTop, ∃ᶠ i in l,
      10 * failures (expanded (u i) G) m + L ≤ m := by
    simpa only [not_exists,not_eventually,not_lt] using bad
  exact low (gap ct s u l p P hd curl matchPair
    ((tests ct s u l).mpr (test_of_counts ct s u l space C base good)))

#print axioms count_bound
#print axioms test_of_majorant
#print axioms test_of_counts
#print axioms many_failures
end ObliqueWilson.Wave.Band
