import Thermal.RotateWord

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
set_option synthInstance.maxSize 1024
set_option maxHeartbeats 800000
open Stage3 YangMills YangMills.Construction TransferOperators
variable {I A : Type} [DecidableEq I] {s : Finset I} {d : ℕ}

theorem rotate_sums (c : ℝ) (t : Finset A) (r : A → ℝ) (w : A → List (I × Bool))
    (hn : ∀ a ∈ t, ((w a).map Prod.fst).Nodup) (hd : ∀ a ∈ t, (w a).length ≤ d)
    (hs : ∀ a ∈ t, ∀ i ∈ (w a).map Prod.fst, i ∈ s) (y : I → SU2) :
    let f := fun x : I → SU2 =>
      c + ∑ a ∈ t, r a * halfTrace (rotateWord (fun j => x j * y j) (w a))
    RotateDegree d f ∧ RotateLinear f ∧ RotateReads s f := by
  classical
  induction t using Finset.induction_on with
  | empty =>
    simp only [Finset.sum_empty,add_zero]
    exact ⟨.part (s := ∅) (by simp) (fun _ _ _ => rfl),
      fun _ _ => ⟨c,fun _ _ => by ring⟩,fun _ _ _ => rfl⟩
  | @insert a t ha ih =>
    simp only [Finset.mem_insert,forall_eq_or_imp] at hn hd hs
    obtain ⟨hg,hl,hr⟩ := ih hn.2 hd.2 hs.2
    let g := fun x : I → SU2 => r a * halfTrace (rotateWord (fun j => x j * y j) (w a))
    have hread (x z : I → SU2) (he : ∀ i ∈ (w a).map Prod.fst, x i = z i) :
        g x = g z := by
      unfold g
      rw [rotate_word_read (fun j => x j * y j) (fun j => z j * y j) (w a)
        (fun i hi => by rw [he i hi])]
    have hdeg : RotateDegree d g :=
      .part (s := ((w a).map Prod.fst).toFinset)
        ((List.toFinset_card_le _).trans (by simpa using hd.1))
        (fun x z he => hread x z (fun i hi => he i (List.mem_toFinset.mpr hi)))
    simp only [Finset.sum_insert ha,add_comm (r a * _),← add_assoc]
    refine ⟨.add hg hdeg,?_,fun x z he =>
      congrArg₂ (· + ·) (hr x z he) (hread x z fun i hi => he i (hs.1 i hi))⟩
    intro x i
    obtain ⟨b,hb⟩ := hl x i
    have hw := rotate_word_linear y (w a) hn.1 1 x i
    simp only [one_mul] at hw
    obtain ⟨e,he⟩ := hw
    refine ⟨b+r a*e,fun u v => ?_⟩
    linear_combination hb u v + r a * he u v

/-- Any constant plus a linear combination of traces of oriented words
in spatial links, with no repeated link within a word. -/
theorem rotate_loops {V n : ℕ} (g : C(ChannelSpace V,ℝ)) (c : ℝ) (t : Finset A)
    (r : A → ℝ) (w : A → List (RotateIndex V × Bool))
    (hn : ∀ a ∈ t, ((w a).map Prod.fst).Nodup) (hd : ∀ a ∈ t, (w a).length ≤ d)
    {S : Finset (RotateIndex V)} (hc : S.card ≤ n)
    (hs : ∀ a ∈ t, ∀ i ∈ (w a).map Prod.fst, i ∈ S)
    (he : ∀ z, g z = c + ∑ a ∈ t, r a *
      halfTrace (rotateWord (fun i : RotateIndex V => (z i.1).2 i.2) (w a))) :
    RotateTest n d g := by
  intro z
  simp only [he,rotateField]
  obtain ⟨h₁,h₂,h₃⟩ := rotate_sums c t r w hn hd hs (fun i => (z i.1).2 i.2)
  refine ⟨h₁,h₂,⟨S,hc,h₃⟩,fun u => ⟨fun i => (u i.1).2 i.2 * ((z i.1).2 i.2)⁻¹,?_⟩⟩
  simp only [inv_mul_cancel_right]

#print axioms rotate_sums
#print axioms rotate_loops
end
end GapChain.Thermal
