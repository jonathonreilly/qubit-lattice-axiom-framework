import WilsonTimeSlab
import WilsonLocal

/-!
Cost for replacing one time slice. Count both possible origin
times and overcount the ordered coordinate pairs by 4².
-/
noncomputable section
open YangMills.Wilson Finset
namespace ObliqueWilson.Time
open Fold

variable {N : ℕ} [NeZero N] {G : GaugeModel}

def distance (t : ZMod N) (ht : t ≠ 0) : Depth N where
  r x := if x 2 = t then 1 else 0
  stable x := rfl
  origin := by simp [Ne.symm ht]
  near x a := by split_ifs <;> omega
  face x a b := by split_ifs <;> omega

def off (k : ℕ) := decide (k = 0)

omit [NeZero N] in
theorem replace_at (t : ZMod N) (ht : t ≠ 0) (U V : Field G N) (x : Site N) :
    sew (distance t ht) off U V x = if x 2 = t then V x else U x := by
  by_cases e : x 2 = t <;> simp [sew,distance,e,off]

def touched (t : ZMod N) :=
  univ.filter (fun p : Face N => p.val.1 2 = t ∨ p.val.1 2 + 1 = t)

theorem count (t : ZMod N) : (touched t).card ≤ 32 * N^3 := by
  let code : Face N → Bool × (Fin 3 → ZMod N) × Fin 4 × Fin 4 := fun p =>
    let x := p.val.1
    (decide (x 2 = t), ![x 0,x 1,x 3],p.val.2)
  have h : (touched t).card ≤ (univ : Finset (Bool × (Fin 3 → ZMod N) × Fin 4 × Fin 4)).card := by
    apply card_le_card_of_injOn code (fun _ _ => mem_univ _)
    rintro ⟨⟨x,a,b⟩,h⟩ hx ⟨⟨y,c,d⟩,k⟩ hy eq
    have ha : x 2 = t ∨ x 2 + 1 = t := (mem_filter.mp hx).2
    have hb : y 2 = t ∨ y 2 + 1 = t := (mem_filter.mp hy).2
    simp only [code,Prod.mk.injEq] at eq
    obtain ⟨e,p,rfl,rfl⟩ := eq
    have ht : x 2 = y 2 := by
      by_cases u : x 2 = t
      · have v : y 2 = t := of_decide_eq_true (e.symm.trans (decide_eq_true u))
        exact u.trans v.symm
      · have v : y 2 ≠ t := fun l => u (of_decide_eq_true (e.trans (decide_eq_true l)))
        exact add_right_cancel ((ha.resolve_left u).trans (hb.resolve_left v).symm)
    have hh : x = y := by
      funext i
      fin_cases i
      · exact congrFun p 0
      · exact congrFun p 1
      · exact ht
      · exact congrFun p 2
    subst y
    rfl
  apply h.trans
  simp [ZMod.card]
  omega

variable (tr : ∀ x, |G.normalizedRealTrace x| ≤ 1)
include tr in
theorem action_price (t : ZMod N) (ht : t ≠ 0) (U V : Field G N) :
    |action G U - action G (sew (distance t ht) off U V)| ≤ 64 * (N:ℝ)^3 := by
  let W := sew (distance t ht) off U V
  have eq : action G U - action G W = ∑ p ∈ touched t, (energy G U p - energy G W p) := by
    unfold action
    rw [← sum_sub_distrib]
    apply (sum_subset (filter_subset _ _) ?_).symm
    intro p hp hn
    apply sub_eq_zero.mpr
    apply Local.read_face
    intro j hj
    have ne : j 2 ≠ t := by
      intro e
      apply hn
      apply mem_filter.mpr
      refine ⟨hp,?_⟩
      rcases mem_insert.mp hj with h|h
      · exact Or.inl (h ▸ e)
      obtain ⟨i,_,rfl⟩ := mem_image.mp h
      rcases Slab.inc p.val.1 i with a|a
      · exact Or.inl (a.symm.trans e)
      · exact Or.inr (a.symm.trans e)
    unfold W
    rw [replace_at,if_neg ne]
  have faceCost (p : Face N) : |energy G U p - energy G W p| ≤ 2 := by
    obtain ⟨⟨x,a,b⟩,h⟩ := p
    have e (A : Field G N) := abs_le.mp
      (tr (A x a * A (x + Pi.single a 1) b * (A (x + Pi.single b 1) a)⁻¹ * (A x b)⁻¹))
    simp only [energy,abs_le]
    constructor <;> linarith only [e U,e W]
  change |action G U - action G W| ≤ _
  rw [eq]
  refine (abs_sum_le_sum_abs _ _).trans ((sum_le_sum (s := touched t) (fun p _ => faceCost p)).trans ?_)
  rw [sum_const,nsmul_eq_mul]
  have h : ((touched t).card : ℝ) ≤ 32*(N:ℝ)^3 := by exact_mod_cast count t
  linarith only [h]

def share (N : ℕ) (β : ℝ) := Real.exp (-(64 * |β| * (N:ℝ)^3))

theorem share_range (N : ℕ) (β : ℝ) : 0 < share N β ∧ share N β ≤ 1 :=
  ⟨Real.exp_pos _,Real.exp_le_one_iff.mpr (neg_nonpos.mpr (by positivity))⟩

include tr in
theorem pay (t : ZMod N) (ht : t ≠ 0) (β : ℝ) (U V : Field G N) :
    share N β * weight β U ≤ weight β (sew (distance t ht) off U V) := by
  rw [share,weight,weight,← Real.exp_add,Real.exp_le_exp]
  have e := mul_le_mul_of_nonneg_left (action_price tr t ht U V) (abs_nonneg β)
  rw [← abs_mul] at e
  linarith only [(abs_le.mp e).1]

#print axioms count
#print axioms action_price
#print axioms pay
end ObliqueWilson.Time
