import WilsonSliceDescent

/-!
Track the planes a sequence of sweeps can reach. A plane counts
only if a sweep touches it after the preceding plane was reached.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Time.Shift
open Fold Wave Response Response.Screen Overlap.Two
attribute [local instance] Response.countable Response.prob

variable {N : ℕ} [NeZero N] (w : Shift N)

omit [NeZero N] in
theorem one_step (d : Depth N) (x y : Site N) (h : y ∈ Local.nbr x) :
    d.r y ≤ d.r x + 1 := by
  obtain ⟨z,hz,hy⟩ := mem_biUnion.mp h
  rcases mem_insert.mp hz with rfl|hz
  · exact Local.dst_depth d _ _ hy
  obtain ⟨i,_,rfl⟩ := mem_image.mp hz
  rcases mem_insert.mp hy with rfl|hy
  · exact Local.src_depth d _ _ (Local.step_src x i)
  obtain ⟨j,_,rfl⟩ := mem_image.mp hy
  have a := d.face (x - Pi.single i 1) j i
  rwa [sub_add_cancel] at a

def limited (m : ℕ) (f : Obs G N) :=
  ∀ U V, (∀ x, w.first.depth.r x ≤ 3+m → U x = V x) → f U = f V

namespace Sweep
variable {w} (j : Sweep w)

def touches (m : ℕ) := ∃ p ∈ j.D, (p.val.1 2).val = w.a+m

open scoped Classical in
def advance (m : ℕ) := if j.touches m then m+1 else m

theorem step (m : ℕ) : m ≤ j.advance m ∧ j.advance m ≤ m+1 := by
  unfold advance
  split <;> omega

theorem before_end {p : Face N} (hp : p ∈ j.D) {m : ℕ} (h : w.a+m ≤ w.b)
    (active : w.first.depth.r p.val.1 ≤ 3+m) :
    w.first.depth.r p.val.1 < 3+j.advance m ∧
      ((p.val.1 2).val < w.a+j.advance m ∨ w.H+w.a < (p.val.1 2).val) := by
  have a : ¬3 ≤ w.inner.depth.r p.val.1 := not_le.mpr (j.away p hp)
  rw [Slab.exterior] at a
  change w.first.level _ ≤ _ at active
  change w.first.level _ < _ ∧ _
  have := w.room
  have k : (p.val.1 2).val = w.a+m → j.touches m := fun e => ⟨p,hp,e⟩
  simp only [inner] at a
  have e (t : ℕ) : w.first.level t = if t < w.a then 3 - (w.a-t)
      else if w.H+w.a < t then 3 - (t-(w.H+w.a))
      else 3 + min (t-w.a) (w.H+w.a-t) := rfl
  rw [e] at active ⊢
  by_cases l : (p.val.1 2).val < w.a
  · rw [if_pos l]
    omega
  rw [if_neg l] at active ⊢
  by_cases r : w.H+w.a < (p.val.1 2).val
  · rw [if_pos r]
    omega
  rw [if_neg r] at active ⊢
  unfold advance
  split
  · omega
  · next u => have := mt k u; omega

theorem fits {m : ℕ} (h : w.a+m ≤ w.b) : w.a+j.advance m ≤ w.b := by
  unfold advance
  split
  · next e =>
    obtain ⟨p,hp,k⟩ := e
    have a : ¬3 ≤ w.inner.depth.r p.val.1 := not_le.mpr (j.away p hp)
    rw [Slab.exterior,k] at a
    simp only [inner] at a
    have := w.room
    omega
  · exact h

end Sweep

variable (j : ℕ → Sweep w)

def reached : ℕ → ℕ
  | 0 => 0
  | n+1 => (j n).advance (reached n)

theorem bounds (n : ℕ) : w.reached j n ≤ n ∧ w.a + w.reached j n ≤ w.b := by
  induction n with
  | zero => exact ⟨le_rfl,w.le⟩
  | succ n ih =>
    rw [reached]
    exact ⟨((j n).step _).2.trans (Nat.succ_le_succ ih.1),(j n).fits ih.2⟩

#print axioms one_step
#print axioms Sweep.before_end
#print axioms bounds
end ObliqueWilson.Time.Shift
