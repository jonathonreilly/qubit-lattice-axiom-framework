import StapleWindow

/-! Two observations in succession, with a remote plane held
fixed. The unexplained variance is multiplied by at least
(1-q)² in the two steps together. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Response Columns Shear
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}
namespace Strip
variable {s j : ℕ} {H : Finset ℕ} {q : ℝ}

def double (q : ℝ) := q + (1-q)*q

theorem double_range (p : 0 ≤ q) (h : q < 1) : 0 ≤ double q ∧ double q < 1 :=
  ⟨add_nonneg p (mul_nonneg (sub_nonneg.mpr h.le) p),by
    unfold double
    linarith only [sq_pos_of_pos (sub_pos.mpr h)]⟩

def three (t x y : ℕ) : Finset ℕ := insert y (insert x {t})

theorem mem_three {i t x y : ℕ} : i ∈ three t x y ↔ i = y ∨ i = x ∨ i = t := by
  simp [three]

theorem two (w : Window β N s q) (p : 0 ≤ q) (h : q ≤ 1) (hp : 0 < s)
    {x y t : ℕ} (a : s+3 ≤ x) (b : y+s+3 ≤ N) (c : t+s ≤ x)
    (d : x=y ∨ x+s ≤ y)
    (r : Finset ℕ) (hr : ∀ i ∈ r, i+s ≤ x ∨ y+s ≤ i)
    (hg : (planes N r).reads f) :
    seen β (three t x y) f - seen β {t} f ≤ double q * (Q β f - seen β {t} f) := by
  have u : x ≤ y := by omega
  have k := exterior β w p hp a (show x+s+3 ≤ N by omega) (H:={t}) (by simp)
    (by intro i m; simp only [mem_singleton] at m; omega)
    r (by intro i m; have := hr i m; omega) hg
  have z : seen β (three t x y) f - seen β (insert x {t}) f ≤
      q * (Q β f - seen β (insert x {t}) f) := by
    rcases d with rfl|d
    · rw [three,Finset.insert_idem,sub_self]
      exact mul_nonneg p (sub_nonneg.mpr (ceiling β _ _))
    have e : (insert x ({t} : Finset ℕ)).card ≤ 2 :=
      (card_insert_le _ _).trans (by simp)
    exact exterior β w p hp (by omega) b e
      (by intro i m; simp only [mem_insert,mem_singleton] at m; omega)
      r (by intro i m; have := hr i m; omega) hg
  unfold double
  linarith only [z,mul_le_mul_of_nonneg_left k (sub_nonneg.mpr h)]

theorem same {A B : Region N} (e : ∀ x, A.has x ↔ B.has x) :
    A.given ct β f = B.given ct β f := by
  ext U
  have k : A.join U = B.join U := by
    funext V x
    have v := e x
    unfold Region.has at v
    simp only [Region.join,sew,v]
  change (∫ V, weight β (A.join U V) * f (A.join U V) ∂base G N) /
      (∫ V, weight β (A.join U V) ∂base G N) =
    (∫ V, weight β (B.join U V) * f (B.join U V) ∂base G N) /
      (∫ V, weight β (B.join U V) ∂base G N)
  rw [k]

#print axioms double_range
#print axioms two
#print axioms same
end Strip
end ObliqueWilson.Time.Staple
