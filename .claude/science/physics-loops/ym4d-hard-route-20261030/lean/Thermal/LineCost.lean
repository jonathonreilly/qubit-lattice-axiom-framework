import Thermal.Winding

/-! A winding loop has length L. Each of its L edges is also counted
at L different starting vertices. Both factors enter the loss bound. -/

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box}

theorem loss_product (a b c d : SU2) (t : ℝ) :
    t * loss (a*b) (c*d) ≤ (t+1) * loss b d + t*(t+1) * loss a c := by
  have h := loss_path t (a*b) (a*d) (c*d)
  have hl : loss (a*b) (a*d) = loss b d := by
    rw [loss,loss,mul_inv_rev,← mul_assoc, mul_assoc a b,halfTrace_conjugate]
  have hr : loss (a*d) (c*d) = loss a c := by simp [loss,mul_assoc]
  rwa [hl,hr] at h

theorem vertex_shift (i : Fin 3) (f : Vertex R → ℝ) :
    ∑ x, f (spatialStep x i) = ∑ x, f x := by
  let e : Equiv.Perm (Vertex R) := Equiv.piCongrRight (fun j =>
    if j = i then finRotate (spatialSides R j) else Equiv.refl _)
  have he (x : Vertex R) : spatialStep x i = e x := by
    funext j
    by_cases h : j = i <;> simp [spatialStep,e,h]
  simp_rw [he]
  exact Equiv.sum_comp e f

def lineCost (u v : Slice R) (i : Fin 3) (t : ℕ) : ℝ :=
  ∑ x : Vertex R, loss (line v x i t) (line u x i t)

def edgeCost (u v : Slice R) (i : Fin 3) : ℝ :=
  ∑ x : Vertex R, loss (v (x,i)) (u (x,i))

theorem line_cost (u v : Slice R) (i : Fin 3) (t : ℕ) :
    lineCost u v i t ≤ (t:ℝ)^2 * edgeCost u v i := by
  induction t with
  | zero =>
    have h₁ : halfTrace 1 = 1 := by simpa using align_self 1
    simp [lineCost,line,loss,h₁]
  | succ t ih =>
    by_cases ht : t = 0
    · subst t
      simp [lineCost,line,edgeCost]
    have hp : (0:ℝ) < t := by exact_mod_cast (Nat.pos_of_ne_zero ht)
    have h := Finset.sum_le_sum (s := Finset.univ) fun x _ =>
      loss_product (v (x,i)) (line v (spatialStep x i) i t)
        (u (x,i)) (line u (spatialStep x i) i t) t
    rw [Finset.sum_add_distrib,← Finset.mul_sum,← Finset.mul_sum,← Finset.mul_sum,
      vertex_shift i (fun x => loss (line v x i t) (line u x i t))] at h
    change (t:ℝ) * lineCost u v i (t+1) ≤ ((t:ℝ)+1) * lineCost u v i t +
      (t:ℝ)*(t+1) * edgeCost u v i at h
    apply le_of_mul_le_mul_left _ hp
    rw [Nat.cast_succ]
    linarith only [h,mul_le_mul_of_nonneg_left ih (by positivity : 0 ≤ (t:ℝ)+1)]

theorem all_lines (u v : Slice R) (L : ℕ) :
    ∑ x : Vertex R, ∑ i : Fin 3, loss (line v x i L) (line u x i L) ≤
      (L:ℝ)^2 * temporalAction (u,v) := by
  rw [Finset.sum_comm,temporalAction,Fintype.sum_prod_type,Finset.sum_comm
    (s := (Finset.univ : Finset (Vertex R))),Finset.mul_sum]
  exact Finset.sum_le_sum fun i _ => line_cost u v i L

#print axioms loss_product
#print axioms vertex_shift
#print axioms line_cost
#print axioms all_lines
end
end GapChain.Thermal
