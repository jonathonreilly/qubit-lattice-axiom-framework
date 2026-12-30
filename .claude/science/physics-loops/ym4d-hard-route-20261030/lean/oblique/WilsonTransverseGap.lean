import WilsonTransverseCount
import WilsonFrequentGap
import WilsonBandRadius

/-!
The transverse test counts any annuli that force the required
drop. The frequent-event version only uses a renormalized fourth
moment at one scale. The last result locates a normalization
obstruction in the strong coupling regime.
-/
noncomputable section
open MeasureTheory YangMills.Wilson StressCharge Filter
namespace ObliqueWilson.Wave.Band.Transverse
open Fold

variable {A : Axis} {D : ℕ} (P : Rotation A D) (hd : 6 ≤ D)
  {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
  {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G)
  {ι : Type*} (u : ι → Cutoff) (l : Filter ι)
  (w : ι → ℝ) (space : ∀ k, ∀ᶠ i in l, room (u i) k) (matchAxis : matched p G u l w)

def drops (c : Cutoff) (G : GaugeModel) (k : ℕ) :=
  power c G (k+1) ≤ power c G k / 1024

include ct in
theorem certify {i : ι} {j m : ℕ} {C : ℝ} (start : w i^2 * power (u i) G j ≤ C)
    (ok : ℕ → Prop) (drop : ∀ k < m, ok k → drops (u i) G (j+k)) :
    control u w j C G ok i m := by
  refine ⟨fun k => w i^2 * power (u i) G (j+k),fun _ => le_rfl,by simpa using start,?_,?_⟩
  · exact fun a b h => mul_le_mul_of_nonneg_left (power_anti ct _ (Nat.add_le_add_left h j))
      (sq_nonneg _)
  · intro k hk y
    dsimp only
    rw [← Nat.add_assoc,mul_div_assoc]
    exact mul_le_mul_of_nonneg_left (drop k hk y) (sq_nonneg _)

include P hd curl ct matchAxis space in
theorem gap_of_drops (j : ℕ) (C : ℝ)
    (ok : ∀ L : ℕ, ∃ᶠ m in atTop, ∃ᶠ i in l,
      w i^2 * power (u i) G j ≤ C ∧
      5*failures (fun k => drops (u i) G (j+k)) m + L ≤ m) : Gap A := by
  apply gap_of_lists P hd p curl ct u l w space matchAxis j C
  intro L
  exact (ok L).mono fun _ h => h.mono fun i e =>
    ⟨fun k => drops (u i) G (j+k),certify ct u w e.1 _ (fun _ _ => id),e.2⟩

include P hd curl ct s matchAxis space in
theorem gap_of_coverage (C : ι → ℝ) (B : ℝ)
    (ok : ∀ L : ℕ, ∃ᶠ m in atTop, ∃ᶠ i in l,
      firstFourth ct (u i) ≤ (C i)^2 ∧ w i^2 * |C i| ≤ B ∧
      5*failures (covered (u i) G) m + L ≤ m) : Gap A := by
  apply gap_of_lists P hd p curl ct u l w space matchAxis 0 B
  intro L
  refine (ok L).mono fun m hits => hits.mono ?_
  rintro i ⟨b,e,h⟩
  obtain ⟨x,dom,x0,anti,drop⟩ := Band.majorant ct s (u i) (abs_nonneg (C i)) (by simpa using b)
  refine ⟨covered (u i) G,⟨fun k => w i^2 * x k,?_,?_,?_,?_⟩,h⟩
  · intro k
    rw [zero_add]
    exact mul_le_mul_of_nonneg_left (dom k) (sq_nonneg _)
  · exact (mul_le_mul_of_nonneg_left x0 (sq_nonneg _)).trans e
  · exact fun _ _ le => mul_le_mul_of_nonneg_left (anti le) (sq_nonneg _)
  · intro k _ t
    rw [mul_div_assoc]
    exact mul_le_mul_of_nonneg_left (drop _ t) (sq_nonneg _)

include P hd curl ct s matchAxis space in
theorem escape (tr : ∀ x, |G.normalizedRealTrace x| ≤ 1) (low : ¬Gap A)
    (j : ℕ) (C : ℝ) :
    ∀ᶠ i in l, |(u i).beta| ≤ 1/64000 → C < w i^2 * power (u i) G j := by
  obtain ⟨L,h⟩ := obstruct P hd p curl ct u l w space matchAxis (j+10) C low
  obtain ⟨m,a,b⟩ := (h.and (eventually_ge_atTop L)).exists
  filter_upwards [a] with i bad small
  by_contra! e
  have bound := (mul_le_mul_of_nonneg_left
    (power_anti ct (u i) (show j ≤ j+10 by omega)) (sq_nonneg (w i))).trans e
  have h := bad (fun _ => True) (certify ct u w bound _ (by
    intro k _ _
    exact small_drop ct s tr (u i) small (by omega)))
  simp [failures] at h
  exact not_lt.mpr b h

#print axioms certify
#print axioms gap_of_drops
#print axioms gap_of_coverage
#print axioms escape
end ObliqueWilson.Wave.Band.Transverse
