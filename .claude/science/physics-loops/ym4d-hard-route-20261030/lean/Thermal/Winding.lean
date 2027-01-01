import Thermal.Travel

/-! Spatial parallel transport. Following one complete winding changes
a seam into an ordinary centre sign at the starting vertex. -/

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {R : Box}

def walk (x : Vertex R) (i : Fin 3) : ℕ → Vertex R
  | 0 => x
  | t+1 => walk (spatialStep x i) i t

def line (u : Slice R) (x : Vertex R) (i : Fin 3) : ℕ → SU2
  | 0 => 1
  | t+1 => u (x,i) * line u (spatialStep x i) i t

theorem walk_coord (i : Fin 3) (t : ℕ) (y : Vertex R) :
    (walk y i t i).val = ((y i).val + t) % spatialSides R i := by
  let : NeZero (spatialSides R i) := ⟨Nat.ne_of_gt (Fin.pos (y i))⟩
  induction t generalizing y with
  | zero => simp [walk,Nat.mod_eq_of_lt (y i).isLt]
  | succ t ih =>
    have ho : (1 : Fin (spatialSides R i)).val = 1 % spatialSides R i := rfl
    simp only [walk,ih,spatialStep,if_true,finRotate_apply,Fin.val_add,ho,
      Nat.add_mod_mod,Nat.mod_add_mod]
    rw [Nat.add_right_comm, Nat.add_assoc]

theorem walk_loop (x : Vertex R) (i : Fin 3) : walk x i (spatialSides R i) = x := by
  funext j
  by_cases h : j = i
  · subst j
    apply Fin.ext
    rw [walk_coord,Nat.add_mod_right,Nat.mod_eq_of_lt (x i).isLt]
  · suffices ∀ t : ℕ, walk x i t j = x j from this _
    intro t
    induction t generalizing x with
    | zero => rfl
    | succ t ih => simp [walk,ih,spatialStep,h]

theorem line_gauge (v : Slice R) (g : Gauges R) (x : Vertex R) (i : Fin 3) (t : ℕ) :
    line (gaugeAction R (v,g)) x i t = g x * line v x i t * (g (walk x i t))⁻¹ := by
  induction t generalizing x with
  | zero => simp [line,walk]
  | succ t ih =>
    rw [line,ih,line,walk]
    simp [gaugeAction,mul_assoc]

def signAt (b : Bits) (i : Fin 3) : SU2 := if b i then centerMinus else 1

theorem seam_line (u : Slice R) (b : Bits) (x : Vertex R) (i : Fin 3) (t : ℕ)
    (ht : t ≤ spatialSides R i) :
    line (seam R b * u) x i t =
      (if (0 < t ∧ (x i).val = 0) ∨ spatialSides R i < t + (x i).val then signAt b i else 1) *
        line u x i t := by
  induction t generalizing x with
  | zero => simp [line, Nat.not_lt.mpr (x i).isLt.le]
  | succ t ih =>
    have hr {n : ℕ} (a : Fin n) :
        (finRotate n a).val = if a.val+1 < n then a.val+1 else 0 := by
      cases n with
      | zero => exact Fin.elim0 a
      | succ n =>
        by_cases h : a.val < n
        · rw [if_pos (by omega),show a = ⟨a.val,by omega⟩ from rfl,finRotate_of_lt h]
        · have he : a = Fin.last n := Fin.ext (by simp; omega)
          subst a
          simp
    have hx : ((spatialStep x i) i).val = if (x i).val+1 < spatialSides R i then
        (x i).val+1 else 0 := by simp only [spatialStep,if_true,hr]
    rw [line,line,ih _ (by omega),Pi.mul_apply]
    by_cases hz : (x i).val = 0
    · rw [if_neg (by split at hx <;> omega),if_pos (Or.inl ⟨by omega,hz⟩)]
      cases h : b i <;> simp [seam,hz,signAt,h,mul_assoc]
    · have he : seam R b (x,i) = 1 := by simp [seam,hz]
      have hc (a : SU2) : a * signAt b i = signAt b i * a := by
        unfold signAt
        split
        · exact flip_comm _
        · simp
      rw [he,one_mul]
      split_ifs <;> first | solve | simp [← mul_assoc,hc] | split at hx <;> omega

theorem line_loop (u : Slice R) (b : Bits) (x : Vertex R) (i : Fin 3) :
    line (seam R b * u) x i (spatialSides R i) = signAt b i * line u x i (spatialSides R i) := by
  rw [seam_line _ _ _ _ _ le_rfl,if_pos (by have := (x i).isLt; omega)]

#print axioms walk_coord
#print axioms walk_loop
#print axioms line_gauge
#print axioms seam_line
#print axioms line_loop
end
end GapChain.Thermal
