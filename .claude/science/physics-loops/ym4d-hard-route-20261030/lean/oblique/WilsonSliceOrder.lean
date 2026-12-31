import WilsonSliceErase

/-!
An ordered test using no second differences. Each summand uses
a new conditional law of the original observable. Repeating a
site already removed contributes zero.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Tilt
open Fold Wave Information Response Response.Screen
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N] (β : ℝ) (w : Shift N)
abbrev Order (N : ℕ) := List (Face N × Move)

def benefit : Region N → Order N → ℝ
  | _,[] => 0
  | A,(p,i)::l => fraction A p β i + benefit (erase A p) l

def allowed (l : Order N) :=
  ∀ t ∈ l, w.first.closed.has t.1.val.1 ∧ ¬ w.inner.closed.has t.1.val.1

theorem bound (l : Order N) (ok : allowed w l) (A : Region N) (s : w.inner.closed.sub A) :
    size β w.inner.closed ≤ Real.exp (-benefit β A l) * size β A := by
  induction l generalizing A with
  | nil => simpa [benefit] using monotone A β _ s
  | cons t l ih =>
    obtain ⟨p,i⟩ := t
    have a := ok (p,i) List.mem_cons_self
    have b : 2 < w.first.depth.r p.val.1 := by
      have e := (w.first.in_closed _).mp a.1
      exact (w.first.exterior p.val.1).mpr e
    have v : outside p (src ct N) := by
      intro U V eq
      apply local_mark w.first.depth
      intro y _ hy
      rw [Depth.origin] at hy
      exact eq y (by rintro rfl; omega)
    have c := ih (fun x hx => ok x (List.mem_cons_of_mem _ hx)) (erase A p)
      (retained A p _ s a.2)
    rw [benefit,neg_add_rev,Real.exp_add,mul_assoc]
    exact c.trans (mul_le_mul_of_nonneg_left (decay A p β i v) (Real.exp_pos _).le)

theorem start : size β w.first.closed = corr G N β (2*w.a) := by
  have e : w.layer 0 = w.first := by simp [Shift.layer,Shift.first,cut,min_eq_left w.le]
  have v := w.level_start β
  rw [Shift.level,Shift.nextField,e] at v
  exact v

theorem finish : size β w.inner.closed = corr G N β (2*w.b) - w.far ct β := by
  rw [w.far_eq ct (su_symm 2 (by decide)) (su_cyclic 2 (by decide)),sub_sub_cancel]
  rfl

def enough := ∃ l : Order N, allowed w l ∧ Real.log 257 ≤ benefit β w.first.closed l

theorem signal (h : enough β w) :
    257 * (corr G N β (2*w.b) - w.far ct β) ≤ corr G N β (2*w.a) := by
  obtain ⟨l,ok,c⟩ := h
  have b := bound β w l ok _ (w.inner.closed_sub w.left)
  rw [← finish,← start]
  have e := Real.exp_le_exp.mpr c
  rw [Real.exp_log (by norm_num : (0:ℝ)<257)] at e
  rw [Real.exp_neg,← div_eq_inv_mul,le_div_iff₀' (Real.exp_pos _)] at b
  exact le_trans (mul_le_mul_of_nonneg_right e (energy_nn β _)) b

#print axioms bound
#print axioms signal
end ObliqueWilson.Time.Tilt
