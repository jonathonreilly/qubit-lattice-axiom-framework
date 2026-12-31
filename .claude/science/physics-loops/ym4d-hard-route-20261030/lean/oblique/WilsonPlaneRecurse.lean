import WilsonPlaneUniformStep

/-! Induct first on the depth and within each depth on the
number of links at the last time. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.LocalTrial
open Fold Wave Information Information.Junction Information.Patch Overlap.Two
open Response Cylinder
attribute [local instance] Response.countable Response.prob Cylinder.suCompact
open Temporal

variable (β : ℝ) (bp : 0 < β) {t k : ℕ}

include bp in
theorem reduce_count (ht : 5 < t) (h : uniformAt β t k) : uniformAt β t (k+1) := by
  intro d R ε ep
  let a := Real.sqrt ε / 4
  have ap : 0 < a := by unfold a; positivity
  have small : 8*a^2 ≤ ε/2 := by
    unfold a
    rw [div_pow,Real.sq_sqrt ep.le]
    exact le_of_eq (by ring)
  obtain ⟨ι,_,r,A,u⟩ := expansion β (earlier R) bp ap
  filter_upwards [h d R ep,h d (R.openAt.post meanLink) ep,
    apply_sum β h d (fun j => combineReader β (A j)) ep small] with q old time space
  intro N _ size L l op fit S b f p
  by_cases z : (layer t S).Nonempty
  · obtain ⟨⟨y,i⟩,m⟩ := z
    have e : (y 2).val = t := (mem_filter.mp m).2
    by_cases j : i=2
    · subst i
      obtain ⟨g,c,v⟩ := temporal L β y (by omega) (by omega) p
        (fun w hw => (b.ok w hw).2.trans_eq e.symm)
      rw [v q]
      exact time size L l op fit _ (cut_link b m) g c
    obtain ⟨x,rfl,z⟩ := previous y (by omega)
    obtain ⟨a,T,o,w,v,y⟩ := spatial L β l x j (by omega) (by omega) r A b m p (by omega) u
    exact space size L l op fit T o w v x (by omega) a (fun j => Temporal.leg i (r j)) f y
  have c : (layer t S).card ≤ k := by rw [not_nonempty_iff_eq_empty.mp z]; simp
  exact old size L l op fit S ⟨b.ok,c,b.near⟩ f p

theorem lower_depth (h : ∀ n, uniformAt β t n) : uniformAt β (t+1) 0 := by
  intro d R ε ep
  filter_upwards [h (Fintype.card R.I) d R ep] with q a
  intro N _ size L l op fit S b f p
  obtain ⟨T,u,k,v⟩ := p.thin
  obtain ⟨Y,y,z⟩ := fill b
  exact a size L l op (by omega) T
    ⟨fun e m => lower_level z e (y (u m)),
      (card_filter_le _ _).trans k,fun e m => b.near e (u m)⟩ f v

#print axioms reduce_count
#print axioms lower_depth
end ObliqueWilson.Time.LocalTrial
