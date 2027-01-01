import RecoveryLong
import RecoveryCeiling

/-! Grids permits a separate rescaling for each short table.
A positive reference reading makes one common scale possible. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear Polynomial
namespace Recovery
variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α} (K : Momentum p) (P : Shape)

variable (L : Mesh) (Y : Block L)

def weight (n : ℕ) := signal K P 1 / lag L Y n 1

theorem normalize (g : Grids K P L Y) (live : 0 < signal K P 1) :
    (∀ᶠ n in atTop, 0 < lag L Y n 1) ∧ Known K P L Y (weight K P L Y) := by
  have q : ∀ᶠ j in atTop, ∃ w : ℕ → ℝ, (∀ᶠ n in atTop, 0 < lag L Y n 1) ∧
      Tendsto (fun n => w n * lag L Y n 1) atTop (𝓝 (signal K P 1)) ∧
      ∀ i, i ≤ 2*width j →
        Tendsto (fun n => w n * table L Y n j i) atTop (𝓝 (data K P j i)) := by
    filter_upwards [g] with j h
    obtain ⟨w,p,t⟩ := h
    have a : Tendsto (fun n => w n * lag L Y n 1) atTop (𝓝 (signal K P 1)) := by
      simpa only [anchor,time,Nat.cast_zero,zero_mul,add_zero] using t 0 (Nat.zero_le _)
    exact ⟨w,(a.eventually (lt_mem_nhds live)).mono fun n e =>
      pos_of_mul_pos_right e (p n),a,t⟩
  constructor
  · obtain ⟨_,_,p,_⟩ := q.exists
    exact p
  filter_upwards [q] with j h
  obtain ⟨w,p,a,t⟩ := h
  intro i hi
  have d := (((t i hi).div a live.ne').const_mul (signal K P 1))
  rw [mul_div_cancel₀ _ live.ne'] at d
  apply d.congr'
  filter_upwards [a.eventually (lt_mem_nhds live),p] with n e b
  have wn := pos_of_mul_pos_left e b.le
  dsimp [weight]
  field_simp

theorem matching (g : Grids K P L Y) (live : 0 < signal K P 1)
    (ok : Aligned L) (sym : Symmetric L Y) (k : ℕ) :
    Tendsto (fun n => weight K P L Y n * lag L Y n (k+1))
      atTop (𝓝 (signal K P (k+1))) := by
  obtain ⟨a,t⟩ := normalize K P L Y g live
  have h : ∀ᶠ n in atTop, weight K P L Y n * lag L Y n 1 = signal K P 1 :=
    a.mono fun n e => div_mul_cancel₀ _ e.ne'
  rcases Nat.eq_zero_or_pos k with rfl|hk
  · simpa using (tendsto_const_nhds (x:=signal K P 1)).congr' (h.mono fun _ e => e.symm)
  have p := a.mono fun n e => (div_pos live e).le
  apply long_lag K P L Y _ t ok p hk (B:=signal K P 1)
  filter_upwards [p,h,outer L Y sym (2*k)] with n u v z
  exact (mul_le_mul_of_nonneg_left z u).trans_eq v

#print axioms normalize
#print axioms matching
end Recovery
end ObliqueWilson.Time.Shear.Probe.LocalTime
