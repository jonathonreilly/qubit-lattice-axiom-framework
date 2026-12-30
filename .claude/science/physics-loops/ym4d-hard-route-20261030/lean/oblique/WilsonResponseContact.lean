import WilsonResponseMark

/-! The part of the stress covariance forced by single plaquettes. -/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ) (d : Step) (p : Face N)
attribute [local instance] countable prob

def contact (x y : Site N) := ∑ p, stencil x p * stencil y p

theorem patch_pair (hn : 2 ≤ N) (x : Site N) (a b c e : Fin 4)
    (ab : a < b) (ce : c < e) :
    ∑ p, patch x a b ab p * patch x c e ce p =
      if a = c ∧ b = e then 1/4 else 0 := by
  rw [sample x a b ab (patch x c e ce)]
  by_cases h : a = c ∧ b = e
  · obtain ⟨rfl,rfl⟩ := h
    have step (y : Site N) (j : Fin 4) : y - Pi.single j 1 ≠ y := by
      intro z
      have t := congrFun z j
      simp [one_ne hn] at t
    have both : x - Pi.single a 1 - Pi.single b 1 ≠ x := by
      intro z
      have t := congrFun z a
      simp [ab.ne,one_ne hn] at t
    have distinct : x - Pi.single a 1 ≠ x - Pi.single b 1 := by
      intro z
      have t := congrFun z a
      simp [ab.ne,one_ne hn] at t
    have last : x - Pi.single a 1 - Pi.single b 1 ≠ x - Pi.single b 1 :=
      fun z => step x a (sub_left_inj.mp z)
    simp only [patch,deltaFace,Subtype.mk.injEq,Prod.mk.injEq,and_true,
      step,(step _ _).symm,both,both.symm,last,last.symm,distinct,distinct.symm,
      ↓reduceIte]
    norm_num
  simp only [patch,deltaFace,Subtype.mk.injEq,Prod.mk.injEq,h,and_false,↓reduceIte]
  norm_num

theorem diag (hn : 2 ≤ N) (x : Site N) : contact x x = 1 := by
  simp only [contact,stencil,add_mul,sub_mul,mul_add,mul_sub,sum_add_distrib,
    sum_sub_distrib,patch_pair hn]
  norm_num [show (3 : Fin 4) ≠ 2 by decide,show (2 : Fin 4) ≠ 3 by decide]

theorem vanish (hn : 2 ≤ N) (D : Depth N) (x : Site N)
    (h : D.r x + 2 < D.r p.val.1 ∨ D.r p.val.1 + 2 < D.r x) :
    stencil x p = 0 := by
  have e : test (law G N 0) (probe 0 (choose 0) p) (stress x) = 0 := by
    apply blind
    intro U V eq
    rw [stress_eval,stress_eval]
    apply local_mark D
    intro y lo hi
    apply eq
    rintro rfl
    omega
  rw [read_stress 0 _ p hn] at e
  have b : 0 < (choose 0).y^2 := by
    have a := (calibrated 0).1
    rw [show scale 0 = 1 by norm_num [scale],one_mul] at a
    exact one_pos.trans_le a
  exact (mul_eq_zero.mp e).resolve_right (by positivity)

theorem separate_contact (hn : 2 ≤ N) (D : Depth N) (x y : Site N)
    (h : D.r x + 4 < D.r y) : contact x y = 0 := by
  apply sum_eq_zero
  intro p _
  by_cases k : D.r x + 2 < D.r p.val.1
  · rw [vanish p hn D x (Or.inl k),zero_mul]
  rw [vanish p hn D y (Or.inr (by omega)),mul_zero]

#print axioms patch_pair
#print axioms diag
#print axioms vanish
#print axioms separate_contact
end ObliqueWilson.Response
