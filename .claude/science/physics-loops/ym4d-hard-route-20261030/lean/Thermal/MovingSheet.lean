import Thermal.LineTests
import Thermal.Vacuum

/-! A flip at the seam and a compensating change of temporal gauge
produce the same flip at any chosen coordinate height. -/

namespace GapChain.Thermal
open Wilson
noncomputable section
variable {L : ℕ}

def flag (b : Bits) (s : Fin L) (x : Vertex (cube L)) (i : Fin 3) : ℕ :=
  if b i = true ∧ 0 < (x i).val ∧ (x i).val ≤ s.val then 1 else 0

def compensate (b : Bits) (s : Fin L) : Gauges (cube L) :=
  fun x => centerMinus ^ (∑ i, flag b s x i)

def layerSign (b : Bits) (s : Fin L) (e : Edge (cube L)) :=
  if b e.2 = true ∧ (e.1 e.2).val = s.val then centerMinus else 1

theorem central_power (x : SU2) (k : ℕ) : x * centerMinus^k = centerMinus^k * x :=
  (show Commute x centerMinus from flip_comm x).pow_right _

theorem compensate_sq (b : Bits) (s : Fin L) (x : Vertex (cube L)) :
    compensate b s x * compensate b s x = 1 := by
  have hh : centerMinus * centerMinus = 1 := by
    simpa only [flip_inv] using mul_inv_cancel centerMinus
  unfold compensate
  rw [← sq,← pow_mul,mul_comm,pow_mul,sq,hh,one_pow]

theorem flag_step (b : Bits) (s : Fin L) (x : Vertex (cube L)) (i : Fin 3) :
    centerMinus ^ flag b s x i * seam (cube L) b (x,i) =
      layerSign b s (x,i) * centerMinus ^ flag b s (spatialStep x i) i := by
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
  have he : spatialSides (cube L) i = L := by fin_cases i <;> rfl
  have hx := (x i).isLt.trans_eq he
  have hy : ((spatialStep x i) i).val = if (x i).val+1 < L then
      (x i).val+1 else 0 := by
    simp only [spatialStep,if_true,hr]
    split_ifs <;> omega
  cases hb : b i
  · simp [flag,hb,seam,layerSign]
  simp only [flag,hb,seam,layerSign,true_and,hy]
  split_ifs <;> first | omega | solve | simp

theorem compensate_step (b : Bits) (s : Fin L) (x : Vertex (cube L)) (i : Fin 3) :
    compensate b s x * seam (cube L) b (x,i) =
      layerSign b s (x,i) * compensate b s (spatialStep x i) := by
  let S := (Finset.univ : Finset (Fin 3)).erase i
  have hh : ∑ j ∈ S, flag b s (spatialStep x i) j = ∑ j ∈ S, flag b s x j := by
    refine Finset.sum_congr rfl fun j hj => ?_
    have hn := (Finset.mem_erase.mp hj).1
    simp [flag,spatialStep,hn]
  have hc : layerSign b s (x,i) * centerMinus^(∑ j ∈ S, flag b s x j) =
      centerMinus^(∑ j ∈ S, flag b s x j) * layerSign b s (x,i) := central_power ..
  have hx (y : Vertex (cube L)) : compensate b s y =
      centerMinus^(∑ j ∈ S, flag b s y j) * centerMinus^flag b s y i := by
    rw [← pow_add,Finset.sum_erase_add _ _ (Finset.mem_univ i)]
    rfl
  rw [hx,hx,hh,mul_assoc,flag_step,← mul_assoc,← hc,mul_assoc]

abbrev RowSpace (L : ℕ) := Slice (cube L) × Gauges (cube L)

def moveSheet (b : Bits) (s : Fin L) : RowSpace L := (seam (cube L) b,compensate b s)

theorem move_twice (b : Bits) (s : Fin L) :
    moveSheet b s * moveSheet b s = 1 := by
  apply Prod.ext
  · change seam (cube L) b * seam (cube L) b = 1
    rw [← seam_join]
    funext e
    simp [seam,joinBits]
  · funext x
    exact compensate_sq b s x

theorem move_action (b : Bits) (s : Fin L) (z : RowSpace L) (e : Edge (cube L)) :
    gaugeAction (cube L) (moveSheet b s * z) e =
      layerSign b s e * gaugeAction (cube L) z e := by
  obtain ⟨x,i⟩ := e
  let y := spatialStep x i
  let a := compensate b s
  have hc (v : SU2) : v * a y = a y * v := central_power ..
  change a x * z.2 x * (seam (cube L) b (x,i) * z.1 (x,i)) * (a y * z.2 y)⁻¹ =
    layerSign b s (x,i) * (z.2 x * z.1 (x,i) * (z.2 y)⁻¹)
  rw [← mul_assoc (a x * z.2 x), mul_assoc (a x), seam_comm, ← mul_assoc (a x)]
  have hs : a x * seam (cube L) b (x,i) = layerSign b s (x,i) * a y := compensate_step ..
  rw [hs,mul_inv_rev]
  simp only [mul_assoc]
  rw [← mul_assoc _ _ (a y)⁻¹,← mul_assoc _ _ (a y)⁻¹,← mul_assoc _ _ (a y)⁻¹,
    ← hc,mul_inv_cancel_right]

#print axioms central_power
#print axioms compensate_sq
#print axioms flag_step
#print axioms compensate_step
#print axioms move_twice
#print axioms move_action
end
end GapChain.Thermal
