import Thermal.ReflectPath

/-! Vertex weights in the cycle are copied along with the interior
bonds in each reflected half. The two cut bonds carry no vertex weights. -/

namespace GapChain.Thermal
open Kernel MeasureTheory
noncomputable section

variable {X I J : Type*} {m n : ℕ}

def joinValues (x y : Fin (m+1) → J) : CircleIndex m → J :=
  Fin.addCases x (fun i => y i.rev)

theorem split_values (v : CircleIndex m → J) :
    ∃ x y : Fin (m+1) → J, v = joinValues x y := by
  refine ⟨fun i => v (Fin.castAdd (m+1) i),fun i => v (Fin.natAdd (m+1) i.rev),?_⟩
  funext i
  cases i using Fin.addCases <;>
    simp only [joinValues,Fin.addCases_left,Fin.addCases_right,Fin.rev_rev]

variable [TopologicalSpace X] [CompactSpace X]

def pathWeight (W : J → C(X,ℝ)) (v : Fin n → J) : C((Fin n → X),ℝ) :=
  ⟨fun x => ∏ i, W (v i) (x i),by fun_prop⟩

omit [CompactSpace X] in
theorem path_weight_split (W : J → C(X,ℝ)) (c d : Fin (m+1) → J) (z : CircleIndex m → X)
    (x y : Fin (m+1) → X)
    (hx : ∀ i, z (Fin.castAdd (m+1) i) = x i)
    (hy : ∀ i, z (Fin.natAdd (m+1) i) = y i.rev) :
    pathWeight W (joinValues c d) z = pathWeight W c x * pathWeight W d y := by
  simp only [pathWeight,ContinuousMap.coe_mk]
  rw [Fin.prod_univ_add]
  simp only [joinValues,Fin.addCases_left,Fin.addCases_right,hx,hy]
  exact congrArg (_ * ·) (Equiv.prod_comp (Fin.revPerm (n := m+1)) (fun i => W (d i) (y i)))

variable [MeasurableSpace X] [BorelSpace X] [SecondCountableTopology X]
variable (μ : Measure X) [IsProbabilityMeasure μ]
variable (K : I → PairFn X) (W : J → C(X,ℝ))

def weightedRing (w : Fin n → I) (v : Fin n → J) :=
  ∫ z, ringProduct K w z * pathWeight W v z ∂copies μ n

omit [CompactSpace X] [BorelSpace X] in
theorem rotate_weighted [NeZero n] (w : Fin n → I) (v : Fin n → J) (r : Fin n) :
    weightedRing μ K W (fun j => w (r+j)) (fun j => v (r+j)) = weightedRing μ K W w v := by
  let e := Equiv.addLeft r
  have hm := (measurePreserving_piCongrLeft (fun _ : Fin n => μ) e).symm _
  unfold weightedRing
  rw [← hm.integral_comp' (fun z =>
    ringProduct K (fun j => w (r+j)) z * pathWeight W (fun j => v (r+j)) z)]
  refine integral_congr_ae (ae_of_all _ fun z => ?_)
  refine congrArg₂ (· * ·) ?_ (Equiv.prod_comp e (fun i => W (v i) (z i)))
  refine Eq.trans ?_ (Equiv.prod_comp e (fun i => K (w i) (z i,z (finRotate n i))))
  refine Finset.prod_congr rfl fun i _ => ?_
  change K (w (r+i)) (z (r+i),z (r+finRotate n i)) =
    K (w (r+i)) (z (r+i),z (finRotate n (r+i)))
  rw [finRotate_apply,finRotate_apply,add_assoc]

