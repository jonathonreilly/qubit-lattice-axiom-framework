import WilsonPlaneSum

/-! Remove one latest link, without requiring distinct spatial
positions or fixing the order of spatial and temporal eliminations. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Cylinder
open Fold Wave Information Information.Junction Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob
open Temporal
attribute [local instance] suCompact

open Filter
variable (β : ℝ) (bp : 0 < β) {t k : ℕ}

theorem previous {N : ℕ} [NeZero N] (y : Site N) (p : 0 < (y 2).val) :
    ∃ x : Site N, x+Pi.single 2 1 = y ∧ (x 2).val+1 = (y 2).val := by
  refine ⟨y-Pi.single 2 1,sub_add_cancel _ _,?_⟩
  rw [Pi.sub_apply,Pi.single_eq_same,
    show y 2 - 1 = (((y 2).val - 1 : ℕ) : ZMod N) by rw [Nat.cast_sub p]; simp,
    ZMod.val_natCast,Nat.mod_eq_of_lt (by have := (y 2).val_lt; omega)]
  omega

include bp in
theorem remove_one (ht : 5 < t) (h : control β t k) : control β t (k+1) := by
  intro R ε ep
  let a := Real.sqrt ε / 4
  have ap : 0 < a := by unfold a; positivity
  have small : 8*a^2 ≤ ε/2 := by
    unfold a
    rw [div_pow,Real.sq_sqrt ep.le]
    exact le_of_eq (by ring)
  obtain ⟨ι,b,r,A,d⟩ := expansion β (earlier R) bp ap
  filter_upwards [h R ep,h (R.openAt.post meanLink) ep,
    sum_step β bp h (fun j => combineReader β (A j)) ep small] with q old time space
  intro N _ per L l op fit S s f u
  by_cases z : (layer t S).Nonempty
  · obtain ⟨⟨y,i⟩,m⟩ := z
    have e : (y 2).val = t := (mem_filter.mp m).2
    have b' := s.remove m
    by_cases j : i=2
    · subst i
      obtain ⟨g,c,v⟩ := last_time L β l y (by omega) (by omega) u
        (fun w hw => (s.ok w hw).2.trans_eq e.symm)
      rw [v]
      exact time per L l op fit _ b' g c
    obtain ⟨x,rfl,a'⟩ := previous y (by omega)
    have hx : L.a ≤ (x 2).val := by omega
    have top : (x 2).val+1 < L.b := by omega
    obtain ⟨w,v,k⟩ := eliminate L x j hx top β r A u
      (fun z p m => b'.full z (by omega) (by omega)) d
    exact space per L l op fit _ b' w v x (by omega) (fun j => Temporal.leg i (r j)) f k
  have c : (layer t S).card ≤ k := by rw [not_nonempty_iff_eq_empty.mp z]; simp
  exact old per L l op fit S ⟨s.ok,s.full,c⟩ f u

#print axioms previous
#print axioms remove_one
end ObliqueWilson.Time.Cylinder
