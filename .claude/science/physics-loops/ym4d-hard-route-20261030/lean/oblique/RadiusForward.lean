import RadiusPin

/-! The distant plane is inside two different slabs. Screening
through the later slab pays for the variance due to the pin. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

variable {B d s t a : ℕ} {K δ : ℝ}

theorem forward (per : N = 2*B) (lo : 4 ≤ t) (hi : t+s ≤ a) (room : 2*a ≤ B)
    (sz : 2 ≤ s) (off : 2*(d+s) ≤ B)
    (h : f ∈ oddSlab) (bd : ∀ U, |f U| ≤ 2) (p : 1 ≤ K)
    (w : Pin β N B d s K δ) :
    seen β {t+s} f ≤ Binary.factor (K+1) * V β f (2*t) +
      (1-Binary.factor (K+1)) * (V β f (2*a) + 128*δ) := by
  let y := B+t-d
  have eq : y+d = B+t := by unfold y; omega
  have k : 1 ≤ K+1 := by linarith only [p]
  have e := around β per eq (by omega) (by omega) w
  have c := transmit β (a:=t) (b:=y) (j:=t+s) (H:={y}) (by omega) (by omega)
    (by omega) (by omega) (by omega) (by simp) h bd k e
  have r : seen β {t,y} f ≤ V β f (2*t) := by
    apply shadow β per lo (by omega) h
    intro i m
    simp only [mem_insert,mem_singleton] at m
    omega
  have l : seen β {y} f ≤ V β f (2*a) := by
    apply shadow β per (by omega) (by omega) h
    intro i m
    simp only [mem_singleton] at m
    omega
  obtain ⟨u,v⟩ := range_factor k
  linarith only [c,fewer β (t+s) y f,mul_le_mul_of_nonneg_left r u.le,
    mul_le_mul_of_nonneg_left l (sub_nonneg.mpr v.le)]

theorem backward (per : N = 2*B) (lo : 4 ≤ t) (hi : 2*t+6 ≤ B)
    (off : 2*(d+s) ≤ B)
    (h : f ∈ oddSlab) (bd : ∀ U, |f U| ≤ 2) (p : 1 ≤ K)
    (w : Pin β N B d s K δ) :
    seen β {t,B+t+d} f - seen β {t} f - 128*δ ≤
      Binary.factor K * (seen β {t,B+t+d+s} f - seen β {t} f - 128*δ) := by
  have e := along β (t:=t) (by omega) w
  rw [show ({t,B+t+d} : Finset ℕ) = {B+t+d,t} by ext; simp [or_comm]]
  exact transmit β (a:=t) (b:=B+t+d+s) (j:=B+t+d) (H:={t}) (by omega)
    (by omega) (by omega) (by omega) (by omega) (by simp) h bd p e

#print axioms forward
#print axioms backward
end ObliqueWilson.Time.Staple.Radius
