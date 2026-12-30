import WilsonClosed
import WilsonGaugeLayers

/-!
Move the two squares onto a single face of any box of radius r
that fits in the torus. The fourth coordinate is a spectator.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Local.Star.Closed
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N]

def center (N r : ℕ) : Site N := Pi.single 3 (r : ZMod N)

theorem radial {m : ℕ} (fits : 2*m ≤ N) : radius (m : ZMod N) = m := by
  have := NeZero.pos N
  rw [radius,ZMod.val_natCast,Nat.mod_eq_of_lt (by omega),min_eq_left (by omega)]

theorem on_face {r : ℕ} (size : 2 ≤ r) (fits : 2*r ≤ N)
    (a : Fin 4) (ha : a < 2) (m n : ℕ) (hm : m ≤ 2) (hn : n ≤ 2) :
    extent (center N r + (m • tip N a - n • tip N 2)) = r := by
  have a2 : (2:Fin 4) ≠ a := ne_of_gt ha
  have a3 : (3:Fin 4) ≠ a := by omega
  have p : radius (m : ZMod N) ≤ r := (radial (by omega)).le.trans (by omega)
  have q : radius (-(n : ZMod N)) ≤ r := by
    have h := radius_sub (0 : ZMod N) (n : ZMod N)
    rw [zero_sub,radial (by omega),show radius (0:ZMod N) = 0 by simp [radius]] at h
    omega
  apply le_antisymm
  · apply Finset.sup_le_iff.mpr
    intro i _
    by_cases e : i = 3
    · subst i
      simp [center,tip,a3,radial fits]
    by_cases b : i = a
    · subst i
      simpa [center,tip,Ne.symm a2,e] using p
    by_cases h : i = 2
    · subst i
      simpa [center,tip,a2] using q
    simp [center,tip,e,b,h,radius]
  · apply le_trans _ (component _ 3)
    simp [center,tip,a3,radial fits]

theorem from_face {r : ℕ} (size : 2 ≤ r) (fits : 2*r ≤ N)
    (a : Fin 4) (ha : a < 2) {U V : Field G N}
    (same : ∀ i, extent i = r → U i = V i) :
    loop a (move (center N r) U) = loop a (move (center N r) V) := by
  let y := center N r
  have h (x : Site N) (m n : ℕ) (hm : m ≤ 2) (hn : n ≤ 2)
      (e : x = m • tip N a - n • tip N 2) : move y U x = move y V x := by
    apply same
    rw [e]
    exact on_face size fits a ha _ _ hm hn
  have b := h (foot N) 0 2 (by decide) (by decide) (by rw [zero_smul]; unfold foot; abel)
  have c := h (foot N + tip N 2) 0 1 (by decide) (by decide) (by simp [foot])
  have d := h (tip N a) 1 0 (by decide) (by decide) (by simp)
  have e := h (corner N a) 2 2 (by decide) (by decide) (by unfold corner foot; abel)
  have f := h (corner N a + tip N 2) 2 1 (by decide) (by decide) (by unfold corner foot; abel)
  have g := h (foot N + tip N a) 1 2 (by decide) (by decide) (by unfold foot; abel)
  have z := h 0 0 0 (by decide) (by decide) (by simp)
  change loop a (move y U) = loop a (move y V)
  simp only [loop,path,zero_add,b,c,d,e,f,g,z]

theorem supported {r : ℕ} (size : 2 ≤ r) (fits : 2*r ≤ N) :
    Kept (box N) (Wave.Band.layer r) (fun U : Field G N => input (move (center N r) U)) := by
  intro U V
  have same (i : Site N) (hi : extent i = r) :
      sew (box N) (Wave.Band.layer r) U V i = U i := by
    exact if_pos (show Wave.Band.layer r ((Fold.box N).r i) from decide_eq_true hi)
  simp only [input,from_face size fits 0 (by decide) same,from_face size fits 1 (by decide) same]

omit [NeZero N] in
theorem center_fixed (r : ℕ) : mirror (center N r) = center N r := by
  funext i
  fin_cases i <;> simp [mirror,center,axis,Equiv.swap_apply_def]

#print axioms on_face
#print axioms supported
#print axioms center_fixed
end ObliqueWilson.Local.Star.Closed
