import Thermal.LiftStability

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {N : Sides}

def nearLinks (k : ℕ) (p : Site N × Plane) :=
  {e : Link N | ∃ q : Site N × Plane, faceBox k p q ∧ (e.1 = q.1 ∨ ∃ i, e.1 = step q.1 i)}

def patchField (k : ℕ) (p : Site N × Plane) (U V : Config N) : Config N := by
  classical
  exact fun e => if e ∈ nearLinks k p then U e else V e

theorem patch_cont (k : ℕ) (p : Site N × Plane) :
    Continuous (fun z : Config N × Config N => patchField k p z.1 z.2) := by
  classical
  refine continuous_pi fun e => ?_
  by_cases h : e ∈ nearLinks k p
  · simp only [patchField,if_pos h]
    exact (continuous_apply _).comp continuous_fst
  simp only [patchField,if_neg h]
  exact (continuous_apply _).comp continuous_snd

theorem patch_same (k : ℕ) (p : Site N × Plane) (U : Config N) :
    patchField k p U U = U := by
  funext e
  simp [patchField]

theorem patch_trace (k : ℕ) (p : Site N × Plane) (U V : Config N) :
    traceMatch k p U (patchField k p U V) := by
  intro q hq
  have hu (i : Dir) : patchField k p U V (q.1,i) = U (q.1,i) :=
    if_pos (show (q.1,i) ∈ nearLinks k p from ⟨q,hq,Or.inl rfl⟩)
  have hs (i j : Dir) : patchField k p U V (step q.1 i,j) = U (step q.1 i,j) :=
    if_pos (show (step q.1 i,j) ∈ nearLinks k p from ⟨q,hq,Or.inr ⟨i,rfl⟩⟩)
  simp only [plaquetteValue,transport,hu,hs]

theorem patch_lift {k : ℕ} {p : Site N × Plane} {U V : Config N} {z : BitLink N}
    (h : ∀ e ∈ nearLinks k p, U e = liftBy z V e) (X : Config N) :
    patchField k p U X = liftBy z (patchField k p V (liftBy z X)) := by
  classical
  funext e
  by_cases he : e ∈ nearLinks k p
  · simp only [patchField,liftBy,if_pos he]
    exact h e he
  have ht := congrFun (lift_undo z X) e
  simp only [patchField,liftBy,if_neg he]
  exact ht.symm

#print axioms patch_cont
#print axioms patch_same
#print axioms patch_trace
#print axioms patch_lift
end
end GapChain.Thermal
