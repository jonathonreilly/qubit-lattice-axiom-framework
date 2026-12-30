import WilsonScreenTest

/-!
An observable is active on a subset of sites when it satisfies
the averaged rotation identity there and ignores the other sites.
Distinct summands need not use a common site.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response.Screen
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ)
attribute [local instance] countable prob

structure Mode (D S : Finset (Face N)) (f : Obs G N) : Prop where
  sub : S ⊆ D
  onSite : ∀ p ∈ S, harmonic (choose β) p f
  offSite : ∀ p ∈ D, p ∉ S → outside p f

variable {β} {D S : Finset (Face N)} {f g : Obs G N}

theorem hit (sep : spaced D) (out : ∀ p ∈ D, outside p g)
    (m : Mode β D S f) (A : Finset (Face N)) (sub : A ⊆ S) :
    test (law G N β) (mixed β A g) f = gapStep β ^ A.card * test (law G N β) g f := by
  classical
  induction A using Finset.induction_on with
  | empty => simp [mixed]
  | @insert p A hp ih =>
    have h := insert_subset_iff.mp sub
    have a := avoid β p A (apart sep (m.sub h.1) (h.2.trans m.sub) hp) (out p (m.sub h.1))
    rw [insert_score β hp,active β p a (m.onSite p h.1),ih h.2,
      card_insert_of_notMem hp,pow_succ',mul_assoc]

theorem miss (sep : spaced D) (out : ∀ p ∈ D, outside p g)
    (m : Mode β D S f) {A : Finset (Face N)} (sub : A ⊆ D) (off : ¬ A ⊆ S) :
    test (law G N β) (mixed β A g) f = 0 := by
  obtain ⟨p,hp,k⟩ := not_subset.mp off
  obtain ⟨e,h⟩ := split β sep out sub hp
  rw [e]
  exact centered β p h (m.offSite p (sub hp) k)

def multiplier (β : ℝ) (c : Finset (Face N) → ℝ) (S : Finset (Face N)) :=
  ∑ A ∈ S.powerset, c A * gapStep β ^ A.card

theorem diagonal (sep : spaced D) (out : ∀ p ∈ D, outside p g)
    (m : Mode β D S f) (c : Finset (Face N) → ℝ) :
    test (law G N β) (trial β D c g) f =
      multiplier β c S * test (law G N β) g f := by
  rw [trial_read,multiplier,sum_mul]
  have h : S.powerset ⊆ D.powerset := fun _ a =>
    mem_powerset.mpr ((mem_powerset.mp a).trans m.sub)
  rw [← sum_subset h (f := fun A => c A * test (law G N β) (mixed β A g) f)
    (by
      intro A ha k
      rw [miss sep out m (mem_powerset.mp ha) (fun hs => k (mem_powerset.mpr hs)),mul_zero])]
  apply sum_congr rfl
  intro A ha
  rw [hit sep out m A (mem_powerset.mp ha),mul_assoc]

omit [NeZero N] in
theorem value (t : ℝ) :
    multiplier β (coeff t) S = (1+t*gapStep β)^S.card := by
  simp only [multiplier,coeff,← mul_pow,sum_pow]

variable {ι : Type*} (I : Finset ι) (a : ι → ℝ) (u : ι → Obs G N)
  (sites : ι → Finset (Face N))

def combine := ∑ i ∈ I, a i • u i

theorem mixture (hn : 2 ≤ N) (sep : spaced D) (out : ∀ p ∈ D, outside p g)
    (m : ∀ i ∈ I, Mode β D (sites i) (u i)) (c : Finset (Face N) → ℝ) :
    let μ := law G N β
    let F := combine I a u
    (∑ i ∈ I, multiplier β c (sites i) * (a i * test μ g (u i))) ^ 2 ≤
      bill D c * test μ g g * test μ F F := by
  let μ := law G N β
  have e : test μ (trial β D c g) (combine I a u) =
      ∑ i ∈ I, multiplier β c (sites i) * (a i * test μ g (u i)) := by
    rw [combine,map_sum]
    apply sum_congr rfl
    intro i hi
    rw [map_smul,smul_eq_mul,diagonal sep out (m i hi),mul_left_comm]
  have t := witness β hn sep out c (combine I a u)
  rw [e] at t
  exact t

theorem level (hn : 2 ≤ N) (sep : spaced D) (out : ∀ p ∈ D, outside p g)
    (m : ∀ i ∈ I, Mode β D (sites i) (u i)) (c : Finset (Face N) → ℝ)
    (r : ℝ) (equal : ∀ i ∈ I, multiplier β c (sites i) = r) :
    let μ := law G N β
    let F := combine I a u
    (r * test μ g F)^2 ≤ bill D c * test μ g g * test μ F F := by
  have h := mixture I a u sites hn sep out m c
  dsimp only at h ⊢
  rw [combine,map_sum,mul_sum]
  unfold combine at h
  convert h using 2
  apply sum_congr rfl
  intro i hi
  rw [map_smul,smul_eq_mul,equal i hi]

#print axioms hit
#print axioms miss
#print axioms diagonal
#print axioms value
#print axioms mixture
#print axioms level
end ObliqueWilson.Response.Screen
