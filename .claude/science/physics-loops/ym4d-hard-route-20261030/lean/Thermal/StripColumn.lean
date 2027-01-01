import Thermal.StripCollection

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {r d : ℕ} {o : Fin (N 0)}

abbrev StripKey (N : Sides) := Fin (N 1) × Fin (N 2) × Fin (N 3)

def stripKey (x : Site N) : StripKey N := (x 1,x 2,x 3)

def stripColumn (c : StripKey N) : Finset (Site N) :=
  Finset.univ.filter fun x => stripKey x = c

theorem strip_column_mem (c : StripKey N) (x : Site N) :
    x ∈ stripColumn c ↔ stripKey x = c := by simp [stripColumn]

theorem strip_column_ext {c : StripKey N} {x y : Site N}
    (hx : x ∈ stripColumn c) (hy : y ∈ stripColumn c) (h : x 0 = y 0) : x = y := by
  have he := ((strip_column_mem ..).mp hx).trans ((strip_column_mem ..).mp hy).symm
  simp only [stripKey,Prod.mk.injEq] at he
  funext j
  fin_cases j
  · exact h
  · exact he.1
  · exact he.2.1
  exact he.2.2

def stripClock {n : ℕ} (i t : Fin n) := (t.val+n-i.val)%n

theorem strip_clock_gap {n : ℕ} (i t : Fin n) :
    cyclicGap i t = min (stripClock i t) (n - stripClock i t) := by
  simp only [stripClock,cyclicGap]
  by_cases h : t.val < i.val
  · rw [Nat.mod_eq_of_lt (by omega : t.val+n-i.val < n)]
    omega
  rw [show t.val+n-i.val = t.val-i.val+n by omega,Nat.add_mod_right,
    Nat.mod_eq_of_lt (by omega : t.val-i.val < n)]
  omega

theorem strip_clock_inj {n : ℕ} (i : Fin n) : Function.Injective (stripClock i) := by
  have eq (t : Fin n) :
      stripClock i t = if t.val < i.val then t.val+n-i.val else t.val-i.val := by
    unfold stripClock
    split
    · exact Nat.mod_eq_of_lt (by omega)
    rw [show t.val+n-i.val = t.val-i.val+n by omega,Nat.add_mod_right,
      Nat.mod_eq_of_lt (by omega : t.val-i.val < n)]
  intro t u h
  rw [eq,eq] at h
  exact Fin.ext (by split_ifs at h <;> omega)

theorem strip_column_size (o : Fin (N 0)) (r d : ℕ) (c : StripKey N) :
    (collar o r d (stripColumn c)).card ≤ 2 * (d+1) := by
  let b := Finset.Icc r (r+d)
  let q := fun x : Site N => stripClock o (x 0)
  have he : Set.InjOn q (collar o r d (stripColumn c) : Set (Site N)) :=
    fun _ hx _ hy h => strip_column_ext ((collar_mem _).mp hx).1 ((collar_mem _).mp hy).1
      (strip_clock_inj o h)
  have hs : (collar o r d (stripColumn c)).image q ⊆ b ∪ b.image (fun i => N 0 - i) := by
    intro i hi
    obtain ⟨x,hx,rfl⟩ := Finset.mem_image.mp hi
    have hh : ribbonHeight o x ∈ b := Finset.mem_Icc.mpr ((collar_mem _).mp hx).2
    rw [ribbonHeight,strip_clock_gap] at hh
    have hq : q x ≤ N 0 := (Nat.mod_lt _ (x 0).pos).le
    by_cases ha : q x ≤ N 0 - q x
    · rw [min_eq_left ha] at hh
      exact Finset.mem_union_left _ hh
    rw [min_eq_right (le_of_not_ge ha)] at hh
    exact Finset.mem_union_right _ (Finset.mem_image.mpr ⟨_,hh,Nat.sub_sub_self hq⟩)
  rw [← Finset.card_image_of_injOn he]
  refine (Finset.card_le_card hs).trans ((Finset.card_union_le ..).trans ?_)
  have hb : b.card = d+1 := by simp [b,Nat.card_Icc]; omega
  exact (Nat.add_le_add_left Finset.card_image_le _).trans (by rw [hb]; omega)

#print axioms strip_column_mem
#print axioms strip_column_ext
#print axioms strip_clock_gap
#print axioms strip_clock_inj
#print axioms strip_column_size
end
end GapChain.Thermal
