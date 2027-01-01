import RadiusChannelSelect

/-! Equivalence for the single temporal Wilson clover channel. This does not posit a continuum field theory or identify its full spectrum. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Staple.Radius
open Fold Wave Information Response Shear
open Strip _root_.ObliqueWilson.Time.Staple.Binary
attribute [local instance] Response.countable Response.prob
variable {N : ℕ} [NeZero N] (β : ℝ) {f : Obs G N}

namespace Channel
open Shear.Smear Shear.Probe Shear.Probe.LocalTime Filter Topology
variable (L : Mesh)

open Real

structure Decay (u : ℝ → ℝ) (m : ℝ) : Prop where
  pos : ∀ t : ℝ, 1 < t → 0 < u t
  continuous : ∀ t : ℝ, 1 < t → ContinuousAt u t
  gram : ∀ (d : ℕ) (c s : Fin d → ℝ), (∀ i, 1/2 < s i) →
    ∀ t : ℝ, 0 ≤ t → 0 ≤ form c u s t
  shift : ∀ (d : ℕ) (c s : Fin d → ℝ), (∀ i, 1/2 < s i) →
    ∀ t h : ℝ, 0 ≤ t → 0 ≤ h → exp (h*m) * form c u s (t+h) ≤ form c u s t

theorem decay_scalar {u : ℝ → ℝ} {m : ℝ} (d : Decay u m) (t : ℝ) (ht : 1 < t) :
    exp m * u (t+1) ≤ u t := by
  have a := d.shift 1 (fun _ => 1) (fun _ => t/2) (fun _ => by linarith) 0 1 le_rfl one_pos.le
  simpa only [form,Fin.sum_univ_one,one_mul,zero_add,add_zero,add_halves] using a

theorem criterion :
    two_checks L ↔ ∃ φ, StrictMono φ ∧ ∃ u : ℝ → ℝ, realizes L φ u ∧
      ∃ m, 0 < m ∧ Decay u m := by
  constructor
  · intro test
    obtain ⟨φ,i,⟨u,l⟩,h,m,p,w⟩ := select L test
    have v := (nonzero L i l).mp h
    refine ⟨φ,i,u,l,m,p,?_⟩
    exact ⟨fun _ t => all_live L i l (by norm_num) v t,fun _ a => regular L i l a,
      fun _ c _ a _ t => (quadratic L c a i l t t).1,
      fun _ c _ a _ _ t r => shift_bound L i l p.le (Or.inr w) c a t r⟩
  rintro ⟨φ,i,u,l,m,p,d⟩
  have z := d.pos 2 (by norm_num)
  obtain ⟨δ,h,v⟩ := (nonzero L i l).mpr z
  refine ⟨δ,m/2,h,half_pos p,fun j => ?_⟩
  have k := eventual_pass L i l z (decay_scalar d) (half_lt_self p) (j+1) (by omega)
  refine i.tendsto_atTop.frequently (p:=holds L δ (m/2) j) ?_
  exact (v.and_eventually k).mono (fun _ a => ⟨a.1.1,a.1.2,_,Nat.le_succ j,a.2⟩)

#print axioms decay_scalar
#print axioms criterion
end Channel
end ObliqueWilson.Time.Staple.Radius
