import WilsonScreenLottery

/-!
The cost of retaining a complete active set of any summand bounds
the squared correlation of the whole sum. The other sites may enter
each summand arbitrarily.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response.Screen
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ)
attribute [local instance] countable prob

variable {D : Finset (Face N)} {g : Obs G N}

/-- The portion subtracted from the pairing, without assumptions on f. -/
def removed (D : Finset (Face N)) (bad : Finset (Finset (Face N))) (g f : Obs G N) :=
  ∑ B ∈ bad, mass β D B * test (law G N β) (trial β D (monomial (slope β B)) g) f

variable {bad : Finset (Finset (Face N))}

theorem remainder (hn : 2 ≤ N) (sep : spaced D) (out : ∀ p ∈ D, outside p g)
    (sub : bad ⊆ D.powerset) (f : Obs G N) :
    let μ := law G N β
    (test μ g f - removed β D bad g f)^2 ≤
      (1-chance β D bad) * test μ g g * test μ f f := by
  have h := witness β hn sep out (remove bad (slope β) (mass β D)) f
  rw [read_remove,price β sub] at h
  exact h

variable {ι : Type*} (I : Finset ι) (a : ι → ℝ) (u : ι → Obs G N)

theorem killed (sep : spaced D) (out : ∀ p ∈ D, outside p g)
    (hits : ∀ B ∈ bad, ∀ i ∈ I, ∃ p ∈ D, p ∉ B ∧ harmonic (choose β) p (u i)) :
    removed β D bad g (combine I a u) = 0 := by
  apply sum_eq_zero
  intro B hB
  rw [combine,map_sum]
  apply mul_eq_zero_of_right
  apply sum_eq_zero
  intro i hi
  obtain ⟨p,hp,off,act⟩ := hits B hB i hi
  rw [map_smul,delete sep out _ p hp (lethal β off) act,smul_zero]

def survivors (D : Finset (Face N)) (I : Finset ι) (sites : ι → Finset (Face N)) :
    Finset (Finset (Face N)) := by
  classical
  exact D.powerset.filter (fun B => ∃ i ∈ I, sites i ⊆ B)

theorem survival (hn : 2 ≤ N) (sep : spaced D) (out : ∀ p ∈ D, outside p g)
    (sites : ι → Finset (Face N)) (sub : ∀ i ∈ I, sites i ⊆ D)
    (act : ∀ i ∈ I, ∀ p ∈ sites i, harmonic (choose β) p (u i)) :
    let μ := law G N β
    let F := combine I a u
    test μ g F ^ 2 ≤ chance β D (survivors D I sites) * test μ g g * test μ F F := by
  classical
  let good := survivors D I sites
  let lost := D.powerset \ good
  have t : good ⊆ D.powerset := filter_subset _ _
  have e : 1 - chance β D lost = chance β D good := by
    have h : chance β D lost + chance β D good = chance β D D.powerset :=
      sum_sdiff t
    rw [total] at h
    exact sub_eq_of_eq_add' h.symm
  have r := remainder β hn sep out (show lost ⊆ D.powerset from sdiff_subset)
    (combine I a u)
  have z : removed β D lost g (combine I a u) = 0 := by
    apply killed β I a u sep out
    intro B hB i hi
    obtain ⟨inD,off⟩ := mem_sdiff.mp hB
    have miss : ¬ sites i ⊆ B := fun m => off (mem_filter.mpr ⟨inD,i,hi,m⟩)
    obtain ⟨p,hp,h⟩ := not_subset.mp miss
    exact ⟨p,sub i hi hp,h,act i hi p hp⟩
  dsimp only at r
  rw [z,sub_zero,e] at r
  exact r

#print axioms remainder
#print axioms killed
#print axioms survival
end ObliqueWilson.Response.Screen
