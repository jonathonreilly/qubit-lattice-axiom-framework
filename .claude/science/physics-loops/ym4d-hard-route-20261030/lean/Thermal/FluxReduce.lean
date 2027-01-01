import Thermal.FluxSweep

namespace GapChain.Thermal
open Wilson
noncomputable section
variable {N : Sides} {w : BitFace N}

def bitSweep (w : BitFace N) (i : Dir) (m : Fin (N i)) : BitLink N := fun x j =>
  if j = i then 0 else sweepLine w i m x j

def residual (w : BitFace N) (i : Dir) (m : Fin (N i)) :=
  w - bitCurl (bitSweep w i m)

def transverseZero (w : BitFace N) (i : Dir) (x : Site N) :=
  ∀ j k : Dir, j ≠ i → k ≠ i → w x j k = 0

def emptySlice (w : BitFace N) (i : Dir) (m : Fin (N i)) :=
  ∀ x : Site N, x i = m → transverseZero w i x

theorem segment_constant {i : Dir} (f : Site N → ZMod 2)
    (hf : ∀ x : Site N, (x i).val+1 < N i → f (step x i) = f x)
    (x : Site N) (m : Fin (N i)) : f x = f (Function.update x i m) := by
  let g (r : Fin (N i)) := f (Function.update x i r)
  have he (k : ℕ) (hk : k < N i) :
      g ⟨k,hk⟩ = g ⟨0,by omega⟩ := by
    induction k with
    | zero => rfl
    | succ k ih =>
      let y := Function.update x i (⟨k,by omega⟩ : Fin (N i))
      have hy : (y i).val+1 < N i := by simp only [y,Function.update_self]; exact hk
      have hs : step y i = Function.update x i ⟨k+1,hk⟩ := by
        funext j
        by_cases hj : j = i
        · subst j
          simp only [step,if_true,Function.update_self]
          apply Fin.ext
          rw [turn_no_wrap _ hy]
          simp only [y,Function.update_self]
        · simp only [step,if_neg hj,y,Function.update_of_ne hj]
      calc
        _ = f y := by rw [← hf y hy,hs]
        _ = _ := ih (by omega)
  have ht : g (x i) = g m := (he _ (x i).isLt).trans (he _ m.isLt).symm
  simpa only [g,Function.update_eq_self] using ht

theorem sweep_axis (hw : bitClosed w) {i : Dir} {m : Fin (N i)} (hm : emptySlice w i m)
    (x : Site N) : transverseZero (residual w i m) i x := by
  intro j k hj hk
  let b := residual w i m
  have hc : bitClosed b := closed_sub hw (curl_closed _)
  have hl (y : Site N) (hy : (y i).val+1 < N i) (a : Dir) (ha : a ≠ i) :
      b y i a = 0 := by
    simp only [b,residual,Pi.sub_apply,bitCurl,bitSweep,if_neg ha,if_true,
      sweep_change w i a m y hy,sub_zero,sub_self]
  have hf (y : Site N) (hy : (y i).val+1 < N i) : b (step y i) j k = b y j k := by
    apply sub_eq_zero.mp
    rw [hc.2,hl y hy k hk,hl y hy j hj,
      hl (step y j) (by simpa only [step,if_neg hj.symm] using hy) k hk,
      hl (step y k) (by simpa only [step,if_neg hk.symm] using hy) j hj]
    simp
  change b x j k = 0
  rw [segment_constant (fun y => b y j k) hf x m]
  let y := Function.update x i m
  have hy : y i = m := Function.update_self ..
  have h₁ : step y j i = m := by simp only [step,if_neg hj.symm,hy]
  have h₂ : step y k i = m := by simp only [step,if_neg hk.symm,hy]
  change b y j k = 0
  simp only [b,residual,Pi.sub_apply,hm y hy j k hj hk,bitCurl,bitSweep,if_neg hk,if_neg hj,
    sweep_zero _ _ _ _ hy,sweep_zero _ _ _ _ h₁,sweep_zero _ _ _ _ h₂,sub_self]

#print axioms segment_constant
#print axioms sweep_axis
end
end GapChain.Thermal
