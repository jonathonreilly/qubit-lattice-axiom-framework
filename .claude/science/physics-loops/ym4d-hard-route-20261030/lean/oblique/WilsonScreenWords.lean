import WilsonScreenRate
import WilsonResponsePath

/-!
Simple products of direction-zero links interspersed with arbitrary
external links (the single-visit test). For the explicit list
construction the exterior factor is at the end of each word.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response.Screen
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ)
attribute [local instance] countable prob

omit [NeZero N] in
theorem tag_injective : Function.Injective (tag (N := N)) :=
  fun _ _ h => congrArg (fun p : Face N => p.val.1) h

def visits (X : Finset (Site N)) (xs : List (Site N)) :=
  (X ∩ xs.toFinset).image tag

omit [NeZero N] in
theorem word_mode (X : Finset (Site N)) (xs : List (Site N)) (B : C(Field G N, SU))
    (simple : xs.Nodup)
    (ext : ∀ x ∈ X, ∀ U V, Local.agreeOff x U V → B U = B V) :
    Mode β (X.image tag) (visits X xs) (word xs B) := by
  constructor
  · exact Finset.image_mono _ inter_subset_left
  · intro p hp
    obtain ⟨x,hx,rfl⟩ := mem_image.mp hp
    obtain ⟨inX,inL⟩ := mem_inter.mp hx
    exact fundamental _ _ (once xs B simple x (List.mem_toFinset.mp inL) (ext x inX))
  · intro p hp off
    obtain ⟨x,hx,rfl⟩ := mem_image.mp hp
    have a : x ∉ xs := fun h => off (mem_image.mpr
      ⟨x,mem_inter.mpr ⟨hx,List.mem_toFinset.mpr h⟩,rfl⟩)
    intro U V h
    change τ (path xs U * B U) = τ (path xs V * B V)
    rw [path_off xs a h,ext x hx U V h]

theorem words (hn : 2 ≤ N) (X : Finset (Site N)) (sep : spaced (X.image tag))
    {ι : Type*} (I : Finset ι) (a : ι → ℝ) (xs : ι → List (Site N))
    (B : ι → C(Field G N, SU)) (g : Obs G N) (k : ℕ)
    (simple : ∀ i ∈ I, (xs i).Nodup)
    (ext : ∀ i ∈ I, ∀ x ∈ X, ∀ U V, Local.agreeOff x U V → B i U = B i V)
    (size : ∀ i ∈ I, (X ∩ (xs i).toFinset).card = k)
    (kn : k ≤ X.card)
    (out : ∀ x ∈ X, ∀ U V, Local.agreeOff x U V → g U = g V) :
    let F := ∑ i ∈ I, a i • word (xs i) (B i)
    let μ := law G N β
    (∫ U, F U * g U ∂μ)^2 ≤ Real.exp (-rate β k X.card) *
      (∫ U, g U^2 ∂μ) * (∫ U, F U^2 ∂μ) := by
  have o : ∀ p ∈ X.image tag, outside p g := by
    intro p hp
    obtain ⟨x,hx,rfl⟩ := mem_image.mp hp
    exact out x hx
  have h := homogeneous (β := β) I a (fun i => word (xs i) (B i))
    (fun i => visits X (xs i)) hn sep o
    (fun i hi => word_mode β X _ _ (simple i hi) (ext i hi)) k
    (fun i hi => by rw [visits,card_image_of_injective _ tag_injective,size i hi])
    (by rwa [card_image_of_injective _ tag_injective])
  rw [card_image_of_injective _ tag_injective] at h
  simp only [sq] at h ⊢
  exact h

#print axioms word_mode
#print axioms words
end ObliqueWilson.Response.Screen
