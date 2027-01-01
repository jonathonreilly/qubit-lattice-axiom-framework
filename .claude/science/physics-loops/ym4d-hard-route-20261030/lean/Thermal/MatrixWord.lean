import Thermal.WordGram

/-! Real multilinear coefficients of an ordered complex matrix product. -/

namespace GapChain.Thermal
noncomputable section
variable {n : ℕ}
abbrev EntrySlot := Fin 2 × Fin 2 × Fin 2
abbrev WordMat := Matrix (Fin 2) (Fin 2) ℂ

def asMatrix (x : EntrySlot → ℝ) : WordMat :=
  fun i j => ⟨x (i,j,0), x (i,j,1)⟩

def asCoords (m : WordMat) (k : EntrySlot) :=
  if k.2.2 = 0 then (m k.1 k.2.1).re else (m k.1 k.2.1).im

theorem coord_matrix (m : WordMat) : asMatrix (asCoords m) = m := by
  ext i j
  simp [asMatrix,asCoords]

def asProduct : (n : ℕ) → (Fin n → EntrySlot → ℝ) → WordMat
  | 0, _ => 1
  | n+1, x => asMatrix (x 0) * asProduct n (fun i => x i.succ)

def ByEntries (f : (Fin n → EntrySlot → ℝ) → ℝ) :=
  ∃ c, ∀ x, readWord c x = f x

variable {f g : (Fin n → EntrySlot → ℝ) → ℝ}

theorem entries_add (hf : ByEntries f) (hg : ByEntries g) :
    ByEntries (fun x => f x + g x) := by
  obtain ⟨c,hc⟩ := hf
  obtain ⟨d,hd⟩ := hg
  refine ⟨fun i => c i + d i,fun x => ?_⟩
  simp only [← hc,← hd]
  simp [readWord,add_mul,Finset.sum_add_distrib]

theorem entries_sub (hf : ByEntries f) (hg : ByEntries g) :
    ByEntries (fun x => f x - g x) := by
  obtain ⟨c,hc⟩ := hf
  obtain ⟨d,hd⟩ := hg
  refine ⟨fun i => c i - d i,fun x => ?_⟩
  simp only [← hc,← hd]
  simp [readWord,sub_mul,Finset.sum_sub_distrib]

theorem entries_mul (j : EntrySlot) (hf : ByEntries f) :
    ByEntries (n := n+1) (fun x => x 0 j * f (fun i => x i.succ)) := by
  obtain ⟨c,hc⟩ := hf
  refine ⟨fun r => if j = r 0 then c (fun i => r i.succ) else 0,fun x => ?_⟩
  simp only [← hc]
  rw [readWord,← Equiv.sum_comp (Fin.consEquiv (fun _ : Fin (n+1) => EntrySlot)),
    Fintype.sum_prod_type]
  simp [Fin.consEquiv_apply,monoValue,Fin.prod_univ_succ,ite_mul,Finset.sum_ite_irrel,readWord]
  rw [Finset.mul_sum]
  exact Finset.sum_congr rfl fun _ _ => by ring

theorem entries_const (b : ℝ) : ByEntries (n := 0) (fun _ => b) := by
  refine ⟨fun _ => b,fun x => ?_⟩
  simp [readWord,monoValue]

theorem entries_matrix (n : ℕ) (i j : Fin 2) :
    ByEntries (fun x => (asProduct n x i j).re) ∧
    ByEntries (fun x => (asProduct n x i j).im) := by
  induction n generalizing i with
  | zero => simp only [asProduct]; exact ⟨entries_const _,entries_const _⟩
  | succ n ih =>
    have hh (b : Fin 2) :
        ByEntries (n := n+1) (fun x =>
          (asMatrix (x 0) i b * asProduct n (fun k => x k.succ) b j).re) ∧
        ByEntries (n := n+1) (fun x =>
          (asMatrix (x 0) i b * asProduct n (fun k => x k.succ) b j).im) := by
      simp only [asMatrix,Complex.mul_re,Complex.mul_im]
      exact ⟨entries_sub (entries_mul _ (ih b).1) (entries_mul _ (ih b).2),
        entries_add (entries_mul _ (ih b).2) (entries_mul _ (ih b).1)⟩
    simp only [asProduct,Matrix.mul_apply,Fin.sum_univ_two,Complex.add_re,Complex.add_im]
    exact ⟨entries_add (hh 0).1 (hh 1).1,entries_add (hh 0).2 (hh 1).2⟩

theorem entries_slot (n : ℕ) (k : EntrySlot) :
    ByEntries (fun x => asCoords (asProduct n x) k) := by
  unfold asCoords
  by_cases h : k.2.2 = 0
  · simp only [h,if_true]
    exact (entries_matrix n _ _).1
  · simp only [if_neg h]
    exact (entries_matrix n _ _).2

#print axioms coord_matrix
#print axioms entries_add
#print axioms entries_sub
#print axioms entries_mul
#print axioms entries_const
#print axioms entries_matrix
#print axioms entries_slot
end
end GapChain.Thermal
