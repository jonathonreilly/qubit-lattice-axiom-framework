import WilsonOsc
import WilsonPair

/-!
Uniform constants for updating all four outgoing links at a single
site. Collisions on small periodic lattices can only reduce the
cardinalities. No estimate uses the total number of sites.
-/
noncomputable section
open Finset YangMills.Wilson
namespace ObliqueWilson.Local
open Fold
variable {N : ℕ} {G : GaugeModel}

def src (x : Site N) : Finset (Site N) := insert x (univ.image fun a : Fin 4 => x - Pi.single a 1)
def dst (x : Site N) : Finset (Site N) := insert x (univ.image fun a : Fin 4 => x + Pi.single a 1)
def nbr (i : Site N) := (src i).biUnion dst

theorem count_src (x : Site N) : (src x).card ≤ 5 := by
  exact (card_insert_le _ _).trans (Nat.add_le_add_right card_image_le 1)

theorem count_dst (x : Site N) : (dst x).card ≤ 5 := by
  exact (card_insert_le _ _).trans (Nat.add_le_add_right card_image_le 1)

theorem step_src (x : Site N) (a : Fin 4) : x - Pi.single a 1 ∈ src x :=
  mem_insert_of_mem (mem_image_of_mem _ (mem_univ a))

theorem count_union {s : Finset (Site N)} {n m : ℕ} (hs : s.card ≤ n)
    {f : Site N → Finset (Site N)} (hf : ∀ i, (f i).card ≤ m) : (s.biUnion f).card ≤ n*m := by
  calc
    _ ≤ ∑ i ∈ s, (f i).card := card_biUnion_le
    _ ≤ ∑ _ ∈ s, m := sum_le_sum fun i _ => hf i
    _ ≤ _ := by rw [sum_const,smul_eq_mul]; exact Nat.mul_le_mul_right _ hs

theorem count_nbr (i : Site N) : (nbr i).card ≤ 25 :=
  count_union (count_src i) count_dst

theorem self_nbr (i : Site N) : i ∈ nbr i :=
  mem_biUnion.mpr ⟨i,mem_insert_self _ _,mem_insert_self _ _⟩

variable (d : Depth N)
theorem src_depth (i x : Site N) (h : x ∈ src i) : d.r x ≤ d.r i + 1 := by
  rcases mem_insert.mp h with rfl|h
  · omega
  obtain ⟨a,_,rfl⟩ := mem_image.mp h
  have h := (d.near (i - Pi.single a 1) a).2
  rw [show i - Pi.single a 1 + Pi.single a 1 = i by abel] at h
  exact h

theorem dst_depth (i x : Site N) (h : x ∈ dst i) : d.r x ≤ d.r i + 1 := by
  rcases mem_insert.mp h with rfl|h
  · omega
  obtain ⟨a,_,rfl⟩ := mem_image.mp h
  exact (d.near i a).1

theorem reach (i x : Site N) (h : x ∈ nbr i) : d.r x ≤ d.r i + 2 := by
  obtain ⟨j,a,b⟩ := mem_biUnion.mp h
  have := src_depth d _ _ a
  have := dst_depth d _ _ b
  omega

theorem read_face (p : Face N) {U V : Field G N}
    (eq : ∀ j ∈ dst p.val.1, U j = V j) : energy G U p = energy G V p := by
  rcases p with ⟨⟨x,a,b⟩,h⟩
  change ∀ j ∈ dst x, U j = V j at eq
  have e (k : Fin 4) : U (x+Pi.single k 1) = V (x+Pi.single k 1) :=
    eq _ (mem_insert_of_mem (mem_image_of_mem _ (mem_univ k)))
  simp only [energy,eq x (mem_insert_self _ _),e]

