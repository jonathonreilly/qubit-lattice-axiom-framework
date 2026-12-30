import WilsonFrame

/-!
Mixed rotations in the common frame of two outgoing SU(2) links.
The product of the two tangent directions can read any of the
four real coordinates, including the scalar one.
-/
noncomputable section
open YangMills.Wilson Matrix Finset
namespace ObliqueWilson.Response
open Overlap.Two

abbrev G := selectedGauge
abbrev τ : SU → ℝ := G.normalizedRealTrace

structure Step where
  x : ℝ
  y : ℝ
  unit : x^2+y^2 = 1
  pos : 0 ≤ x
  hi : x ≤ 1

variable (d : Step)
def spin (i : Fin 3) (s : Bool) : SU :=
  let u := if s then d.y else -d.y
  ![make (d.x + u * Complex.I) 0 (by cases s <;> simpa [u,Complex.mul_re,Complex.mul_im] using d.unit),
    make d.x u (by cases s <;> simpa [u] using d.unit),
    make d.x (u * Complex.I) (by cases s <;> simpa [u,Complex.mul_re,Complex.mul_im] using d.unit)] i

theorem inverse (i : Fin 3) (s : Bool) : (spin d i s)⁻¹ = spin d i (!s) := by
  apply Subtype.ext
  change (spin d i s).valᴴ = _
  ext a b
  fin_cases i <;> fin_cases a <;> fin_cases b <;> cases s <;>
    simp [spin,make,Complex.conj_ofReal,Complex.conj_I]

theorem linear (i : Fin 3) (s : Bool) (t : SU) :
    τ (spin d i s * t) =
    d.x * τ t + (if s then d.y else -d.y) * coord t i.succ := by
  unfold τ G
  rw [reTrace,reTrace]
  change (((spin d i s).val * t.val) 0 0).re = _
  fin_cases i <;>
    simp [spin,make,Matrix.mul_apply,Fin.sum_univ_two,coord,Complex.mul_re,Complex.mul_im]
  all_goals ring

#print axioms inverse
#print axioms linear

def fst (j : Fin 4) : Fin 3 := ![0,1,2,0] j
def snd (j : Fin 4) : Fin 3 := ![0,2,0,1] j

theorem other (j : Fin 4) (s : Bool) (t : SU) :
    coord (spin d (fst j) s * t) (snd j).succ =
      d.x * coord t (snd j).succ - (if s then d.y else -d.y) * coord t j := by
  fin_cases j <;>
    simp [fst,snd,coord,spin,make,Matrix.mul_apply,Fin.sum_univ_two,
      Complex.mul_re,Complex.mul_im] <;> ring

theorem norm (t : SU) : ∑ j, coord t j ^ 2 = 1 := by
  simpa [Fin.sum_univ_four,coord] using unit t

theorem bound (t : SU) (j : Fin 4) : |coord t j| ≤ 1 := by
  have h := (single_le_sum (f := fun j => coord t j ^ 2)
    (fun _ _ => sq_nonneg _) (mem_univ j)).trans_eq (norm t)
  rw [abs_le]
  constructor <;> nlinarith only [h]

def both (j : Fin 4) (s u : Bool) (t : SU) :=
  τ ((spin d (snd j) u)⁻¹ * (spin d (fst j) s * t))

theorem mixed (j : Fin 4) (t : SU) :
    both d j true true t - both d j true false t -
      (both d j false true t - both d j false false t) = 4*d.y^2 * coord t j := by
  simp only [both,inverse,linear,other,Bool.not_true,Bool.not_false,Bool.false_eq_true,↓reduceIte]
  ring


theorem single_cost (i : Fin 3) (s : Bool) (t : SU) :
    |2*τ t - τ (spin d i s * t) - τ (spin d i (!s) * t)| ≤ 2*(1-d.x) := by
  have h := abs_le.mp (su_bound 2 (by decide) t)
  change -1 ≤ τ t ∧ τ t ≤ 1 at h
  rw [linear,linear,abs_le]
  cases s <;> simp only [Bool.not_true,Bool.not_false,Bool.false_eq_true,↓reduceIte] <;>
    constructor <;> nlinarith only [d.hi,h.1,h.2]

theorem both_cost (j : Fin 4) (s u : Bool) (t : SU) :
    |2*τ t - both d j s u t - both d j (!s) (!u) t| ≤ 8*(1-d.x) := by
  have h := abs_le.mp (su_bound 2 (by decide) t)
  change -1 ≤ τ t ∧ τ t ≤ 1 at h
  have k := abs_le.mp (bound t j)
  have u1 := mul_le_mul_of_nonneg_left h.1 (sq_nonneg d.y)
  have u2 := mul_le_mul_of_nonneg_left h.2 (sq_nonneg d.y)
  have u3 := mul_le_mul_of_nonneg_left k.1 (sq_nonneg d.y)
  have u4 := mul_le_mul_of_nonneg_left k.2 (sq_nonneg d.y)
  have e := congrArg (· * τ t) d.unit
  have r : d.y^2 ≤ 2*(1-d.x) := by nlinarith [d.unit]
  rw [abs_le]
  cases s <;> cases u <;>
    simp only [both,inverse,linear,other,Bool.not_true,Bool.not_false,Bool.false_eq_true,↓reduceIte] <;>
    constructor <;> linarith only [u1,u2,u3,u4,e,r]

#print axioms single_cost
#print axioms both_cost

#print axioms norm
#print axioms mixed
end ObliqueWilson.Response
