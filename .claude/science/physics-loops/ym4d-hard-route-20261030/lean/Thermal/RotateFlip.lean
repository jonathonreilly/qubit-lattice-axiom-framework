import Thermal.RotateBalance
import Thermal.RotateHaar
import Thermal.RotateWord

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
open Function
variable {I A : Type} [DecidableEq I]

theorem rotate_flip_word (i : I) (x : I → SU2) (w : List (I × Bool))
    (hn : (w.map Prod.fst).Nodup) :
    rotateWord (fun j => update (1 : I → SU2) i centerMinus j * x j) w =
      if i ∈ w.map Prod.fst then centerMinus * rotateWord x w else rotateWord x w := by
  induction w with
  | nil => simp [rotateWord]
  | cons a w ih =>
    obtain ⟨j,q⟩ := a
    rw [List.map_cons,List.nodup_cons] at hn
    simp only [rotateWord,List.map_cons,List.mem_cons,ih hn.2]
    by_cases he : j = i
    · subst j
      cases q <;> simp [hn.1,flip_inv,flip_comm,mul_assoc]
    have hc (u v : SU2) : u * (centerMinus*v) = centerMinus*(u*v) := by
      rw [← mul_assoc,flip_comm,mul_assoc]
    by_cases hi : i ∈ w.map Prod.fst <;> simp [he,Ne.symm he,hi,hc]

variable {V n : ℕ} {T : C(ChannelSpace V,ℝ)}

def RotateCover (n : ℕ) (t : Finset A) (w : A → List (RotateIndex V × Bool)) :=
  ∃ (s : Finset (RotateIndex V)) (b : RotateIndex V → ℝ), (∑ i ∈ s, |b i|) ≤ n ∧
    ∀ a ∈ t, (∑ i ∈ s, if i ∈ (w a).map Prod.fst then b i else 0) = 1

theorem rotate_flip_sum (c : ℝ) (t : Finset A) (r : A → ℝ)
    (w : A → List (RotateIndex V × Bool))
    (hn : ∀ a ∈ t, ((w a).map Prod.fst).Nodup)
    (he : ∀ z, T z = c + ∑ a ∈ t, r a * halfTrace (rotateWord (rotateRaw z) (w a)))
    (s : Finset (RotateIndex V)) (b : RotateIndex V → ℝ)
    (hb : ∀ a ∈ t, (∑ i ∈ s, if i ∈ (w a).map Prod.fst then b i else 0) = 1)
    (z : ChannelSpace V) :
    (∑ i ∈ s, b i * (T z - T (rotateField z (update 1 i centerMinus)))) = 2*(T z-c) := by
  simp only [he,add_sub_add_left_eq_sub,add_sub_cancel_left,← Finset.sum_sub_distrib,
    Finset.mul_sum]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun a ha => ?_
  rw [← one_mul (2 * _),← hb a ha,Finset.sum_mul]
  refine Finset.sum_congr rfl fun i _ => ?_
  have hh : rotateRaw (rotateField z (update 1 i centerMinus)) =
      fun j => update (1 : RotateIndex V → SU2) i centerMinus j * rotateRaw z j := rfl
  rw [hh,rotate_flip_word _ _ _ (hn a ha)]
  split
  · rw [halfTrace_centerMinus]
    ring
  ring

#print axioms rotate_flip_word
#print axioms rotate_flip_sum
end
end GapChain.Thermal
