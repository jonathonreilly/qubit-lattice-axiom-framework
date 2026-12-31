import WilsonShearProbeGram

/-! The same source on a given refinement is used at all physical
separations. The test and the witnesses can have different depths. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear
open Fold Wave Response Columns
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ)
namespace Probe
open Smear
variable {B d : ℕ} (per : N = 2*B) (lo : 4 ≤ d) (hi : d+4 ≤ B)

open StressCharge Filter
variable (L : Mesh)

abbrev side (n : ℕ) := 2*(L.B n + 1)
def step (n : ℕ) := L.t n 1 / 2
def height (n j : ℕ) := 2^j * step L n

theorem safe : ∀ᶠ n in atTop, 4 ≤ step L n := by
  filter_upwards [L.fits 1 one_pos] with n h
  unfold step
  omega

theorem safe_height (j : ℕ) : ∀ᶠ n in atTop, 4 ≤ height L n j := by
  filter_upwards [safe L] with n h
  exact h.trans (Nat.le_mul_of_pos_left _ (by positivity))

open Topology in
theorem physical (j : ℕ) :
    Tendsto (fun n => L.a n * (2*(height L n j:ℝ))) atTop (𝓝 (R j)) := by
  have h : Tendsto (fun n => L.a n * (2*(step L n:ℝ))) atTop (𝓝 1) := by
    have b := (L.scale 1 one_pos).sub L.fine
    rw [sub_zero] at b
    apply tendsto_of_tendsto_of_tendsto_of_le_of_le b (L.scale 1 one_pos)
    · intro n
      have u : (L.t n 1:ℝ) ≤ 2*(step L n:ℝ)+1 := by
        exact_mod_cast (show L.t n 1 ≤ 2*step L n+1 by unfold step; omega)
      linarith only [mul_le_mul_of_nonneg_left u (L.pos n).le]
    intro n
    exact mul_le_mul_of_nonneg_left (by exact_mod_cast
      (show 2*step L n ≤ L.t n 1 by unfold step; omega)) (L.pos n).le
  have k := h.const_mul (R j)
  rw [mul_one] at k
  apply k.congr'
  exact .of_forall fun n => by simp only [R,height,Nat.cast_mul,Nat.cast_pow,Nat.cast_ofNat]; ring

structure Block where
  depth : ℕ → ℕ
  f : ∀ n, Fin (depth n) → Obs G (side L n)
  odd : ∀ n i, f n i ∈ oddSlab
  fits : ∀ j, ∀ᶠ n in atTop, height L n j + depth n + 4 ≤ L.B n + 1

def from_clover (m : ℕ → ℕ)
    (c : ∀ n, Fin (m n) → Site (side L n) → ℝ)
    (hc : ∀ n i, Ward.spatial (c n i))
    (room : ∀ j, ∀ᶠ n in atTop, height L n j + m n + 4 ≤ L.B n + 1) :
    Block L where
  depth := m
  f n i := (L.Z n * L.β n) • Columns.expand (c n i) (clover (side L n))
  odd n i := oddSlab.smul_mem _ (on_slice (hc n i))
  fits := room

variable (X Y : Block L)

def corr (n j : ℕ) :=
  pair (L.β n) (X.f n) (Y.f n) (height L n j + height L n j)

theorem test_lower (j : ℕ) :
    ∀ᶠ n in atTop, 2*corr L X Y n j - corr L Y Y n j ≤ corr L X X n j := by
  filter_upwards [safe_height L j,X.fits j,Y.fits j] with n ha hx hy
  have b : 8 ≤ L.B n + 1 := by omega
  exact dual (L.β n) (N:=side L n) (B:=L.B n+1) (d:=L.B n+1-4) rfl
    (by omega) (by omega) (X.f n) (Y.f n) (X.odd n) (Y.odd n) ha (by omega) (by omega)

theorem positive (j : ℕ) : ∀ᶠ n in atTop, 0 ≤ corr L X X n j := by
  filter_upwards [safe_height L j,X.fits j] with n ha hx
  have lo : 4 ≤ L.B n+1-4 := by omega
  have hi : L.B n+1-4+4 ≤ L.B n+1 := by omega
  have h : height L n j + X.depth n ≤ L.B n + 1 - 4 := by omega
  rw [corr,← packets (L.β n) (N:=side L n) rfl lo hi _ _ (X.odd n) (X.odd n) ha h ha h]
  exact nonneg _ _

#print axioms physical
#print axioms from_clover
#print axioms test_lower
#print axioms positive
end Probe
end ObliqueWilson.Time.Shear