theorem far_face (i : Site N) (p : Face N) (h : p.val.1 ∉ src i) {U V : Field G N}
    (eq : agreeOff i U V) : energy G U p = energy G V p := by
  apply read_face
  intro j hj
  apply eq
  rintro rfl
  apply h
  rcases mem_insert.mp hj with rfl|he
  · exact mem_insert_self _ _
  obtain ⟨a,_,he⟩ := mem_image.mp he
  rw [← he]
  have e := step_src (p.val.1 + Pi.single a 1) a
  rw [show p.val.1 + Pi.single a 1 - Pi.single a 1 = p.val.1 by abel] at e
  exact e

variable [NeZero N]

def affected (i : Site N) := univ.filter (fun p : Face N => p.val.1 ∈ src i)

theorem count_affected (i : Site N) : (affected i).card ≤ 80 := by
  let s := src i ×ˢ (univ : Finset (Fin 4 × Fin 4))
  have h : (affected i).card ≤ s.card := by
    apply card_le_card_of_injOn Subtype.val
    · exact fun x hx => mem_product.mpr ⟨(mem_filter.mp hx).2,mem_univ _⟩
    · exact Subtype.val_injective.injOn
  unfold s at h
  rw [card_product,card_univ,Fintype.card_prod,Fintype.card_fin] at h
  exact h.trans (Nat.mul_le_mul_right _ (count_src i))

def delta (i : Site N) (U V : Field G N) := action G U - action G (put i U V)

theorem expand (i : Site N) (U V : Field G N) : delta i U V =
    ∑ p ∈ affected i, (energy G U p - energy G (put i U V) p) := by
  unfold delta action
  rw [← sum_sub_distrib]
  apply (sum_subset (filter_subset _ _) ?_).symm
  intro p hp h
  have e : p.val.1 ∉ src i := fun b => h (mem_filter.mpr ⟨hp,b⟩)
  exact sub_eq_zero.mpr (far_face i p e (put_off _ _ _))

theorem delta_local (i j : Site N) (far : j ∉ nbr i) (U W V : Field G N) (eq : agreeOff j U W) :
    delta i U V = delta i W V := by
  rw [expand,expand]
  apply sum_congr rfl
  intro p hp
  have same (k : Site N) (hk : k ∈ dst p.val.1) : U k = W k :=
    eq k (fun h => far (h ▸ mem_biUnion.mpr ⟨p.val.1,(mem_filter.mp hp).2,hk⟩))
  rw [read_face p same,read_face p (U := put i U V) (V := put i W V) (by
    intro k hk
    simp [put,same k hk])]

variable (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1)
include tr

omit [NeZero N] in
theorem mark_max (x : Site N) (U : Field G N) : |mark G x U| ≤ 4 := by
  have a := tilt_bounds G tr x true U
  have b := tilt_bounds G tr x false U
  unfold tilt at a b
  unfold mark
  rw [abs_le]
  constructor <;> linarith

theorem delta_max (i : Site N) (U V : Field G N) : |delta i U V| ≤ 160 := by
  have e (X : Field G N) (p : Face N) : 0 ≤ energy G X p ∧ energy G X p ≤ 2 := by
    rcases p with ⟨⟨x,a,b⟩,h⟩
    dsimp only [energy]
    have l := abs_le.mp (tr (X x a * X (x + Pi.single a 1) b *
      (X (x + Pi.single b 1) a)⁻¹ * (X x b)⁻¹))
    constructor <;> linarith
  rw [expand]
  refine (abs_sum_le_sum_abs _ _).trans ?_
  calc
    _ ≤ ∑ _ ∈ affected i, (2:ℝ) := sum_le_sum fun p _ => by
      rw [abs_le]
      constructor <;> linarith [e U p,e (put i U V) p]
    _ ≤ _ := by
      rw [sum_const,nsmul_eq_mul]
      have h : ((affected i).card : ℝ) ≤ 80 := by exact_mod_cast count_affected i
      linarith

#print axioms count_nbr
#print axioms count_affected
#print axioms delta_local
#print axioms delta_max
end ObliqueWilson.Local
