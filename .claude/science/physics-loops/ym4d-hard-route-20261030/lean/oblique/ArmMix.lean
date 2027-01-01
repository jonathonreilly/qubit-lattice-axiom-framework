import ArmIterate

/-! Run the same update at each step. The number of steps can
depend on the mesh and the requested accuracy. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Shear.Ward
open Fold Wave Response Columns Information Information.Junction Overlap.Two
attribute [local instance] Response.countable Response.prob
namespace Arm
variable {N : ℕ} [NeZero N] (β : ℝ)

namespace Bath
variable (D : Region N)

theorem approximate (f : Obs G N) {w δ : ℝ} (hw : 0 < w) (hd : 0 < δ) :
    ∀ᶠ m : ℕ in Filter.atTop,
      w * Q β (run β D m f) ≤ w * Q β (D.given ct β f) + δ := by
  obtain ⟨K,b⟩ := speed β D f
  have a : Filter.Tendsto (fun m : ℕ => (m:ℝ)) Filter.atTop Filter.atTop :=
    tendsto_natCast_atTop_atTop
  filter_upwards [a.eventually_ge_atTop (w*K/δ),a.eventually_ge_atTop 1] with m hm h
  apply le_of_mul_le_mul_left _ (show 0 < (m:ℝ) by linarith only [h])
  linarith only [(div_le_iff₀ hd).mp hm,mul_le_mul_of_nonneg_left (b m).2 hw.le]

open Smear Probe Probe.LocalTime StressCharge Filter Topology
open Probe.LocalTime.Recovery
variable (L : Mesh)
open Distant

def MixAt (C : ℝ) (r j n : ℕ) :=
  ∃ A : Slab (side L n), A.a = 5 ∧ A.opposed ∧
    ∃ m : ℕ, multiplier r j * Q (L.β n)
      (run (L.β n) (Information.both A) m (placedStress L n j)) ≤ C * readings L n 0

def Mix (r : ℕ) : Prop := ∃ C : ℝ, ∃ᶠ j in atTop, ∃ᶠ n in atTop, MixAt L C r j n

theorem sufficient {C : ℝ} {r j n : ℕ} (h : MixAt L C r j n) (a : Ready L j n) :
    multiplier r j * readings L n j ≤ C * readings L n 0 := by
  obtain ⟨A,l,o,m,t⟩ := h
  obtain ⟨_,u⟩ := speed (L.β n) (Information.both A) (placedStress L n j)
  rw [← predict L a A l o le_rfl]
  exact (mul_le_mul_of_nonneg_left (u m).1 (by unfold multiplier; positivity)).trans t

theorem reachable {C : ℝ} {r j n : ℕ} (a : Ready L j n) (live : 0 < readings L n 0)
    (b : multiplier r j * readings L n j ≤ C * readings L n 0) :
    MixAt L (C+1) r j n := by
  obtain ⟨A,l,o,_⟩ := attained L a
  have w : 0 < multiplier r j := by have := R_pos j; unfold multiplier; positivity
  obtain ⟨m,u⟩ := (approximate (L.β n) (Information.both A) (placedStress L n j) w live).exists
  rw [predict L a A l o le_rfl] at u
  refine ⟨A,l,o,m,?_⟩
  linarith only [u,b]

#print axioms approximate
#print axioms sufficient
#print axioms reachable
end Bath
end Arm
end ObliqueWilson.Time.Shear.Ward
