import WilsonPlaneCentered

/-! Centered products of the fixture, translated as a whole
so the separating slice has time 5. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Smeared
open Fold Wave
open Information Cylinder Response
attribute [local instance] Response.countable Response.prob
attribute [local instance] Cylinder.suCompact

variable (L K : ℕ) [NeZero L] (j : ℕ) (β : ℝ) {k : ℕ}
  (f : Fin k → Point → ℝ) (I : Finset (Fin k))

def packet : Obs G (siteCount L j K) :=
  ⟨fun U => ∏ i ∈ I, field L K j β (f i) U,by
    apply continuous_finsetProd
    intro i _
    exact (shifted_cont L K j (f i)).sub continuous_const⟩

theorem packet_read {n : ℕ} {up : Bool}
    (h : ∀ i ∈ I, covers L K (f i) (cells n up)) :
    ∃ A : Reader ℝ, ∀ j : ℕ,
      A.uses (links (siteCount L j K) n up) (packet L K j β f I) := by
  induction I using Finset.induction_on with
  | empty =>
    let g : C(Unit,ℝ) := ⟨fun _ => 1,continuous_const⟩
    refine ⟨(parameter Unit).post g,fun j => ?_⟩
    have a : ⇑(packet L K j β f ∅) = fun _ => g () := by ext U; simp [packet,g]
    rw [a]
    exact Reader.uses.post g (preset _ ())
  | @insert i I hi ih =>
    obtain ⟨A,d⟩ := ih (fun a b => h a (mem_insert_of_mem b))
    let g : C(ℝ × ℝ,ℝ) := ⟨fun z => z.1*z.2,by fun_prop⟩
    refine ⟨((centered (scan L K (f i) n up)).pair A).post g,fun j => ?_⟩
    have a : ⇑(packet L K j β f (insert i I)) = fun U =>
        g (field L K j β (f i) U,packet L K j β f I U) := by
      ext U
      simp [packet,g,prod_insert hi]
    rw [a]
    exact Reader.uses.post g ((field_read L K j β (f i) (h i (mem_insert_self _ _))).pair (d j))

theorem recombine :
    centeredMoment G L j K β f =
      test (law G (siteCount L j K) β) (packet L K j β f Iᶜ) (packet L K j β f I) := by
  unfold centeredMoment
  rw [← translate_int (Time.point 5) ct β]
  apply integral_congr_ae
  filter_upwards with U
  exact (prod_mul_prod_compl I (fun i => field L K j β (f i) U)).symm

#print axioms packet_read
#print axioms recombine
end ObliqueWilson.Time.Smeared
