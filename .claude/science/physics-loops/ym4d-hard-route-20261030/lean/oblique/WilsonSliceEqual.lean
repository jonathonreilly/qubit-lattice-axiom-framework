import WilsonSliceCrossing

/-! Equal widths related by reflection through a lattice plane. -/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Transfer
open Fold Wave Split Information

variable {G : GaugeModel} {N : ℕ} [NeZero N] (I J : Slab N)
  {r : ℕ} (a : I.a + J.b = 2*r) (b : I.b + J.a = 2*r)
include a b

theorem inside_val (x : Site N) (l : I.a ≤ (x 2).val) (h : (x 2).val ≤ I.b) :
    (rev (r:ZMod N) x 2).val = 2*r-(x 2).val := by
  have := J.right
  exact reverse_val _ (by simp [two_mul]) x (by omega) (by omega)

theorem inside (x : Site N) :
    side true (I.depth.r x) ↔ side true (J.depth.r (rev r x)) := by
  rw [Information.upper,Information.upper]
  constructor
  · rintro ⟨l,h⟩
    rw [inside_val I J a b x l h]
    omega
  · rintro ⟨l,h⟩
    have e := inside_val J I ((Nat.add_comm _ _).trans b) ((Nat.add_comm _ _).trans a) _ l h
    rw [twice] at e
    omega

theorem outside (x : Site N) :
    side false (I.depth.r x) ↔ side false (J.depth.r (rev r x)) := by
  have e := inside I J a b x
  rw [Information.upper,Information.upper] at e
  rw [Information.lower,Information.lower]
  by_cases hx : I.a ≤ (x 2).val ∧ (x 2).val ≤ I.b
  · rw [inside_val I J a b x hx.1 hx.2]
    omega
  omega

variable [SecondCountableTopology G.Carrier] (ct : Continuous G.normalizedRealTrace)
  (s : SymmTrace G) (cy : Cyclic G) (β : ℝ) (y : ℕ)
include s cy

theorem exchange_kernel (U V : Field G N) :
    kernel ct β y I (U,V) = kernel ct β y J (V,U) := by
  change path I.depth β ct true (two I y U V) = path J.depth β ct true (two J y V U)
  rw [← path_reverse I J r (inside I J a b) (outside I J a b) s cy β ct]
  apply spatialPath ct cy
  intro x hx i hi
  rw [Slab.wall] at hx
  have := I.span
  have := J.span
  have e := inside_val I J a b x (by omega) (by omega)
  simp only [two,Time.reflect,invert,perm,hi,↓reduceIte,rev_y,e]
  split_ifs <;> first | rfl | omega

omit a b in
theorem same_kernel (p : ℕ) (k : I.a+2*p = I.b) (l : J.a+2*p = J.b)
    (m : ∃ i, I.a+J.a = 2*i) :
    kernel ct β y I = kernel ct β y J := by
  obtain ⟨i,hi⟩ := m
  ext ⟨U,V⟩
  rw [exchange_kernel I J (r:=i+p) (by omega) (by omega) ct s cy β,
    exchange_kernel J J (r:=J.a+p) (by omega) (by omega) ct s cy β]

#print axioms exchange_kernel
#print axioms same_kernel
end ObliqueWilson.Time.Transfer
