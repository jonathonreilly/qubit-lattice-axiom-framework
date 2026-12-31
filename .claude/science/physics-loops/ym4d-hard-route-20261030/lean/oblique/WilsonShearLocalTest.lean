import WilsonShearLocalSparse

/-! Only pairs in short grids have to match. A nonnegative rescaling
is allowed to vary from grid to grid. Neither the scale nor any
continuum constant appears in the finite inequality. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear

variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α} (K : Momentum p) (P : Shape)
variable {A : Axis} {D : ℕ} (J : Rotation A D) (hd : 6 ≤ D)
variable (L : Mesh) (X : Block L)

def Grids : Prop := ∀ᶠ j in atTop, ∃ w : ℕ → ℝ, (∀ n, 0 ≤ w n) ∧
    ∀ i, i ≤ 2*width j →
      Tendsto (fun n => w n * table L X n j i) atTop (𝓝 (signal K P (time j i)))

def wins (j n : ℕ) : Prop := R j ^ 11 * test L X n j ≤ lag L X n 1
def Wins : Prop := ∃ᶠ j in atTop, ∃ᶠ n in atTop, wins L X j n

theorem limits (g : Grids K P L X) : ∀ᶠ j in atTop, ∃ w : ℕ → ℝ, (∀ n, 0 ≤ w n) ∧
    Tendsto (fun n => w n * lag L X n 1) atTop (𝓝 (signal K P 1)) ∧
    Tendsto (fun n => w n * (R j ^ 11 * test L X n j)) atTop (𝓝 (R j ^ 11 * value K P j)) := by
  filter_upwards [g] with j h
  obtain ⟨w,a,b⟩ := h
  refine ⟨w,a,?_,?_⟩
  · simpa only [anchor,time,Nat.cast_zero,zero_mul,add_zero] using b 0 (Nat.zero_le _)
  have u : Tendsto (fun n => form j (fun i => w n * table L X n j i))
      atTop (𝓝 (value K P j)) := by
    refine tendsto_finsetSum _ fun i x => tendsto_finsetSum _ fun k y => ?_
    rw [mem_range] at x y
    exact (b (i+k) (by omega)).const_mul _
  refine (u.const_mul (R j ^ 11)).congr' ?_
  apply Eventually.of_forall
  intro n
  dsimp only
  rw [test,mul_left_comm (w n)]
  apply congrArg (fun z => R j ^ 11 * z)
  simp only [form,mul_sum]
  refine sum_congr rfl fun i _ => sum_congr rfl fun k _ => ?_
  ring

variable (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)

include hd J curl in
theorem gap_of_wins (g : Grids K P L X) (ok : Wins L X) : Gap A := by
  refine sparse_gap K P J hd curl (C:=signal K P 1) ?_
  refine (ok.and_eventually (limits K P L X g)).mono ?_
  rintro j ⟨h,w,a,b,c⟩
  exact le_of_tendsto_of_tendsto_of_frequently c b
    (h.mono fun n v => mul_le_mul_of_nonneg_left v (a n))

#print axioms limits
#print axioms gap_of_wins
end ObliqueWilson.Time.Shear.Probe.LocalTime
