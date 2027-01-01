import StapleScreen

/-! A single-width test of Wilson marginals on at most five
planes. Projection through the ends permits arbitrary exterior
insertions in applications of this test. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple
open Fold Wave Information Response Columns Shear
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}
namespace Strip
variable {s j : ℕ} {H : Finset ℕ} {q : ℝ}

def seen (H : Finset ℕ) (f : Obs G N) := Q β ((planes N H).given ct β f)

def Window (N : ℕ) [NeZero N] (s : ℕ) (q : ℝ) : Prop :=
  ∀ (L : Slab N) (j : ℕ), L.a+s = j → j+s = L.b →
    ∀ K : Finset ℕ, K.card ≤ 2 → (∀ i ∈ K, i ≤ L.a ∨ L.b ≤ i) →
      ∀ g : Obs G N, (edges L K).reads g →
      seen β (insert j K) g - seen β K g ≤ q * (Q β g - seen β K g)

theorem small_window (N : ℕ) [NeZero N] (s : ℕ) (small : |β| ≤ 1/64000) :
    Window β N s (rate s^2) := by
  intro L j a b K _ _ g hg
  have ha : (planes N K).sub (edges L K) := by
    intro x h
    exact (ends _ _ x).mpr (Or.inr (Or.inr ((has x _).mp h)))
  have hb : (planes N K).sub (planes N (insert j K)) := by
    intro x h
    exact (has x _).mpr (mem_insert_of_mem ((has x _).mp h))
  have u (x) (h : (edges L K).has x) (z : ¬ (planes N K).has x) : L.depth.r x ≤ 3 := by
    have w := mt (has x K).mpr z
    exact ((L.wall x).mpr (by simpa only [ends,w,or_false] using h)).le
  have v (x) (h : (planes N (insert j K)).has x) (z : ¬ (planes N K).has x) :
      s+3 ≤ L.depth.r x := by
    have e := (mem_insert.mp ((has x _).mp h)).resolve_right (mt (has x K).mpr z)
    change _ ≤ L.level _
    unfold Slab.level
    split_ifs <;> omega
  have w := conditional ct β (su_bound 2 (by decide)) small _ ha hb u v hg
  rwa [Nat.add_sub_cancel] at w

theorem ceiling (R : Region N) (g : Obs G N) : Q β (R.given ct β g) ≤ Q β g := by
  apply min_square (law G N β)
  exact (project_test _ _ _ _ _ _ (project_kept _ _ _ _ _)).symm

theorem exterior (w : Window β N s q) (p : 0 ≤ q) (hp : 0 < s)
    (left : s+3 ≤ j) (right : j+s+3 ≤ N)
    (a : H.card ≤ 2) (sep : ∀ i ∈ H, i+s ≤ j ∨ j+s ≤ i)
    (r : Finset ℕ) (hr : ∀ i ∈ r, i+s ≤ j ∨ j+s ≤ i)
    (hg : (planes N r).reads f) :
    seen β (insert j H) f - seen β H f ≤ q * (Q β f - seen β H f) := by
  let L : Slab N := ⟨j-s,j+s,by omega,by omega,right⟩
  have l : L.a = j-s := rfl
  have b : L.b = j+s := rfl
  have k : L.around.reads f := by
    refine (planes N r).reads_mono _ ?_ hg
    intro x m
    have := hr _ ((has x _).mp m)
    rw [L.in_around]
    omega
  have h (i) (m : i ∈ H) : i ≤ L.a ∨ L.b ≤ i := by
    have := sep i m
    omega
  have e : (planes N H).sub (fill L H) := fun x m => (mem _ _ x).mpr (Or.inl ((has x _).mp m))
  have z : (planes N (insert j H)).sub (fill L H) := by
    intro x m
    rw [mem]
    rcases mem_insert.mp ((has x _).mp m) with u|u
    · exact Or.inr (by omega)
    exact Or.inl u
  have m := w L j (by omega) b.symm H a h ((edges L H).given ct β f) (project_kept _ _ _ _ _)
  unfold seen at m ⊢
  rw [inside β L H _ k z,inside β L H _ k e] at m
  exact m.trans (mul_le_mul_of_nonneg_left (sub_le_sub (ceiling β _ f) le_rfl) p)

#print axioms small_window
#print axioms exterior
end Strip
end ObliqueWilson.Time.Staple
