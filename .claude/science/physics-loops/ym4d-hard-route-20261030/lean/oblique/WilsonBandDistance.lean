import WilsonBandMix

/-!
An exponential weight for every mask, on an arbitrary depth.
For the box depth the number of sites charged depends on the
outer radius alone, even on a much larger periodic lattice.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
open scoped Classical
namespace ObliqueWilson.Wave.Band
open Fold Local

theorem index_exists (E : ℕ → Bool) (b x : ℕ) :
    ∃ a : ℕ, ∀ i, E i → b ≤ Nat.dist i x + a :=
  ⟨b,fun _ _ => Nat.le_add_left _ _⟩

def degree (E : ℕ → Bool) (b x : ℕ) := Nat.find (index_exists E b x)

theorem shift_degree (E : ℕ → Bool) (b : ℕ) {x y : ℕ}
    (a : y ≤ x+2) (c : x ≤ y+2) : degree E b y ≤ degree E b x + 2 := by
  apply Nat.find_min' (index_exists E b y)
  intro i hi
  have h : b ≤ Nat.dist i x + degree E b x := Nat.find_spec (index_exists E b x) i hi
  unfold Nat.dist at *
  omega

variable {N : ℕ} (d : Depth N) (E O : ℕ → Bool) (b : ℕ)

def weightOn (i : Site N) : ℝ := 2^(degree E b (d.r i)) / 2^b

theorem weightOn_pos (i : Site N) : 0 < weightOn d E b i := by
  unfold weightOn
  positivity

theorem anchor (i : Site N) (hi : E (d.r i)) : 1 ≤ weightOn d E b i := by
  have a : b ≤ degree E b (d.r i) := by
    simpa [Nat.dist,degree] using Nat.find_spec (index_exists E b (d.r i)) _ hi
  rw [weightOn,le_div_iff₀ (by positivity),one_mul]
  exact pow_le_pow_right₀ (by norm_num) a

theorem back_nbr (i j : Site N) (h : j ∈ nbr i) : i ∈ nbr j := by
  obtain ⟨x,hx,hj⟩ := mem_biUnion.mp h
  refine mem_biUnion.mpr ⟨x,?_,?_⟩
  · rcases mem_insert.mp hj with rfl|a
    · exact mem_insert_self _ _
    obtain ⟨j,_,rfl⟩ := mem_image.mp a
    exact mem_insert_of_mem (mem_image.mpr ⟨j,mem_univ _,add_sub_cancel_right _ _⟩)
  · rcases mem_insert.mp hx with rfl|a
    · exact mem_insert_self _ _
    obtain ⟨j,_,rfl⟩ := mem_image.mp a
    exact mem_insert_of_mem (mem_image.mpr ⟨j,mem_univ _,sub_add_cancel _ _⟩)

theorem weightOn_near (i j : Site N) (h : j ∈ nbr i) :
    weightOn d E b j ≤ 4 * weightOn d E b i := by
  have z := pow_le_pow_right₀ (by norm_num : (1:ℝ) ≤ 2)
    (shift_degree E b (reach d i j h) (reach d j i (back_nbr i j h)))
  rw [pow_add] at z
  unfold weightOn
  rw [← mul_div_assoc]
  exact div_le_div_of_nonneg_right (by linarith only [z]) (by positivity)

variable [NeZero N]

def apart := ∀ i j, E i → O j → b ≤ Nat.dist i j

theorem mask_cost (gap : apart E O b) :
    Local.cost (weightOn d E b) (initialOsc d O) = volumeOn d O * (2/(2:ℝ)^b) := by
  have h (i : Site N) (hi : O (d.r i)) : degree E b (d.r i) = 0 := by
    apply Nat.eq_zero_of_le_zero
    exact Nat.find_min' (index_exists E b (d.r i)) (fun j hj => by simpa using gap j _ hj hi)
  unfold Local.cost initialOsc
  simp only [mul_ite,mul_zero,← sum_filter]
  refine (sum_congr rfl (g := fun _ => 2 / (2:ℝ)^b) ?_).trans ?_
  · intro i hi
    rw [weightOn,h _ (mem_filter.mp hi).2,pow_zero]
    ring
  · rw [sum_const,nsmul_eq_mul]
    rfl

def code (R : ℕ) (x : ZMod N) : Fin (2*R+1) :=
  ⟨min (if x.val ≤ R then x.val else R + (N - x.val)) (2*R), by omega⟩

theorem same_code {R : ℕ} {x y : ZMod N} (a : radius x ≤ R) (b : radius y ≤ R)
    (e : code R x = code R y) : x = y := by
  apply ZMod.val_injective
  have h := congrArg Fin.val e
  simp only [code] at h
  have := x.val_lt
  have := y.val_lt
  unfold radius at a b
  split_ifs at h <;> omega

theorem box_volume {R : ℕ} (inbox : ∀ i, O i → i ≤ R) :
    volumeOn (box N) O ≤ (2*R+1)^4 := by
  let f (x : Site N) : Fin 4 → Fin (2*R+1) := fun i => code R (x i)
  have card : (univ : Finset (Fin 4 → Fin (2*R+1))).card = (2*R+1)^4 := by
    simp
  rw [← card]
  apply card_le_card_of_injOn f
  · exact fun _ _ => mem_univ _
  · intro x hx y hy h
    funext i
    exact same_code ((component x i).trans (inbox _ (mem_filter.mp hx).2))
      ((component y i).trans (inbox _ (mem_filter.mp hy).2)) (congrFun h i)

#print axioms weightOn_near
#print axioms mask_cost
#print axioms box_volume
end ObliqueWilson.Wave.Band
