import WilsonShearRefinement
import WilsonShearReading

/-! Only a finite window of spatial averages must be matched and
bounded for a given lower bound on the whole positive spectrum.
All physical identifications and the smallness test are hypotheses. -/
noncomputable section
open MeasureTheory Real Finset StressCharge
namespace ObliqueWilson.Time.Shear.Smear
variable {α : Type*} [MeasurableSpace α] {p : FaceRay.Data α}

open Filter Topology Wave.Band.Transverse

variable {A : Axis} {D : ℕ} (P : Rotation A D) (K : Momentum p) (L : Mesh)

def price (j k : ℕ) (x : ℝ) :=
  4096 * 4^k * (4 * 4^8 * (R (j+k) ^ 8 * x))

theorem price_pos (j k : ℕ) : 0 < price j k 1 := by
  have h := R_pos (j+k)
  unfold price
  positivity

theorem gap_at (hd : 6 ≤ D) (j m : ℕ)
    (curl : ∀ r : ℝ, 0 < r → A.signal r = (p.u r).H)
    (early : W P (j+2) ≤ 4^m * floorW P)
    (matchV : ∀ k < m, Tendsto (fun n => observed L n (R (j+k))) atTop
      (𝓝 (M K (R (j+k)))))
    (test : ∀ k < m, ∃ᶠ n in atTop,
      price j k (observed L n (R (j+k))) ≤ 4^m * floorW P)
    (e : ℝ) (he : e ∈ A.energy) (ep : 0 < e) :
    1 / (4 * R (j+2+m)) ≤ e := by
  by_contra! low
  have late := mul_lt_mul_of_pos_left (paid P _ e he ep low _ le_rfl)
    (show 0 < (4:ℝ)^m by positivity)
  obtain ⟨k,hk,big⟩ := scale_hit P hd (j+2) m early late
  have cont : Continuous (price j k) := by unfold price; fun_prop
  have small := le_of_tendsto_of_frequently
    (cont.continuousAt.tendsto.comp (matchV k hk)) (test k hk)
  rw [show j+2+k = j+k+2 by omega] at big
  exact (not_lt_of_ge small) (big.trans_le (mul_le_mul_of_nonneg_left
    (read_bound K curl (j+k)) (by positivity)))

#print axioms price_pos
#print axioms gap_at
end ObliqueWilson.Time.Shear.Smear
