import WilsonTransversePeak

/-!
Only one renormalized starting value needs a bound. It can be
chosen at any fixed radius. Count exceptions before taking the
physical limit. The slope five comes from 1024 = 4^5.
-/
noncomputable section
open MeasureTheory YangMills.Wilson StressCharge Filter Finset
open scoped Classical
namespace ObliqueWilson.Wave.Band.Transverse
open Fold

theorem count_max (x : ℕ → ℝ) (ok : ℕ → Prop) (m : ℕ) (nn : 0 ≤ x 0)
    (anti : Antitone x) (drop : ∀ j < m, ok j → x (j+1) ≤ x j / 1024)
    (k : ℕ) (hk : k ≤ m) : 1024^k * x k ≤ 1024^(failures ok m) * x 0 := by
  have h : 1024^k * x k ≤ 1024^(failures ok k) * x 0 := by
    induction k with
    | zero => simp [failures]
    | succ i ih =>
      have r := ih (by omega)
      rw [count_step,pow_succ]
      split
      next yes =>
        rw [add_zero]
        linarith only [r,mul_le_mul_of_nonneg_left (drop i hk yes)
          (by positivity : (0:ℝ) ≤ 1024^i)]
      next =>
        rw [pow_succ]
        linarith only [r,mul_le_mul_of_nonneg_left (anti (Nat.le_succ i))
          (by positivity : (0:ℝ) ≤ 1024^i)]
  have inc : failures ok k ≤ failures ok m :=
    card_le_card (filter_subset_filter _ (range_mono hk))
  exact h.trans (mul_le_mul_of_nonneg_right (pow_le_pow_right₀ (by norm_num) inc) nn)

variable {A : Axis} {D : ℕ} (P : Rotation A D) (hd : 6 ≤ D)
  {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
  {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) {ι : Type*} (u : ι → Cutoff) (l : Filter ι)
  (w : ι → ℝ) (space : ∀ k, ∀ᶠ i in l, room (u i) k) (matchAxis : matched p G u l w)
  (j : ℕ) (C : ℝ)

def control (G : GaugeModel) (ok : ℕ → Prop) (i : ι) (m : ℕ) : Prop :=
  ∃ x : ℕ → ℝ, (∀ k, w i ^ 2 * power (u i) G (j+k) ≤ x k) ∧
    x 0 ≤ C ∧ Antitone x ∧ ∀ k < m, ok k → x (k+1) ≤ x k / 1024

include P hd curl ct matchAxis space in
theorem obstruct (low : ¬Gap A) :
    ∃ L : ℕ, ∀ᶠ m in atTop, ∀ᶠ i in l, ∀ ok : ℕ → Prop,
      control u w j C G ok i m → m < 5*failures ok m + L := by
  let F := factor (j+8)
  have fp : 0 < F := factor_pos _
  have rp := floor_pos P
  obtain ⟨L,t⟩ := pow_unbounded_of_one_lt (F*C/floorW P) (by norm_num : (1:ℝ)<4)
  have c := (div_lt_iff₀ rp).mp t
  refine ⟨L,?_⟩
  filter_upwards [peaks P hd p curl ct u l w space matchAxis low j] with m hit
  obtain ⟨k,hk,h⟩ := hit
  filter_upwards [h] with i le
  rintro ok ⟨x,b,b0,a,d⟩
  by_contra! small
  have nn : 0 ≤ x 0 := (mul_nonneg (sq_nonneg _) (power_nn _ _ _)).trans (b 0)
  let n := failures ok m
  have upper : 1024^k * (w i ^ 2 * power (u i) G (j+k)) ≤ 1024^n * C :=
    (mul_le_mul_of_nonneg_left (b k) (by positivity)).trans
      ((count_max x ok m nn a d k hk.le).trans (mul_le_mul_of_nonneg_left b0 (by positivity)))
  apply (not_lt_of_ge _ le)
  calc
    _ ≤ F * (1024^n * C) := mul_le_mul_of_nonneg_left upper fp.le
    _ = 1024^n * (F*C) := by ring
    _ ≤ 1024^n * (4^L * floorW P) := mul_le_mul_of_nonneg_left c.le (by positivity)
    _ = 4^(5*n+L) * floorW P := by rw [pow_add,pow_mul]; ring
    _ ≤ _ := mul_le_mul_of_nonneg_right (pow_le_pow_right₀ (by norm_num) small) rp.le

include P hd curl ct matchAxis space in
theorem gap_of_lists
    (good : ∀ L : ℕ, ∃ᶠ m in atTop, ∃ᶠ i in l, ∃ ok : ℕ → Prop,
      control u w j C G ok i m ∧ 5*failures ok m + L ≤ m) : Gap A := by
  by_contra low
  obtain ⟨L,bad⟩ := obstruct P hd p curl ct u l w space matchAxis j C low
  obtain ⟨_,hits,many⟩ := ((good L).and_eventually bad).exists
  obtain ⟨_,⟨ok,b,e⟩,h⟩ := (hits.and_eventually many).exists
  exact (not_le.mpr (h ok b)) e

#print axioms count_max
#print axioms obstruct
#print axioms gap_of_lists
end ObliqueWilson.Wave.Band.Transverse
