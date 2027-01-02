import Thermal.RotateLink

namespace GapChain.Thermal
open Wilson
noncomputable section
variable {I : Type} [DecidableEq I]
open Function

def RotateReads (s : Finset I) (f : (I → SU2) → ℝ) :=
  ∀ x y, (∀ i ∈ s, x i = y i) → f x = f y

/-- A sum of functions, each reading at most d coordinates. -/
inductive RotateDegree (d : ℕ) : ((I → SU2) → ℝ) → Prop where
  | part {s : Finset I} {f} : s.card ≤ d → RotateReads s f → RotateDegree d f
  | add {f g} : RotateDegree d f → RotateDegree d g → RotateDegree d (fun x => f x + g x)

def RotateLinear (f : (I → SU2) → ℝ) :=
  ∀ x i, RotateAffine (fun u => f (update x i u))

def rotateDiff (f : (I → SU2) → ℝ) (i : I) (v : SU2) (x : I → SU2) :=
  f (update x i v) - f (update x i 1)

variable {s : Finset I} {f : (I → SU2) → ℝ} {d : ℕ}

theorem rotate_diff_reads (h : RotateReads s f) (i : I) (v : SU2) :
    RotateReads (s.erase i) (rotateDiff f i v) := by
  intro x y he
  have aux (u : SU2) : f (update x i u) = f (update y i u) := by
    apply h
    intro j hj
    by_cases hji : j = i
    · simp [hji]
    simp [hji,he j (Finset.mem_erase.mpr ⟨hji,hj⟩)]
  simp only [rotateDiff,aux]

theorem rotate_lower (h : RotateDegree (d+1) f) (i : I) (v : SU2) :
    RotateDegree d (rotateDiff f i v) := by
  induction h with
  | @part t g ht hg =>
    by_cases he : i ∈ t
    · exact .part (by rw [Finset.card_erase_of_mem he]; omega : (t.erase i).card ≤ d)
        (rotate_diff_reads hg i v)
    have hz (x : I → SU2) : g (update x i v) = g (update x i 1) :=
      hg _ _ fun j hj => by simp [show j ≠ i from fun hji => he (hji ▸ hj)]
    exact .part (s := ∅) (by simp) (fun x y _ => by simp only [rotateDiff,hz,sub_self])
  | @add g h _ _ ih jh =>
    convert RotateDegree.add ih jh using 1
    funext x
    unfold rotateDiff
    ring

omit [DecidableEq I] in
theorem rotate_constant (h : RotateDegree 0 f) (x y) : f x = f y := by
  induction h with
  | part ht hg => exact hg x y (by simp [Finset.card_eq_zero.mp (Nat.eq_zero_of_le_zero ht)])
  | add _ _ ih jh => exact congrArg₂ (· + ·) ih jh

theorem rotate_linear_diff (hf : RotateLinear f) (i : I) (v : SU2) :
    RotateLinear (rotateDiff f i v) := by
  intro x j
  by_cases h : j = i
  · subst j
    refine ⟨rotateDiff f i v x,fun u w => ?_⟩
    simp only [rotateDiff,update_idem]
    ring
  obtain ⟨c,hc⟩ := hf (update x i v) j
  obtain ⟨b,hb⟩ := hf (update x i 1) j
  refine ⟨c-b,fun u w => ?_⟩
  simp only [rotateDiff,update_comm h]
  linarith only [hc u w,hb u w]

#print axioms rotate_diff_reads
#print axioms rotate_lower
#print axioms rotate_constant
#print axioms rotate_linear_diff
end
end GapChain.Thermal
