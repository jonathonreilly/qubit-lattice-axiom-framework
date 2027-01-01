import StaplePair

/-! Move the two edges of an interval outwards by a strip
width. Its center lies opposite the pin. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Response Columns Shear
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}
namespace Strip
variable {s j : ℕ} {H : Finset ℕ} {q : ℝ}

theorem past (L : Slab N) (h : f ∈ oddSlab) : L.around.reads f := by
  refine (sourceAndPlane N 0).reads_mono _ ?_ (union_reads 0 h)
  intro x hx
  rw [union_has,on_plane] at hx
  rw [L.in_around]
  have : min (x 2).val (N-(x 2).val) ≤ 1 ∨ (x 2).val = 0 := hx
  have := L.left
  have := L.right
  omega

def arc (B t d : ℕ) := three t (B+t-d) (B+t+d)

def excess (f : Obs G N) (B t d : ℕ) := seen β (arc B t d) f - seen β {t} f

variable {B t d : ℕ} (per : N = 2*B) (h : f ∈ oddSlab)
  (w : Window β N s q) (p : 0 ≤ q) (u : q ≤ 1) (hp : 0 < s)

include per h w p u hp in
theorem expand (room : t+(d+s)+3 ≤ B) (ds : d=0 ∨ s ≤ d) :
    excess β f B t d ≤ double q * excess β f B t (d+s) := by
  let L : Slab N := ⟨B+t-(d+s),B+t+(d+s),by omega,by omega,by omega⟩
  have a : L.a = B+t-(d+s) := rfl
  have b : L.b = B+t+(d+s) := rfl
  have e : planes N (arc B t (d+s)) = edges L {t} := by
    unfold arc three edges
    rw [a,b,insert_comm]
  have z (R : Finset ℕ) (v : (planes N R).sub (fill L {t})) :
      seen β R ((planes N (arc B t (d+s))).given ct β f) = seen β R f := by
    rw [seen,e,inside β L {t} _ (past L h) v]
    rfl
  have l := z {t} (by intro x k; rw [mem]; exact Or.inl ((has _ _).mp k))
  have m := z (arc B t d) (by
    intro x k
    rw [mem,mem_singleton]
    rw [has,arc,mem_three] at k
    omega)
  have v := two β w p u hp (x:=B+t-d) (y:=B+t+d) (t:=t)
    (by omega) (by omega) (by omega) (by omega) (arc B t (d+s))
    (by intro i k; rw [arc,mem_three] at k; omega)
    (project_kept _ _ ct β f)
  unfold arc at m
  unfold arc at v
  rw [m] at v
  unfold arc at l
  rw [l] at v
  exact v

include per h w p u hp in
theorem outer (m : ℕ) (room : t+m*s+3 ≤ B) :
    excess β f B t 0 ≤ (double q)^m * Q β f := by
  have nn : 0 ≤ double q := add_nonneg p (mul_nonneg (sub_nonneg.mpr u) p)
  have iter (k : ℕ) (fit : k ≤ m) :
      excess β f B t 0 ≤ (double q)^k * excess β f B t (k*s) := by
    induction k with
    | zero => simp
    | succ k ih =>
      have j := Nat.mul_le_mul_right s fit
      rw [Nat.succ_mul] at j
      have d : k*s = 0 ∨ s ≤ k*s := by
        rcases k with _|k
        · simp
        exact Or.inr (Nat.le_mul_of_pos_left _ (by omega))
      rw [Nat.succ_mul,pow_succ,mul_assoc]
      exact (ih (by omega)).trans (mul_le_mul_of_nonneg_left
        (expand β per h w p u hp (by omega) d) (by positivity))
  exact (iter m le_rfl).trans (mul_le_mul_of_nonneg_left
    ((sub_le_self _ (Columns.nonneg β _)).trans (ceiling β _ f)) (by positivity))

#print axioms expand
#print axioms outer
end Strip
end ObliqueWilson.Time.Staple
