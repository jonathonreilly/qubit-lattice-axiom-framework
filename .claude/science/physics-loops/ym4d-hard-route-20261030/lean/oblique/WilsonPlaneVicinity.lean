import WilsonPlaneDebitBound

/-! A half-weight ratio only reads the neighbours of the
changed origin on its own side. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Patch
open Fold Wave Split Strip Junction

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)
open Local

omit [SecondCountableTopology G.Carrier] in
theorem near_half (r : Fin 4 → G.Carrier) (x : Site N) (L : Slab N) (u : Bool)
    {U V : Field G N} (h : ∀ y ∈ nbr x, side u (L.depth.r y) → U y = V y) :
    halfRatio ct β r x L u U = halfRatio ct β r x L u V := by
  simp only [halfRatio,ContinuousMap.coe_mk,piece,← Real.exp_sub,
    ← mul_sub,← sum_sub_distrib]
  congr 2
  apply sum_congr rfl
  intro p _
  by_cases b : p.val.1 ∈ Local.src x
  · by_cases a : whole L.depth u p
    · have e (W X : Field G N) (w : ∀ y ∈ nbr x, side u (L.depth.r y) → W y = X y) :
          YangMills.Wilson.energy G W p = YangMills.Wilson.energy G X p := by
        rcases p with ⟨⟨i,j,k⟩,l⟩
        have t (y) (hy : y ∈ dst i) := w y (mem_biUnion.mpr ⟨i,b,hy⟩)
        have q (v : Fin 4) : i+Pi.single v 1 ∈ dst i :=
          mem_insert_of_mem (mem_image_of_mem _ (mem_univ v))
        simp only [YangMills.Wilson.energy,t i (mem_insert_self _ _) a.1,
          t _ (q j) a.2.1,t _ (q k) a.2.2]
      rw [e U V h,e (changeLinks r x U) (changeLinks r x V) (fun y v z => by
        funext i
        simp only [changeLinks,h y v z])]
    simp [fraction,a]
  rw [← far_face x p b (Junction.fixed r x U),← far_face x p b (Junction.fixed r x V)]
  simp only [sub_self]

omit [NeZero N] in
theorem translate_nbr (z : Site N) {x y : Site N} (h : y ∈ nbr x) :
    z+y ∈ nbr (z+x) := by
  obtain ⟨a,b,c⟩ := mem_biUnion.mp h
  refine mem_biUnion.mpr ⟨z+a,?_,?_⟩
  · rcases mem_insert.mp b with rfl|b
    · exact mem_insert_self _ _
    obtain ⟨i,_,rfl⟩ := mem_image.mp b
    rw [← add_sub_assoc]
    exact step_src _ _
  rcases mem_insert.mp c with rfl|c
  · exact mem_insert_self _ _
  obtain ⟨i,_,rfl⟩ := mem_image.mp c
  rw [← add_assoc]
  exact mem_insert_of_mem (mem_image_of_mem _ (mem_univ i))

theorem neighbour {x y : Site N} (h : y ∈ nbr x) (i : Fin 4)
    (lo : 1 ≤ (x i).val) (hi : (x i).val+1 < N) :
    (x i).val ≤ (y i).val+1 ∧ (y i).val ≤ (x i).val+1 := by
  obtain ⟨a,b,c⟩ := mem_biUnion.mp h
  have w : x ∈ dst a := by
    rcases mem_insert.mp b with rfl|b
    · exact mem_insert_self _ _
    obtain ⟨j,_,rfl⟩ := mem_image.mp b
    exact mem_insert_of_mem (mem_image.mpr ⟨j,mem_univ _,sub_add_cancel _ _⟩)
  have := one_step w i
  have := advance c (by omega : (a i).val+1 < N)
  omega

#print axioms near_half
#print axioms neighbour
end ObliqueWilson.Time.Information.Patch
