import Thermal.MatrixWord

namespace GapChain.Thermal
noncomputable section
variable {n : ℕ}

def colSq (M : WordMat) (j : Fin 2) := ∑ i, ‖M i j‖^2

theorem col_diag (M : WordMat) (j) :
    colSq M j = ((star M * M) j j).re := by
  simp only [colSq,Matrix.star_eq_conjTranspose,Matrix.mul_apply,Fin.sum_univ_two,
    Matrix.conjTranspose_apply,Complex.star_def,Complex.add_re,Complex.mul_re,
    Complex.conj_re,Complex.conj_im,Complex.sq_norm,Complex.normSq_apply]
  ring

theorem col_mul {A : WordMat} (hA : star A * A = 1) (B : WordMat) (j) :
    colSq (A*B) j = colSq B j := by
  rw [col_diag,col_diag,star_mul,← mul_assoc,mul_assoc (star B),hA,mul_one]

theorem coord_single (x : EntrySlot → ℝ) (i j l : Fin 2) :
    asMatrix (replaceCoord x (some (i,j,l))) =
      Matrix.single i j (if l = 0 then (1:ℂ) else Complex.I) := by
  ext a b
  fin_cases l <;> by_cases ha : i = a <;> by_cases hb : j = b <;>
    simp [asMatrix,replaceCoord,ha,hb,Ne.symm,eq_comm] <;> rfl

theorem col_single (x : EntrySlot → ℝ) (k : EntrySlot) (B : WordMat) (j) :
    colSq (asMatrix (replaceCoord x (some k))*B) j ≤ colSq B j := by
  rcases k with ⟨r,s,t⟩
  rw [coord_single]
  simp only [colSq,Matrix.mul_apply,Matrix.single_apply,ite_mul,zero_mul,
    ite_and,Finset.sum_ite_irrel,Finset.sum_ite_eq,Finset.mem_univ,if_true,
    Finset.sum_const_zero,one_mul]
  rw [Finset.sum_eq_single r]
  · simp only [if_true]
    have hh := Finset.single_le_sum (f := fun i => ‖B i j‖^2) (fun _ _ => sq_nonneg _) (Finset.mem_univ s)
    split <;> simpa [norm_mul] using hh
  · intro b _ hb
    simp [Ne.symm hb]
  · simp

theorem changed_cap (x : Fin n → EntrySlot → ℝ) (hx : ∀ i,
    star (asMatrix (x i)) * asMatrix (x i) = 1) (r : Fin n → Option EntrySlot) (j) :
    colSq (asProduct n (withChanges x r)) j ≤ 1 := by
  induction n with
  | zero => simp [asProduct,col_diag]
  | succ n ih =>
    let B := asProduct n (withChanges (fun i => x i.succ) (fun i => r i.succ))
    change colSq (asMatrix (replaceCoord (x 0) (r 0))*B) j ≤ 1
    have hm : colSq B j ≤ 1 := ih (fun i => x i.succ) (fun i => hx i.succ) (fun i => r i.succ)
    cases r 0 with
    | none => rwa [replaceCoord,col_mul (hx 0)]
    | some k => exact (col_single _ k B j).trans hm

theorem slot_cap (x : Fin n → EntrySlot → ℝ) (hx : ∀ i,
    star (asMatrix (x i)) * asMatrix (x i) = 1) (r : Fin n → Option EntrySlot) (k) :
    |asCoords (asProduct n (withChanges x r)) k| ≤ 1 := by
  let M := asProduct n (withChanges x r)
  rcases k with ⟨i,j,t⟩
  have h : ‖M i j‖^2 ≤ 1 := (Finset.single_le_sum (f := fun k => ‖M k j‖^2)
    (fun _ _ => sq_nonneg _) (Finset.mem_univ i)).trans (changed_cap x hx r j)
  have hp : ‖M i j‖ ≤ 1 := by nlinarith
  unfold asCoords
  split
  · exact (Complex.abs_re_le_norm _).trans hp
  · exact (Complex.abs_im_le_norm _).trans hp

#print axioms col_diag
#print axioms col_mul
#print axioms coord_single
#print axioms col_single
#print axioms changed_cap
#print axioms slot_cap
end
end GapChain.Thermal
