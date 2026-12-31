import WilsonSliceCount

/-!
Use Chain on a finite interval. After the last step continue by
the sum of the two lower bounds. No additional Wilson slices are
needed to define the continued sequence.
-/
noncomputable section
namespace ObliqueWilson.Time.Chain
variable {X : Type*} [AddCommGroup X] [Module ℝ X]
  (A D : Module.End ℝ X) (L S : ℕ → X) (n : ℕ)

def continueAt : ℕ → X × X
  | 0 => (L 0,S 0)
  | i+1 =>
    if i < n then (L (i+1),S (i+1))
    else
      let v := continueAt i
      (A v.1 + D v.1, A v.1 + (A v.2 + D v.2))

theorem agrees {i : ℕ} (h : i ≤ n) : continueAt A D L S n i = (L i,S i) := by
  cases i with
  | zero => rfl
  | succ i => rw [continueAt,if_pos (by omega)]

theorem loaded_power (z : ℝ) :
    loaded A D L z n = ((A + z • D)^n) (L 0) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [loaded,ih,pow_succ',Module.End.mul_apply]
    rfl

variable [PartialOrder X] [IsOrderedAddMonoid X] (a : Monotone A) (b : Monotone D)
  (l : ∀ i, 0 ≤ L i) (s : ∀ i, 0 ≤ S i)
include a b l s

theorem nn (i : ℕ) :
    0 ≤ (continueAt A D L S n i).1 ∧ 0 ≤ (continueAt A D L S n i).2 := by
  induction i with
  | zero => exact ⟨l 0,s 0⟩
  | succ i ih =>
    rw [continueAt]
    split
    · exact ⟨l _,s _⟩
    · have al := (map_zero A).ge.trans (a ih.1)
      have dl := (map_zero D).ge.trans (b ih.1)
      have ax := (map_zero A).ge.trans (a ih.2)
      have dx := (map_zero D).ge.trans (b ih.2)
      exact ⟨add_nonneg al dl,add_nonneg al (add_nonneg ax dx)⟩

theorem finite
    (u : ∀ i < n, L (i+1) = A (L i) + D (L i))
    (v : ∀ i < n, A (L i) ≤ S (i+1))
    (w : ∀ i < n, A (S i) + D (S i) ≤ S (i+1)) :
    ∃ L' S', Nonempty (Chain A D L' S') ∧ L' 0 = L 0 ∧ L' n = L n ∧ S' n = S n := by
  let f := continueAt A D L S n
  have p := nn A D L S n a b l s
  have e : f n = (L n,S n) := agrees _ _ _ _ _ le_rfl
  refine ⟨fun i => (f i).1,fun i => (f i).2,⟨?_⟩,rfl,congrArg Prod.fst e,congrArg Prod.snd e⟩
  refine ⟨a,b,fun i => (p i).1,fun i => (p i).2,?_,?_,?_⟩
  · intro i
    unfold f
    rw [continueAt]
    split
    · next h => rw [agrees _ _ _ _ n h.le]; exact u i h
    · rfl
  · intro i
    unfold f
    rw [continueAt]
    split
    · next h => rw [agrees _ _ _ _ n h.le]; exact v i h
    · exact le_add_of_nonneg_right (add_nonneg ((map_zero A).ge.trans (a (p i).2))
        ((map_zero D).ge.trans (b (p i).2)))
  · intro i
    unfold f
    rw [continueAt]
    split
    · next h => rw [agrees _ _ _ _ n h.le]; exact w i h
    · exact le_add_of_nonneg_left ((map_zero A).ge.trans (a (p i).1))

#print axioms loaded_power
#print axioms finite
end ObliqueWilson.Time.Chain