theorem reflect_weighted (h : ∀ i, InCone (K i))
    (A B : Fin m → I) (a b : I) (c d : Fin (m+1) → J) :
    weightedRing μ K W (joinWord A B a b) (joinValues c d) =
      pathPair (copies μ (m+1)) (pathSeams m (K a) (K b))
        (halfPath K A * pathWeight W c) (halfPath K B * pathWeight W d) := by
  let e := (MeasurableEquiv.piCongrLeft (fun _ : CircleIndex m => X) (halfIndex m)).symm.trans
    (MeasurableEquiv.sumPiEquivProdPi (fun _ => X))
  have he : MeasurePreserving e (copies μ (m+1+(m+1)))
      ((copies μ (m+1)).prod (copies μ (m+1))) :=
    (measurePreserving_sumPiEquivProdPi (fun _ : Fin (m+1) ⊕ Fin (m+1) => μ)).comp
      ((measurePreserving_piCongrLeft (fun _ : CircleIndex m => μ) (halfIndex m)).symm _)
  let F (v : (Fin (m+1) → X) × (Fin (m+1) → X)) :=
    pathSeams m (K a) (K b) v *
      ((halfPath K A v.1 * pathWeight W c v.1) * (halfPath K B v.2 * pathWeight W d v.2))
  refine Eq.trans ?_ (he.integral_comp' F)
  refine integral_congr_ae (ae_of_all _ fun z => ?_)
  have hy (i : Fin (m+1)) : z (Fin.natAdd (m+1) i) = (e z).2 i.rev := by
    change z (Fin.natAdd (m+1) i) = z (Fin.natAdd (m+1) i.rev.rev)
    rw [Fin.rev_rev]
  dsimp only [F]
  rw [path_product K h A B a b z (e z).1 (e z).2 (fun _ => rfl) hy,
    path_weight_split W c d z (e z).1 (e z).2 (fun _ => rfl) hy]
  ring

theorem weighted_domination [Fintype I] [Fintype J] (o : I) (d : I → ℕ)
    (hd : ∀ i, d i = 0 ↔ i = o) (h : ∀ i, InCone (K i)) (hle : ∀ i, InCone (K o - K i))
    (w : CircleIndex m → I) (v : CircleIndex m → J) :
    ∃ u : CircleIndex m → J,
      weightedRing μ K W w v ≤ weightedRing μ K W (fun _ : CircleIndex m => o) u := by
  classical
  have hex (q : CircleIndex m → I) : ∃ y : CircleIndex m → J, ∀ x,
      weightedRing μ K W q x ≤ weightedRing μ K W q y := by
    obtain ⟨y,_,hy⟩ := Finset.univ.exists_max_image (weightedRing μ K W q)
      ⟨v,Finset.mem_univ _⟩
    exact ⟨y,fun x => hy x (Finset.mem_univ _)⟩
  choose g hg using hex
  let F (q : CircleIndex m → I) := weightedRing μ K W q (g q)
  have hrot (q : CircleIndex m → I) (r : CircleIndex m) : F q ≤ F (fun i => q (r+i)) :=
    (rotate_weighted μ K W q (g q) r).symm.le.trans (hg _ _)
  have hs (q : CircleIndex m → I) (r : CircleIndex m) : F (fun i => q (r+i)) = F q := by
    refine le_antisymm ?_ (hrot q r)
    simpa only [← add_assoc,add_neg_cancel,zero_add] using hrot (fun i => q (r+i)) (-r)
  refine ⟨g (fun _ => o),(hg _ _).trans (word_maximum o d hd F hs ?_ w)⟩
  intro A B a b
  obtain ⟨x,y,hxy⟩ := split_values (g (joinWord A B a b))
  refine le_trans ?_ (add_le_add (hg _ (joinValues x x)) (hg _ (joinValues y y)))
  unfold F
  rw [hxy,reflect_weighted μ K W h,reflect_weighted μ K W h,reflect_weighted μ K W h]
  obtain ⟨hp,hq⟩ := path_seams_order (h a) (h b) (h o) (hle a) (hle b) m
  exact path_pair_le _ hp hq _ _

#print axioms split_values
#print axioms path_weight_split
#print axioms rotate_weighted
#print axioms reflect_weighted
#print axioms weighted_domination
end
end GapChain.Thermal
