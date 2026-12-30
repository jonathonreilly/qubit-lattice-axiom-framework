import WilsonSliceInformation
import WilsonLocal

/-!
The four regions for a moving far wall are intervals on the circle.
Include the fixed block around the mark in both larger sets.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Time
open Fold Wave Information

namespace Slab
variable {N : ℕ} (L : Slab N) [NeZero N]

def closed : Region N := ⟨L.depth,tailMask 3⟩
def around : Region N := ⟨L.depth,fun k => decide (k ≤ 3)⟩

theorem in_closed (x : Site N) : L.closed.has x ↔ L.a ≤ (x 2).val ∧ (x 2).val ≤ L.b := by
  simpa only [closed,Region.has,tailMask,decide_eq_true_eq] using L.exterior x

theorem in_around (x : Site N) : L.around.has x ↔ (x 2).val ≤ L.a ∨ L.b ≤ (x 2).val := by
  simp only [around,Region.has,decide_eq_true_eq]
  change L.level _ ≤ 3 ↔ _
  have := L.span
  unfold level
  split_ifs <;> omega

theorem closed_sub {I : Slab N} (h : Within L I) : L.closed.sub I.closed := by
  intro x hx
  obtain ⟨a,b⟩ := (L.in_closed x).mp hx
  exact (I.in_closed x).mpr ⟨h.1.trans a,b.trans h.2⟩
end Slab

namespace Shift
variable {N : ℕ} (w : Shift N)

structure Buffer (w : Shift N) where
  c : ℕ
  start : 3 ≤ c
  room : w.b+c+2 ≤ w.H

namespace Buffer
variable {w} (r : w.Buffer)

def short : Slab N :=
  ⟨w.H+w.a,N-r.c,by have := w.room; omega,
    by have := w.per; have := w.le; have := r.room; omega,by have := w.per; have := r.start; have := r.room; omega⟩

def long : Slab N :=
  ⟨w.H+w.b,N-r.c,by have := w.room; omega,by have := w.per; have := r.room; omega,
    by have := w.per; have := r.start; have := r.room; omega⟩

def bridge : Slab N :=
  ⟨w.b,N-r.c,w.late.1,by have := w.per; have := r.room; omega,
    by have := w.per; have := r.start; have := r.room; omega⟩

theorem within : Within w.last r.bridge :=
  ⟨le_rfl,by simp only [last,cut,bridge]; have := w.per; have := r.room; omega⟩

variable [NeZero N]

def diagram : Diagram N where
  E := w.inner.closed
  D := w.last.closed
  A := r.short.around
  B := r.long.around
  ed := w.inner.closed_sub w.right
  ea x h := (r.short.in_around _).mpr (Or.inl ((w.inner.in_closed _).mp h).2)
  ab x h := by
    rw [Slab.in_around] at h ⊢
    simp only [short,long] at h ⊢
    have := w.le
    omega
  db x h := (r.long.in_around _).mpr (Or.inl ((w.last.in_closed _).mp h).2)
  meet x h e := by
    rw [Slab.in_around] at h
    rw [Slab.in_closed] at e ⊢
    simp only [inner,short,last,cut] at h e ⊢
    have := r.room
    have := w.per
    omega

variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)

omit [SecondCountableTopology G.Carrier] in
theorem source : r.diagram.A.reads (src ct N) := by
  apply mark_keep r.short.depth
  intro k _ h
  rw [Depth.origin] at h
  change decide (k ≤ 3) = true
  simp only [decide_eq_true_eq]
  omega

theorem walls : r.diagram.A.reads (pred ct β r.bridge) := by
  intro U V
  apply predict_layer r.bridge.depth ct β (by decide)
  intro x hx
  have k : r.diagram.A.has x := by
    rw [Slab.wall] at hx
    apply (r.short.in_around _).mpr
    simp only [short,bridge] at hx ⊢
    have := w.room
    omega
  simp [sew,show r.diagram.A.k (r.diagram.A.d.r x) = true from k]

theorem far_le [IsProbabilityMeasure (law G N β)] (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1) :
    w.far ct β ≤ 64 * r.diagram.info ct β := by
  have e := r.diagram.loss_bound ct β _ (r.source ct) (Local.mark_max tr _)
  rw [show (4:ℝ)*4^2 = 64 by norm_num] at e
  exact e

#print axioms diagram
#print axioms walls
#print axioms far_le
end Buffer
end Shift
end ObliqueWilson.Time
