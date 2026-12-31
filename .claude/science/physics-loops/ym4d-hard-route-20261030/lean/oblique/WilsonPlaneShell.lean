import WilsonPlaneSweep

/-! Face bases in the boundary of the four-dimensional cube. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Patch
open Fold Wave Split Strip Junction

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)

open scoped Classical in
def squareBox (N a n : ℕ) [NeZero N] := univ.filter (fun x : Site N =>
  ∀ i, a ≤ (x i).val ∧ (x i).val < a+n)

theorem inside (a n : ℕ) (x : Site N) :
    x ∈ squareBox N a n ↔ ∀ i, a ≤ (x i).val ∧ (x i).val < a+n := by
  simp only [squareBox,mem_filter,mem_univ,true_and]

theorem box_size (a n : ℕ) (fit : a+n ≤ N) :
    (squareBox N a n).card = n^4 := by
  let f : (Fin 4 → Fin n) → Site N := fun x i => ((a+(x i).val : ℕ) : ZMod N)
  have v (x : Fin 4 → Fin n) (i : Fin 4) : (f x i).val = a+(x i).val :=
    ZMod.val_natCast_of_lt (by have := (x i).isLt; omega)
  have inj : Function.Injective f := by
    intro x y h
    funext i
    have b := (v x i).symm.trans ((congrArg (fun w : Site N => (w i).val) h).trans (v y i))
    exact Fin.ext (Nat.add_left_cancel b)
  have e : squareBox N a n = univ.image f := by
    ext x
    rw [inside,mem_image]
    constructor
    · intro h
      let y : Fin 4 → Fin n := fun i => ⟨(x i).val-a,by have := h i; omega⟩
      refine ⟨y,mem_univ _,funext fun i => ZMod.val_injective _ ?_⟩
      rw [v]
      exact Nat.add_sub_of_le (h i).1
    rintro ⟨y,_,rfl⟩ i
    rw [v]
    have := (y i).isLt
    omega
  rw [e,card_image_of_injective _ inj]
  simp

def shellSites (N n : ℕ) [NeZero N] :=
  squareBox N 0 (n+2) \ squareBox N 1 n

def boundary (N n : ℕ) [NeZero N] :=
  univ.filter (fun p : Face N => p.val.1 ∈ shellSites N n)

theorem area_bound (n : ℕ) (fit : n+2 ≤ N) :
    (boundary N n).card ≤ 256 * (n+1)^3 := by
  have sub : squareBox N 1 n ⊆ squareBox N 0 (n+2) := by
    intro x h
    rw [inside] at h ⊢
    intro i
    have := h i
    omega
  let t := shellSites N n ×ˢ (univ : Finset (Fin 4 × Fin 4))
  have h : (boundary N n).card ≤ t.card :=
    card_le_card_of_injOn Subtype.val
      (fun p hp => mem_product.mpr ⟨(mem_filter.mp hp).2,mem_univ _⟩)
      Subtype.val_injective.injOn
  apply h.trans
  simp only [t,card_product,shellSites,card_sdiff_of_subset sub,
    box_size 0 (n+2) (by omega : 0+(n+2) ≤ N),box_size 1 n (by omega : 1+n ≤ N),
    card_univ,Fintype.card_prod,Fintype.card_fin]
  rw [Nat.sub_mul,Nat.sub_le_iff_le_add]
  nlinarith only [Nat.zero_le n,Nat.zero_le (n^2),Nat.zero_le (n^3)]

#print axioms box_size
#print axioms area_bound
end ObliqueWilson.Time.Information.Patch
