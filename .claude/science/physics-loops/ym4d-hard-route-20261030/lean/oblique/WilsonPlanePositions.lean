import WilsonPlaneVicinity

/-! Interior sites of the chosen seams and the time coordinates
of their neighbours after translation. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Patch
open Fold Wave Split Strip Junction

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)
open Local

def central (s : ℕ) (x : Site N) := ∀ i, 2 ≤ (x i).val ∧ (x i).val < s

theorem move_time {x u : Site N} (a : 2 ≤ (x 2).val) (b : (x 2).val+1 < N)
    (h : u ∈ nbr (Time.point 5)) (big : 6 < N) :
    4 ≤ (u 2).val ∧ (u 2).val ≤ 6 ∧
    ((x-Time.point 5+u : Site N) 2).val + 5 = (x 2).val + (u 2).val := by
  have pv : ((Time.point 5 : Site N) 2).val = 5 := by
    simp only [Time.point,Pi.single_eq_same,ZMod.val_natCast_of_lt (by omega : 5 < N)]
  have v := neighbour h 2 (by omega) (by omega)
  let i := (x 2).val+(u 2).val-5
  have hi : i+5 = (x 2).val+(u 2).val := by unfold i; omega
  have e : (x-Time.point 5+u : Site N) 2 = (i:ZMod N) := by
    apply add_right_cancel (b:=Time.point (N:=N) 5 2)
    rw [Pi.add_apply,Pi.sub_apply,show (i:ZMod N) + Time.point (N:=N) 5 2 =
      ((i+5 : ℕ):ZMod N) by simp [Time.point],hi,Nat.cast_add,ZMod.natCast_zmod_val,
        ZMod.natCast_zmod_val]
    abel
  rw [e,ZMod.val_natCast_of_lt (by omega : i < N)]
  omega

theorem moved_inside {x u : Site N} {s : ℕ} (a : central s x)
    (fit : s < N) (h : u ∈ nbr (Time.point 5)) : cube s (x-Time.point 5+u) := by
  have b := translate_nbr (x-Time.point 5) h
  rw [sub_add_cancel] at b
  intro i
  have := a i
  have := neighbour b i (by omega) (by omega)
  omega

theorem place {s j : ℕ} {x : Site N} (fit : s < N) (big : 6 < N)
    (c : central s x) (hj : 1 ≤ j) (t : (x 2).val = time j)
    (L : Slab N) (l : L.a = 5) {y : Site N} (h : y ∈ nbr (Time.point 5)) :
    let z := x-Time.point 5+y
    (side false (L.depth.r y) → (seam N s j).D.has z ∧ (seam N s (j-1)).A.has z) ∧
    (side true (L.depth.r y) → (seam N s j).A.has z ∧ (seam N s (j+1)).D.has z) := by
  have := c 2
  obtain ⟨a,b,e⟩ := move_time (x:=x) (by omega) (by omega) h big
  have inside := moved_inside c fit h
  have := L.span
  dsimp only
  rw [Information.lower,upper,left_at,right_at,right_at,left_at]
  unfold time at *
  exact ⟨fun _ => ⟨fun _ => by omega,inside,by omega⟩,
    fun _ => ⟨⟨inside,by omega⟩,fun _ => by omega⟩⟩

#print axioms move_time
#print axioms place
end ObliqueWilson.Time.Information.Patch
