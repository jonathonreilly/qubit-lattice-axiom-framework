import WilsonShearLocalDecay

/-! Physical times on a Wilson mesh for each fixed signed source.
The same lattice spacing in time is used in all terms in the grid. -/
noncomputable section
open MeasureTheory Real Finset StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime
open Smear

variable (L : Mesh) (X : Block L)

def pos (n j i : ℕ) := step L n + i * L.t n (tick j)
def dist (n j i : ℕ) := 2*step L n + i * L.t n (tick j)

theorem sum_pos (n j i k : ℕ) : pos L n j i + pos L n j k = dist L n j (i+k) := by
  unfold pos dist
  ring

theorem placed (j i : ℕ) :
    Tendsto (fun n => L.a n * (dist L n j i:ℝ)) atTop (𝓝 (time j i)) := by
  have r := R_pos j
  have h := (physical L 0).add ((L.scale (tick j) (by unfold tick; positivity)).const_mul (i:ℝ))
  simp only [height,R,pow_zero,one_mul] at h
  apply h.congr'
  apply Eventually.of_forall
  intro n
  unfold dist
  push_cast
  ring

theorem fits (j : ℕ) : ∀ᶠ n in atTop, 4 ≤ step L n ∧
    pos L n j (width j) + X.depth n + 4 ≤ L.B n+1 := by
  have e : time j (width j+width j) < R 2 := by
    have a := (span j (width j+width j) (by omega)).2
    have q : 1 ≤ R j := one_le_pow₀ (by norm_num : (1:ℝ) ≤ 2)
    have b : 1/R j ≤ 1 := (div_le_iff₀ (R_pos j)).mpr (by linarith)
    unfold time
    rw [show R 2 = 4 by norm_num [R]]
    linarith only [a,b]
  filter_upwards [safe L,X.fits 2,
    (placed L j _).eventually_lt (physical L 2) e] with n s h f
  rw [← sum_pos,Nat.cast_add,← two_mul] at f
  have b := lt_of_mul_lt_mul_left f (L.pos n).le
  have u : pos L n j (width j) < height L n 2 := by
    exact_mod_cast lt_of_mul_lt_mul_left b (by norm_num : (0:ℝ) ≤ 2)
  exact ⟨s,by omega⟩

def table (n j i : ℕ) := pair (L.β n) (X.f n) (X.f n) (dist L n j i)
def test (n j : ℕ) := form j (table L X n j)

theorem anchor (n j : ℕ) : table L X n j 0 = lag L X n 1 := by
  simp only [table,dist,lag,zero_mul,add_zero,one_mul,two_mul]

#print axioms placed
#print axioms fits
#print axioms anchor
end ObliqueWilson.Time.Shear.Probe.LocalTime
