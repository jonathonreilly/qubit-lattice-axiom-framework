import WilsonSliceJensen

/-!
The fractions for adjacent intervals add, including when a
plaquette sits entirely in their common time plane.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information
open Fold Wave Split

variable {N : ℕ} [NeZero N] (L : Slab N)

theorem upper (x : Site N) :
    side true (L.depth.r x) ↔ L.a ≤ (x 2).val ∧ (x 2).val ≤ L.b := L.exterior _

theorem lower (x : Site N) :
    side false (L.depth.r x) ↔ (x 2).val ≤ L.a ∨ L.b ≤ (x 2).val := by
  simpa [Slab.around,Region.has,side] using L.in_around x

theorem step_time (x : Site N) (h : (x 2).val+1 < N) (a : Fin 4) :
    ((x+Pi.single a 1 : Site N) 2).val = (x 2).val ∨
      ((x+Pi.single a 1 : Site N) 2).val = (x 2).val+1 := by
  rcases Slab.inc x a with e|e
  · exact Or.inl (congrArg ZMod.val e)
  right
  rw [e,show x 2 + 1 = (((x 2).val + 1 : ℕ) : ZMod N) by simp,ZMod.val_natCast,Nat.mod_eq_of_lt h]

theorem seam (A B : Slab N) (l : L.a = A.a) (r : L.b = B.b) (m : A.b = B.a)
    (p : Face N) :
    fraction L.depth true p = fraction A.depth true p + fraction B.depth true p := by
  have a := A.span
  have b := B.span
  have e := L.right
  obtain ⟨⟨x,i,j⟩,h⟩ := p
  by_cases hi : (x 2).val+1 < N
  · have f := step_time x hi i
    have g := step_time x hi j
    by_cases k : (x 2).val < A.b
    · have v : ¬whole B.depth true ⟨(x,i,j),h⟩ := by simp only [whole,upper]; omega
      have t : whole L.depth true ⟨(x,i,j),h⟩ ↔ whole A.depth true ⟨(x,i,j),h⟩ := by
        simp only [whole,upper]; omega
      have u : whole L.depth false ⟨(x,i,j),h⟩ ↔ whole A.depth false ⟨(x,i,j),h⟩ := by
        simp only [whole,lower]; omega
      by_cases a1 : whole L.depth true ⟨(x,i,j),h⟩
      · by_cases a2 : whole L.depth false ⟨(x,i,j),h⟩
        · simp [fraction,v,a1,a2,t.mp a1,u.mp a2]
        · simp [fraction,v,a1,a2,t.mp a1,mt u.mpr a2]
      · simp [fraction,v,a1,mt t.mpr a1]
    rcases (le_of_not_gt k).eq_or_lt with eq|lt
    · by_cases z : ((x+Pi.single i 1 : Site N) 2).val = A.b ∧
          ((x+Pi.single j 1 : Site N) 2).val = A.b
      · have g1 : whole A.depth true ⟨(x,i,j),h⟩ := by simp only [whole,upper]; omega
        have g2 : whole B.depth true ⟨(x,i,j),h⟩ := by simp only [whole,upper]; omega
        have g3 : whole L.depth true ⟨(x,i,j),h⟩ := by simp only [whole,upper]; omega
        have g4 : whole A.depth false ⟨(x,i,j),h⟩ := by simp only [whole,lower]; omega
        have g5 : whole B.depth false ⟨(x,i,j),h⟩ := by simp only [whole,lower]; omega
        have g6 : ¬whole L.depth false ⟨(x,i,j),h⟩ := by simp only [whole,lower]; omega
        norm_num [fraction,g1,g2,g3,g4,g5,g6]
      have g1 : ¬whole A.depth true ⟨(x,i,j),h⟩ := by simp only [whole,upper]; omega
      have g2 : whole B.depth true ⟨(x,i,j),h⟩ := by simp only [whole,upper]; omega
      have g3 : whole L.depth true ⟨(x,i,j),h⟩ := by simp only [whole,upper]; omega
      have g5 : ¬whole B.depth false ⟨(x,i,j),h⟩ := by simp only [whole,lower]; omega
      have g6 : ¬whole L.depth false ⟨(x,i,j),h⟩ := by simp only [whole,lower]; omega
      simp [fraction,g1,g2,g3,g5,g6]
    · have v : ¬whole A.depth true ⟨(x,i,j),h⟩ := by simp only [whole,upper]; omega
      have t : whole L.depth true ⟨(x,i,j),h⟩ ↔ whole B.depth true ⟨(x,i,j),h⟩ := by
        simp only [whole,upper]; omega
      have u : whole L.depth false ⟨(x,i,j),h⟩ ↔ whole B.depth false ⟨(x,i,j),h⟩ := by
        simp only [whole,lower]; omega
      by_cases a1 : whole L.depth true ⟨(x,i,j),h⟩
      · by_cases a2 : whole L.depth false ⟨(x,i,j),h⟩
        · simp [fraction,v,a1,a2,t.mp a1,u.mp a2]
        · simp [fraction,v,a1,a2,t.mp a1,mt u.mpr a2]
      · simp [fraction,v,a1,mt t.mpr a1]
  · have out (D : Slab N) : ¬whole D.depth true ⟨(x,i,j),h⟩ := by
      have := D.right
      simp only [whole,upper]
      omega
    simp [fraction,out]

#print axioms step_time
#print axioms seam
end ObliqueWilson.Time.Information
