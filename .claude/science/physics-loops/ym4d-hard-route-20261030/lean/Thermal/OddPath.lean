import Thermal.OddWord
import Thermal.ReflectWeights

namespace GapChain.Thermal
open Kernel
noncomputable section
variable {I J X : Type*} {m : ℕ}

theorem odd_start (m : ℕ) :
    finRotate _ (0 : OddIndex m) = (Fin.castAdd (m+1) (0 : Fin (m+1))).succ :=
  finRotate_of_lt (by omega : 0 < m+1+(m+1))

theorem odd_left (i : Fin m) :
    finRotate _ (Fin.castAdd (m+1) i.castSucc).succ = (Fin.castAdd (m+1) i.succ).succ :=
  finRotate_of_lt (by omega : i.val+1 < m+1+(m+1))

theorem odd_middle (m : ℕ) :
    finRotate _ (Fin.castAdd (m+1) (Fin.last m)).succ =
      (Fin.natAdd (m+1) (0 : Fin (m+1))).succ :=
  finRotate_of_lt (by omega : m+1 < m+1+(m+1))

theorem odd_right (i : Fin m) :
    finRotate _ (Fin.natAdd (m+1) i.castSucc).succ = (Fin.natAdd (m+1) i.succ).succ :=
  finRotate_of_lt (by omega : m+1+i.val+1 < m+1+(m+1))

theorem odd_end (m : ℕ) :
    finRotate _ (Fin.natAdd (m+1) (Fin.last m)).succ = (0 : OddIndex m) :=
  finRotate_last

def oddValues (c d : Fin (m+1) → J) (j : J) : OddIndex m → J :=
  Fin.cons j (joinValues c d)

theorem split_odd_values (v : OddIndex m → J) :
    ∃ c d : Fin (m+1) → J, ∃ j : J, v = oddValues c d j := by
  obtain ⟨c,d,h⟩ := split_values (m := m) (fun i => v i.succ)
  refine ⟨c,d,v 0,?_⟩
  funext i
  cases i using Fin.cases with
  | zero => simp [oddValues]
  | succ i => simpa only [oddValues,Fin.cons_succ] using congrFun h i

variable [TopologicalSpace X]

def oddHalf (K : I → PairFn X) (A : Fin (m+1) → I) (r : X) :
    C((Fin (m+1) → X),ℝ) :=
  ⟨fun x => K (A 0) (r,x 0) * halfPath K (fun i : Fin m => A i.succ) x, by fun_prop⟩

theorem odd_product (K : I → PairFn X) (h : ∀ i, InCone (K i))
    (A B : Fin (m+1) → I) (a : I) (r : X) (z : CircleIndex m → X)
    (x y : Fin (m+1) → X)
    (hx : ∀ i, z (Fin.castAdd (m+1) i) = x i)
    (hy : ∀ i, z (Fin.natAdd (m+1) i) = y i.rev) :
    ringProduct K (oddWord A B a) (Fin.cons r z) =
      pathBond (Fin.last m) (K a) (x,y) * (oddHalf K A r x * oddHalf K B r y) := by
  rw [ringProduct,Fin.prod_univ_succ,Fin.prod_univ_add,Fin.prod_univ_castSucc,Fin.prod_univ_castSucc]
  simp only [oddWord,odd_start,odd_left,odd_middle,odd_right,odd_end,Fin.cons_zero,Fin.cons_succ,
    joinWord,Fin.addCases_left,Fin.addCases_right,Fin.snoc_castSucc,Fin.snoc_last,
    hx,hy,Fin.rev_succ,Fin.rev_castSucc,Fin.rev_zero,Fin.rev_last]
  have he : ∏ i : Fin m, K (B i.rev.succ) (y i.rev.succ,y i.rev.castSucc) =
      halfPath K (fun i : Fin m => B i.succ) y := by
    refine Eq.trans ?_ (Equiv.prod_comp (Fin.revPerm (n := m))
      (fun i => K (B i.succ) (y i.castSucc,y i.succ)))
    exact Finset.prod_congr rfl (fun i _ => cone_symm (h (B i.rev.succ)) _ _)
  rw [he,cone_symm (h (B 0)) (y 0) r]
  change K (A 0) (r,x 0) * ((halfPath K (fun i : Fin m => A i.succ) x *
      K a (x (Fin.last _),y (Fin.last _))) *
      (halfPath K (fun i : Fin m => B i.succ) y * K (B 0) (r,y 0))) =
    K a (x (Fin.last _),y (Fin.last _)) *
      ((K (A 0) (r,x 0) * _) * (K (B 0) (r,y 0) * _))
  ring

theorem odd_weight (W : J → C(X,ℝ)) (c d : Fin (m+1) → J) (j : J)
    (r : X) (z : CircleIndex m → X) :
    pathWeight W (oddValues c d j) (Fin.cons r z) =
      W j r * pathWeight W (joinValues c d) z := by
  simp only [pathWeight,ContinuousMap.coe_mk,oddValues,Fin.prod_univ_succ,Fin.cons_zero,Fin.cons_succ]

#print axioms odd_start
#print axioms odd_left
#print axioms odd_middle
#print axioms odd_right
#print axioms odd_end
#print axioms split_odd_values
#print axioms odd_product
#print axioms odd_weight
end
end GapChain.Thermal
