import Thermal.Alternating

/-! Integrate a closed two-cochain up to a seam. This calculation
uses the actual coordinate periods and works over Z/2. -/

namespace GapChain.Thermal
open Wilson
noncomputable section

abbrev BitLink (N : Sides) := Site N → Dir → ZMod 2
abbrev BitFace (N : Sides) := Site N → Dir → Dir → ZMod 2

variable {N : Sides}

def bitCurl (c : BitLink N) : BitFace N := fun x i j =>
  (c (step x i) j - c x j) - (c (step x j) i - c x i)

def bitClosed (w : BitFace N) :=
  (∀ x i j, w x i j = - w x j i) ∧ ∀ x i j k,
    w (step x i) j k - w x j k =
    (w (step x j) i k - w x i k) - (w (step x k) i j - w x i j)

theorem steps_swap (x : Site N) (i j : Dir) :
    step (step x i) j = step (step x j) i := by
  funext k
  by_cases h : i = j
  · rw [h]
  by_cases h₁ : k = i
  · have h₂ : k ≠ j := h₁ ▸ h
    simp only [step,if_pos h₁,if_neg h₂]
  by_cases h₂ : k = j
  · simp only [step,if_neg h₁,if_pos h₂]
  · simp only [step,if_neg h₁,if_neg h₂]

theorem curl_closed (c : BitLink N) : bitClosed (bitCurl c) := by
  constructor
  · intro x i j
    simp only [bitCurl,neg_sub]
  intro x i j k
  unfold bitCurl
  rw [steps_swap x i j,steps_swap x i k,steps_swap x j k]
  abel

theorem closed_sub {v w : BitFace N} (hv : bitClosed v) (hw : bitClosed w) :
    bitClosed (v-w) := by
  constructor
  · intro x i j
    simp only [Pi.sub_apply,hv.1 x i j,hw.1 x i j]
    abel
  intro x i j k
  simp only [Pi.sub_apply]
  linear_combination hv.2 x i j k - hw.2 x i j k

def sweepSum (w : BitFace N) (i : Dir) (x : Site N) (j : Dir) (k : Fin (N i)) :=
  ∑ r ∈ Finset.range k.val, if h : r < N i then w (Function.update x i ⟨r,h⟩) i j else 0

def sweepLine (w : BitFace N) (i : Dir) (m : Fin (N i)) : BitLink N := fun x j =>
  sweepSum w i x j (x i) - sweepSum w i x j m

theorem turn_no_wrap {l : ℕ} (x : Fin l) (h : x.val+1 < l) :
    (finRotate _ x).val = x.val+1 := by
  cases l with
  | zero => exact x.elim0
  | succ n => rw [finRotate_of_lt (by omega)]

theorem sweep_change (w : BitFace N) (i j : Dir) (m : Fin (N i)) (x : Site N)
    (h : (x i).val+1 < N i) :
    sweepLine w i m (step x i) j - sweepLine w i m x j = w x i j := by
  have hx : step x i = Function.update x i (finRotate _ (x i)) := by
    funext k
    by_cases hk : k = i
    · subst k
      simp only [step,if_true,Function.update_self]
    · simp only [step,if_neg hk,Function.update_of_ne hk]
  have ht := turn_no_wrap (x i) h
  simp only [sweepLine,hx,Function.update_self,sweepSum,Function.update_idem,ht]
  rw [Finset.sum_range_succ,dif_pos (x i).isLt,Function.update_eq_self]
  abel

theorem sweep_zero (w : BitFace N) (i : Dir) (m : Fin (N i))
    (x : Site N) (he : x i = m) (j : Dir) : sweepLine w i m x j = 0 := by
  simp only [sweepLine,he,sub_self]

#print axioms steps_swap
#print axioms curl_closed
#print axioms closed_sub
#print axioms turn_no_wrap
#print axioms sweep_change
#print axioms sweep_zero
end
end GapChain.Thermal
