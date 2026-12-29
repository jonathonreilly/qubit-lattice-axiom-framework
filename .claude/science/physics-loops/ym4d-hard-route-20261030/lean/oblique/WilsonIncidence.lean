import WilsonPatch

/-!
Six possible plaquettes read a given link in direction 2. Only
one is changed by the exchange on a flat positive face.
-/
noncomputable section
open YangMills.Wilson Finset
namespace ObliqueWilson.Overlap
open Fold
variable {G : GaugeModel} {N : ℕ}

def square (x : Site N) (a b : Fin 4) (h : a < b := by decide) : Face N := ⟨(x,a,b),h⟩
def seamFace (y : Site N) := square (y-e N 0) 0 2
def incident (y : Site N) : Finset (Face N) :=
  {square y 0 2, square y 1 2, square y 2 3, seamFace y, square (y-e N 1) 1 2, square (y-e N 3) 2 3}

theorem six (y : Site N) : (incident y).card ≤ 6 := by
  unfold incident
  iterate 5
    refine (card_insert_le _ _).trans (Nat.add_le_add_right ?_ 1)
  exact card_singleton _ |>.le

def Same (y : Site N) (U V : Field G N) := ∀ x a, x ≠ y ∨ a ≠ 2 → U x a = V x a

theorem remote (y : Site N) {U V : Field G N} (h : Same y U V)
    (p : Face N) (far : p ∉ incident y) : energy G U p = energy G V p := by
  obtain ⟨⟨x,a,b⟩,ab⟩ := p
  change a < b at ab
  have hitA (hm : a = 2) : x ≠ y ∧ x+e N b ≠ y := by
    have hb : b = 3 := by omega
    subst a b
    constructor
    · rintro rfl
      exact far (by simp [incident,square])
    · rintro rfl
      exact far (by simp [incident,square])
  have hitB (hm : b = 2) : x ≠ y ∧ x+e N a ≠ y := by
    have ha : a = 0 ∨ a = 1 := by omega
    subst b
    rcases ha with rfl|rfl <;> constructor <;> rintro rfl <;>
      exact far (by simp [incident,seamFace,square])
  have u : U x a = V x a := h _ _ (or_iff_not_imp_right.mpr fun e => (hitA (not_not.mp e)).1)
  have v : U x b = V x b := h _ _ (or_iff_not_imp_right.mpr fun e => (hitB (not_not.mp e)).1)
  have s : U (x+e N a) b = V (x+e N a) b :=
    h _ _ (or_iff_not_imp_right.mpr fun e => (hitB (not_not.mp e)).2)
  have t : U (x+e N b) a = V (x+e N b) a :=
    h _ _ (or_iff_not_imp_right.mpr fun e => (hitA (not_not.mp e)).2)
  unfold e at s t
  simp only [energy,u,v,s,t]

variable [NeZero N] {r : ℕ} {y : Site N}

theorem Same.flip_out (flat : Flat r y) {U V : Field G N} (h : Same y U V) :
    Same y (Fold.flip (box N) r U) (Fold.flip (box N) r V) := by
  intro x a hx
  by_cases hi : (box N).r x ≤ r
  · have f : mirror x ≠ y := by
      intro e
      have s := flat.outer (mirror x) (Or.inl (congrFun e 0))
      rw [(box N).stable] at s
      omega
    simp only [Fold.flip,hi,↓reduceIte,turn,h _ _ (Or.inl f)]
  simp only [Fold.flip,hi,↓reduceIte,h _ _ hx]

private theorem outside (flat : Flat r y) {x : Site N} (hx : x 0 = y 0)
    (a b : Fin 4) (ab : a < b) (U : Field G N) :
    energy G (Fold.flip (box N) r U) (square x a b ab) = energy G U (square x a b ab) := by
  have h (k : Fin 4) : r < (box N).r (x+Pi.single k 1) := by
    apply flat.outer
    by_cases h0 : k = 0
    · subst k; simp [hx]
    · simp [hx,Ne.symm h0]
  simp only [energy,square,Fold.flip,not_le.mpr (flat.outer x (Or.inl hx)),not_le.mpr (h a),
    not_le.mpr (h b),↓reduceIte]

theorem remainder (flat : Flat r y) (U : Field G N) (p : Face N)
    (hp : p ∈ incident y) (ne : p ≠ seamFace y) :
    energy G (Fold.flip (box N) r U) p = energy G U p := by
  simp only [incident,mem_insert,mem_singleton] at hp
  rcases hp with rfl|rfl|rfl|h|rfl|rfl
  · exact outside flat rfl _ _ _ U
  · exact outside flat rfl _ _ _ U
  · exact outside flat rfl _ _ _ U
  · contradiction
  · exact outside flat (x := y-e N 1) (by simp [e]) _ _ _ U
  · exact outside flat (x := y-e N 3) (by simp [e]) _ _ _ U

def diff (r : ℕ) (U : Field G N) (p : Face N) := energy G (Fold.flip (box N) r U) p - energy G U p

theorem one_face (flat : Flat r y) {U V : Field G N} (h : Same y U V) :
    (action G (Fold.flip (box N) r U) - action G U) -
    (action G (Fold.flip (box N) r V) - action G V) =
      diff r U (seamFace y) - diff r V (seamFace y) := by
  simp only [action,← sum_sub_distrib]
  refine sum_eq_single_of_mem _ (mem_univ (seamFace y)) ?_
  intro p _ ne
  by_cases hp : p ∈ incident y
  · rw [remainder flat U p hp ne,remainder flat V p hp ne,sub_self,sub_self,sub_self]
  rw [remote y h p hp,remote y (h.flip_out flat) p hp,sub_self]

#print axioms six
#print axioms remote
#print axioms one_face
end ObliqueWilson.Overlap
