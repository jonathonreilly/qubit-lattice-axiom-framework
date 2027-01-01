import RadiusRoute

/-! Keep the same pin for an entire outward block. A gap
between successive tests costs a factor of one. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Columns Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

variable {B i j t z y : ℕ} {δ q : ℝ}

def rightExcess (y : ℕ) (f : Obs G N) (δ : ℝ) (t : ℕ) :=
  seen β {t,y} f - seen β {y} f - 128*δ

theorem push (per : N = 2*B) (h : f ∈ oddSlab) (bd : ∀ U, |f U| ≤ 2)
    (hy : y+3 ≤ N) (w : Route β N B δ i j q)
    (lo : 4 ≤ t) (hi : z+2 ≤ y) (e : y+i = B+t) (a : y+j = B+z) :
    rightExcess β y f δ z ≤ q * rightExcess β y f δ t := by
  induction w generalizing t z with
  | skip i j le =>
    rw [one_mul,rightExcess,rightExcess]
    exact sub_le_sub (sub_le_sub (shrink β (by omega) (by omega) hy h
      (by omega) (by omega) (Or.inr rfl)) le_rfl) le_rfl
  | @edge i l k p v =>
    have r : z = t+l := by omega
    subst z
    have u := around β per e (by omega) (by omega) v
    exact transmit β (a:=t) (b:=y) (j:=t+l) (H:={y}) (by omega) (by omega)
      hy (by omega) (by omega) (by simp) h bd (by linarith only [p]) u
  | @chain i j l p q v r il ir =>
    have d := (limits β v).1
    have b := (limits β r).1
    let m := y+j-B
    have em : y+j = B+m := by unfold m; omega
    rw [mul_comm p q,mul_assoc]
    exact (ir (t:=m) (by omega) hi em a).trans
      (mul_le_mul_of_nonneg_left (il lo (by omega) e em) (limits β r).2.1.le)

theorem outward (per : N = 2*B) (h : f ∈ oddSlab) (bd : ∀ U, |f U| ≤ 2)
    {s a : ℕ} (lo : 4 ≤ t) (hi : t+s ≤ a) (room : 2*a ≤ B)
    (w : Route β N B δ i j q) (start : 2*i ≤ B) (len : j ≤ i+s) :
    seen β {t+s} f ≤ q * V β f (2*t) + (1-q)*(V β f (2*a) + 128*δ) := by
  let y := B+t-i
  let z := t+j-i
  obtain ⟨ij,qp,qu⟩ := limits β w
  have e : y+i = B+t := by unfold y; omega
  have b : z+i = t+j := by unfold z; omega
  have v := push β (t:=t) (z:=z) per h bd (by omega) w lo (by omega) e (by omega)
  have u : seen β {t+s} f ≤ seen β {z,y} f := by
    have m : ∀ x ∈ ({t+s} : Finset ℕ), z ≤ x ∧ x ≤ y := by
      intro x l
      simp only [mem_singleton] at l
      omega
    rw [← Radius.inside β (by omega) (by omega) (by omega) h m]
    exact Strip.ceiling β _ _
  have r : seen β {t,y} f ≤ V β f (2*t) :=
    shadow β per lo (by omega) h (by intro x m; simp only [mem_insert,mem_singleton] at m; omega)
  have l : seen β {y} f ≤ V β f (2*a) :=
    shadow β per (by omega) (by omega) h (by intro x m; simp only [mem_singleton] at m; omega)
  unfold rightExcess at v
  linarith only [v,u,mul_le_mul_of_nonneg_left r qp.le,
    mul_le_mul_of_nonneg_left l (sub_nonneg.mpr qu)]

#print axioms push
#print axioms outward
end ObliqueWilson.Time.Staple.Radius
