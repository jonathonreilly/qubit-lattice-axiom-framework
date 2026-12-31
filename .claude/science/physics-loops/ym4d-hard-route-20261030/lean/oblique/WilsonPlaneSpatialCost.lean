import WilsonPlaneEdge

/-! Remove the target face. The remaining energy difference depends
only on the near plane and costs at most 160, uniformly in volume. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Temporal
open Fold Wave Information Information.Junction Overlap.Two
open Response
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N] (L : Slab N) (x : Site N) {i : Fin 4} (hi : i < 2)
  (r : SU) (l : L.a = 5) (h : (x 2).val = 5)

def effect (p : Face N) (U : Field G N) :=
  Split.fraction L.depth true p *
    (YangMills.Wilson.energy G U p -
      YangMills.Wilson.energy G (changeLinks (leg i r) x U) p)

def rest (U : Field G N) := ∑ p ∈ univ.erase (face x hi), effect L x (i:=i) r p U

theorem rest_cont : Continuous (rest L x hi r) := by
  apply continuous_finsetSum
  intro p _
  exact continuous_const.mul ((face_cont G ct p).sub
    ((face_cont G ct p).comp (change_cont (leg i r) x)))

include l h in
theorem rest_kept {U V : Field G N} (eq : ∀ y : Site N, (y 2).val = 5 → U y = V y) :
    rest L x hi r U = rest L x hi r V := by
  apply sum_congr rfl
  intro p hp
  by_cases a : hit x i p
  · by_cases b : Split.whole L.depth true p
    · have w := spatial L x hi l h (mem_erase.mp hp).1 a b
      rcases p with ⟨⟨y,c,d⟩,e⟩
      have k (z : Site N) (hz : (z 2).val = 5) :
          changeLinks (leg i r) x U z = changeLinks (leg i r) x V z := by
        funext j
        simp only [changeLinks,eq z hz]
      simp only [effect,YangMills.Wilson.energy,eq _ w.1,eq _ w.2.1,eq _ w.2.2,
        k _ w.1,k _ w.2.1,k _ w.2.2]
    simp [effect,Split.fraction,b]
  simp only [effect,unchanged x r a,sub_self,mul_zero]

theorem rest_le (U : Field G N) : |rest L x hi r U| ≤ 160 := by
  let A := univ.erase (face x hi) ∩ Local.affected x
  have c : A.card ≤ 80 := (card_le_card inter_subset_right).trans (Local.count_affected x)
  have d : rest L x hi r U = ∑ p ∈ A, effect L x (i:=i) r p U := by
    symm
    refine sum_subset inter_subset_left (fun p hp ha => ?_)
    have e : p.val.1 ∉ Local.src x := fun k =>
      ha (mem_inter.mpr ⟨hp,mem_filter.mpr ⟨mem_univ _,k⟩⟩)
    rw [effect,Local.far_face _ _ e (Junction.fixed (leg i r) x U),sub_self,mul_zero]
  have z (p : Face N) : |effect L x (i:=i) r p U| ≤ 2 := by
    have b (W : Field G N) := SlabEnergy.limits (G:=G) W (su_bound 2 (by decide)) p
    have a := b U
    have k := b (changeLinks (leg i r) x U)
    unfold effect Split.fraction
    rw [abs_le]
    split_ifs <;> constructor <;> linarith only [a,k]
  rw [d]
  refine (abs_sum_le_sum_abs _ _).trans ((sum_le_sum (fun p _ => z p)).trans ?_)
  rw [sum_const,nsmul_eq_mul]
  linarith only [show (A.card:ℝ) ≤ 80 by exact_mod_cast c]

#print axioms rest_cont
#print axioms rest_kept
#print axioms rest_le
end ObliqueWilson.Time.Temporal
