import WilsonScreenDecay
import WilsonGaugeProduct

/-!
A sufficient condition on the accumulated finite responses. The
cutoff sequence, continuum test and size of responses are inputs.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Response.Screen
open Overlap.Two Fold Wave

variable {N : ℕ} [NeZero N] (β : ℝ)
attribute [local instance] countable prob
open StressCharge Filter Wave.Band Wave.Band.Transverse

def measured (c : Cutoff) (k : ℕ) (s : ℝ) : Prop :=
  let d := Fold.box (periodN c)
  ∃ D : ℕ → Finset (Face (periodN c)),
    (∀ t ∈ Ico (shell c k) (shell c (k+1)), onLayer d t (D t)) ∧
    s ≤ totalLoss c.beta d D (shell c k) (shell c (k+1))

theorem annulus {c : Cutoff} {k : ℕ} {s : ℝ} (h : measured c k s) :
    power c G (k+1) ≤ Real.exp (-s) * power c G k := by
  obtain ⟨D,ok,le⟩ := h
  have hn : 2 ≤ periodN c := by
    change 2 ≤ 2*c.L^(c.m+c.K)
    have : 0 < c.L^(c.m+c.K) := pow_pos (NeZero.pos _) _
    omega
  apply (decay c.beta (Fold.box _) D hn ((growing c) (Nat.lt_succ_self k)).le ok).trans
  exact mul_le_mul_of_nonneg_right (Real.exp_le_exp.mpr (neg_le_neg le))
    (Band.power_nn c G k)

variable {A : Axis} {n : ℕ} (P : Rotation A n) (hd : 6 ≤ n)
  {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
  {ι : Type*} (u : ι → Cutoff) (l : Filter ι)
  (w : ι → ℝ) (space : ∀ k, ∀ᶠ i in l, room (u i) k) (matchAxis : matched p G u l w)

include P hd curl space matchAxis in
theorem gap_of_responses (j : ℕ)
    (h : ∃ᶠ m : ℕ in atTop, ∃ᶠ i in l, ∃ s : ℕ → ℝ,
      (∀ k < m, measured (u i) (j+k) (s k)) ∧
      Transverse.factor (j+8) * (Transverse.penalty (fun k => Real.exp (-s k)) m *
        (w i^2 * power (u i) G j)) ≤ floorW P) : Gap A := by
  by_contra low
  obtain ⟨m,f,b⟩ := (h.and_eventually
    (product_floor P hd p curl ct u l w space matchAxis low j)).exists
  obtain ⟨i,⟨s,a,e⟩,t⟩ := (f.and_eventually b).exists
  exact not_lt.mpr e (t (fun k => Real.exp (-s k)) fun k hk => annulus (a k hk))

#print axioms annulus
#print axioms gap_of_responses
end ObliqueWilson.Response.Screen
