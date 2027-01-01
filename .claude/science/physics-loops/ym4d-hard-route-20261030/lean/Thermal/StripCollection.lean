import Thermal.StripFamily

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {o : Fin (N 0)} {r d : ℕ} {β w m : ℝ}
variable {ι : Type} {s : Finset ι} {A : ι → Finset (Site N)}

theorem strip_collection (hb : 0 < β) (hd : 0 < d)
    (hN : ∀ i j : Dir, i ≠ j → canReflect N i ∨ canReflect N j)
    (h : stripFamily o r d w m s A) :
    ∃ C : Config N → ℝ, Continuous C ∧ wilsonMean β C ≤ s.card * stripToll β w m d ∧
      ∀ U, endRatio β (s.biUnion A) o r d U (C U) := by
  classical
  induction s using Finset.induction_on with
  | empty =>
    refine ⟨fun _ => 0,continuous_const,?_,?_⟩
    · simp [wilsonMean]
    simpa using strip_empty β o r d
  | @insert i s hi ih =>
    have hs : ∀ j ∈ s, j ∈ insert i s := fun _ hj => Finset.mem_insert_of_mem hj
    have he : i ∈ insert i s := Finset.mem_insert_self ..
    have hp : stripApart (A i) (s.biUnion A) :=
      strip_apart_union fun j hj => h.2 i he j (hs j hj) (by rintro rfl; contradiction)
    obtain ⟨C,cc,mc,rc⟩ := strip_single hb hd hN (h.1 i he)
    obtain ⟨D,cd,md,rd⟩ := ih ⟨fun j hj => h.1 j (hs j hj),
      fun j hj k hk => h.2 j (hs j hj) k (hs k hk)⟩
    refine ⟨fun U => C U + D U,cc.add cd,?_,?_⟩
    · rw [mean_plus β cc cd,Finset.card_insert_of_notMem hi,Nat.cast_add,Nat.cast_one,add_mul,
        one_mul,add_comm]
      exact add_le_add md mc
    rw [Finset.biUnion_insert]
    exact fun U => strip_add hp (rc U) (rd U)

/-- With many strips on each side, the prefactor is linear in their
number. The exponential rate uses only individual strip widths. -/
theorem strip_two {κ : Type} {t : Finset κ} {D : κ → Finset (Site N)} {l k : ℕ}
    {f g : Config N → ℝ} (hb : 0 < β) (hd : 0 < d) (hk : 0 < k)
    (hN : ∀ i j : Dir, i ≠ j → canReflect N i ∨ canReflect N j)
    (h : stripFamily o r d w m s A) (h' : stripFamily o l k w m t D) (hsep : r+d < l)
    (hf : bulkReads (fun x => ribbonHeight o x ≤ r) f)
    (hg : bulkReads (fun x => l+k ≤ ribbonHeight o x) g)
    (cf : Continuous f) (cg : Continuous g) (pf : ∀ X, 0 < f X) (pg : ∀ X, 0 < g X)
    (bf : ∀ X, f X ≤ 1) (bg : ∀ X, g X ≤ 1) :
    |wilsonCov β f g - wilsonCov β (bulkMean β (s.biUnion A) o r d f)
      (bulkMean β (t.biUnion D) o l k g)| ≤
      4 * (s.card * stripToll β w m d) + 4 * (t.card * stripToll β w m k) := by
  obtain ⟨_,cc,mc,rc⟩ := strip_collection hb hd hN h
  obtain ⟨_,ce,me,re⟩ := strip_collection hb hk hN h'
  exact (bulk_two cc ce rc re hsep hf hg cf cg pf pg bf bg).trans
    (add_le_add (mul_le_mul_of_nonneg_left mc (by norm_num))
      (mul_le_mul_of_nonneg_left me (by norm_num)))

#print axioms strip_collection
#print axioms strip_two
end
end GapChain.Thermal
