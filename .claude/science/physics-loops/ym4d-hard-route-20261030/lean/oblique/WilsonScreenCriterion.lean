import WilsonScreenFifth

/-!
A finite correction to the limiting fraction 1/5. Either test
can certify each layer. The order of limits is essential.
-/
noncomputable section
open YangMills.Wilson MeasureTheory StressCharge Filter
namespace ObliqueWilson.Response.Screen
open Fold Wave Wave.Band Wave.Band.Transverse

variable {A : Axis} {n : ℕ} (P : Rotation A n) (hd : 6 ≤ n)
  {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
  {ι : Type*} (u : ι → Cutoff) (l : Filter ι)
  (w : ι → ℝ) (space : ∀ k, ∀ᶠ i in l, room (u i) k) (matchAxis : matched p G u l w)

def threshold (j m : ℕ) (B : ℝ) :=
  (m:ℝ) * Real.log 2/5 + Real.log (floorW P / (Transverse.factor (j+8)*B))/10

include P hd curl space matchAxis in
theorem density_floor (low : ¬Gap A) (j : ℕ) :
    ∀ᶠ m : ℕ in atTop, ∀ᶠ i in l, ∀ B : ℝ, 0 < B → w i^2 * power (u i) G j ≤ B →
      threshold P j m B < weakLength (u i) j m := by
  filter_upwards [required P hd p curl u l w space matchAxis low j] with m h
  filter_upwards [h] with i b
  intro B pos start
  have k := Transverse.factor_pos (j+8)
  exact fifth (u i) j m (floor_pos P) (mul_pos k pos)
    (b.trans_le (mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left start k.le)
      (Real.exp_pos _).le))

include P hd curl space matchAxis in
theorem gap_of_layers (j : ℕ)
    (h : ∃ᶠ m : ℕ in atTop, ∃ᶠ i in l, ∃ B : ℝ, 0 < B ∧
      w i^2 * power (u i) G j ≤ B ∧ failures (u i) j m ≤ threshold P j m B) : Gap A := by
  by_contra low
  obtain ⟨m,a,b⟩ := (h.and_eventually
    (density_floor P hd p curl u l w space matchAxis low j)).exists
  obtain ⟨i,⟨B,pos,start,small⟩,k⟩ := (a.and_eventually b).exists
  exact not_lt.mpr ((dominates (u i) j m).trans small) (k B pos start)

#print axioms density_floor
#print axioms gap_of_layers
end ObliqueWilson.Response.Screen
