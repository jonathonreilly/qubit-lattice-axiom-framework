import Thermal.ReflectPair
import Thermal.ReflectIndex

namespace GapChain.Thermal
open Kernel MeasureTheory
noncomputable section

variable {I X : Type*} [TopologicalSpace X] [CompactSpace X] {m : ℕ}

def halfPath (K : I → PairFn X) (A : Fin m → I) : C((Fin (m+1) → X),ℝ) :=
  ⟨fun x => ∏ i, K (A i) (x i.castSucc,x i.succ), by fun_prop⟩

def atStep (i : Fin (m+1)) : C((Fin (m+1) → X),X) :=
  ⟨fun x => x i,continuous_apply i⟩

def pathBond (i : Fin (m+1)) (p : PairFn X) : PairFn (Fin (m+1) → X) :=
  p.comp ((atStep i).prodMap (atStep i))

def pathSeams (m : ℕ) (p q : PairFn X) : PairFn (Fin (m+1) → X) :=
  pathBond (Fin.last m) p * pathBond 0 q

theorem path_seams_order {p q t : PairFn X} (hp : InCone p) (hq : InCone q)
    (ht : InCone t) (ha : InCone (t-p)) (hb : InCone (t-q)) (m : ℕ) :
    InCone (pathSeams m p q) ∧ InCone (pathSeams m t t - pathSeams m p q) := by
  refine ⟨cone_mul (cone_pull _ hp) (cone_pull _ hq),?_⟩
  have he : pathSeams m t t - pathSeams m p q =
      pathSeams m (t-p) t + pathSeams m p (t-q) := by
    ext z
    simp only [pathSeams,pathBond,ContinuousMap.sub_apply,ContinuousMap.mul_apply,
      ContinuousMap.add_apply,ContinuousMap.comp_apply]
    ring
  rw [he]
  exact cone_plus (cone_mul (cone_pull _ ha) (cone_pull _ ht))
    (cone_mul (cone_pull _ hp) (cone_pull _ hb))

def ringProduct (K : I → PairFn X) {n : ℕ} (w : Fin n → I) (z : Fin n → X) :=
  ∏ i, K (w i) (z i,z (finRotate n i))

omit [CompactSpace X] in
theorem path_product (K : I → PairFn X) (h : ∀ i, InCone (K i))
    (A B : Fin m → I) (a b : I) (z : CircleIndex m → X)
    (x y : Fin (m+1) → X)
    (hx : ∀ i, z (Fin.castAdd (m+1) i) = x i)
    (hy : ∀ i, z (Fin.natAdd (m+1) i) = y i.rev) :
    ringProduct K (joinWord A B a b) z =
      pathSeams m (K a) (K b) (x,y) * (halfPath K A x * halfPath K B y) := by
  rw [ringProduct,Fin.prod_univ_add,Fin.prod_univ_castSucc,Fin.prod_univ_castSucc]
  simp only [joinWord,Fin.addCases_left,Fin.addCases_right,Fin.snoc_castSucc,Fin.snoc_last,
    turn_left,turn_middle,turn_right,turn_end,hx,hy,Fin.rev_succ,Fin.rev_castSucc,Fin.rev_zero,
    Fin.rev_last]
  have he : ∏ i : Fin m, K (B i.rev) (y i.rev.succ,y i.rev.castSucc) = halfPath K B y := by
    refine Eq.trans ?_ (Equiv.prod_comp (Fin.revPerm (n := m))
      (fun i => K (B i) (y i.castSucc,y i.succ)))
    exact Finset.prod_congr rfl (fun i _ => cone_symm (h (B i.rev)) _ _)
  rw [he,cone_symm (h b) (y 0) (x 0)]
  change (halfPath K A x * K a (x (Fin.last _),y (Fin.last _))) *
    (halfPath K B y * K b (x 0,y 0)) =
    (K a (x (Fin.last _),y (Fin.last _)) * K b (x 0,y 0)) * _
  ring

#print axioms path_seams_order
#print axioms path_product
end
end GapChain.Thermal
