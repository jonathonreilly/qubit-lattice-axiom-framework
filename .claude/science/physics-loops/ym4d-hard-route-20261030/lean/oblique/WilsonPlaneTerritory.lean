import WilsonPlaneResample

/-! Spatially limited cuts, two lattice steps apart. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Patch
open Fold Wave Split Strip Junction

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)
variable (s j : ℕ)

open scoped Classical in
def mask (P : Site N → Prop) (h : ∀ x, P (mirror x) ↔ P x) : Region N where
  d :=
    { r := fun x => if P x ↔ P 0 then 0 else 1
      stable := fun x => by simp only [h]
      origin := by simp
      near := by intros; split_ifs <;> omega
      face := by intros; split_ifs <;> omega }
  k i := decide ((i = 0) ↔ P 0)

omit [NeZero N] in
theorem in_mask (P : Site N → Prop) (h : ∀ x, P (mirror x) ↔ P x) (x : Site N) :
    (mask P h).has x ↔ P x := by
  simp only [mask,Region.has,decide_eq_true_eq]
  split_ifs <;> simp_all
  tauto

def cube (x : Site N) := ∀ a, 1 ≤ (x a).val ∧ (x a).val ≤ s
def time (j : ℕ) := 2*j + 2

omit [NeZero N] in
theorem swap_cube (x : Site N) : cube s (mirror x) ↔ cube s x :=
  ⟨fun h a => by simpa only [mirror,Fold.twice] using h (axis a),fun h a => h (axis a)⟩

def seam (N s j : ℕ) [NeZero N] : Diagram N where
  E := mask (fun x => cube s x ∧ (x 2).val = time j) (fun x => by rw [swap_cube]; rfl)
  D := mask (fun x => cube s x → (x 2).val ≤ time j) (fun x => by rw [swap_cube]; rfl)
  A := mask (fun x => cube s x ∧ time j ≤ (x 2).val) (fun x => by rw [swap_cube]; rfl)
  B := block N 0 N
  ed x h := by rw [in_mask] at h ⊢; omega
  ea x h := by rw [in_mask] at h ⊢; exact ⟨h.1,h.2.ge⟩
  ab x _ := entire x
  db x _ := entire x
  meet x h k := by rw [in_mask] at h k ⊢; exact ⟨h.1,le_antisymm (k h.1) h.2⟩

theorem left_at (x : Site N) :
    (seam N s j).D.has x ↔ (cube s x → (x 2).val ≤ time j) := by simp only [seam,in_mask]

theorem right_at (x : Site N) :
    (seam N s j).A.has x ↔ cube s x ∧ time j ≤ (x 2).val := by simp only [seam,in_mask]

theorem middle_at (x : Site N) :
    (seam N s j).E.has x ↔ cube s x ∧ (x 2).val = time j := by simp only [seam,in_mask]

theorem past {i j : ℕ} (le : i ≤ j) : (seam N s i).D.sub (seam N s j).D := by
  intro x h
  rw [left_at] at h ⊢
  exact fun a => (h a).trans (by unfold time; omega)

theorem future {i j : ℕ} (le : i ≤ j) : (seam N s j).A.sub (seam N s i).A := by
  intro x h
  rw [right_at] at h ⊢
  exact ⟨h.1,le_trans (by unfold time; omega) h.2⟩

#print axioms left_at
#print axioms past
#print axioms future
end ObliqueWilson.Time.Information.Patch
