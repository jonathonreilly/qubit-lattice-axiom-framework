import WilsonTimeRecover
import WilsonTimeVanishing

/-!
Move a fixed upper bound on the local observable to the
continuum signal. Match only the original dyadic pairs.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter StressCharge Topology
namespace ObliqueWilson.Time.Regular
open Fold Wave.Band.Transverse ObliqueWilson.Time.Dyadic

variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)
  {A : Axis} {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (sup : supported p A)
  {ι : Type*} (u : ι → Cutoff) (l : Filter ι) [l.NeBot] (w : ι → ℝ)
  (space : ∀ k, ∀ᶠ i in l, room (u i) k) (matchAxis : matched p G u l w)

def quiet (G : GaugeModel) (u : ι → Cutoff) (l : Filter ι) (ε : ℝ) :=
  ∀ᶠ k : ℕ in atTop, ∀ᶠ i in l, 256^k * cost (u i) G k ≤ ε * entry (u i) G 0 0

include ct s cy space matchAxis

theorem interval (k j : ℕ) (kj : k ≤ j) {ε : ℝ} (ep : 0 ≤ ε)
    (h : ∀ n ≥ k, ∀ᶠ i in l, 256^n * cost (u i) G n ≤ ε * entry (u i) G 0 0) :
    256^k * Z p k ≤ 256 * (ε * Z p 0) + (8*256^k) * Z p j := by
  have r : ∀ᶠ i in l, ∀ n ∈ Icc k j, room (u i) (n+5) :=
    (eventually_all_finset _).mpr (fun n _ => space (n+5))
  have a : ∀ᶠ i in l, ∀ n ∈ Ico k j, 256^n * cost (u i) G n ≤ ε * entry (u i) G 0 0 :=
    (eventually_all_finset _).mpr (fun n hn => h n (mem_Ico.mp hn).1)
  apply le_of_tendsto_of_tendsto ((matchAxis k).const_mul ((256:ℝ)^k))
    ((((matchAxis 0).const_mul ε).const_mul 256).add ((matchAxis j).const_mul (8*256^k)))
  filter_upwards [r,a,space 0] with i ready small origin
  have bp := mul_nonneg ep (positive (u i) ct s cy origin origin)
  have b := recover (u i) ct s cy bp kj (fun n l' u' => ready n (mem_Icc.mpr ⟨l',u'⟩))
    (fun n l' u' => small n (mem_Ico.mpr ⟨l',u'⟩))
  simp only [Dyadic.diagonal] at b
  simpa only [mul_add,mul_left_comm (w i ^ 2)] using
    mul_le_mul_of_nonneg_left b (sq_nonneg (w i))

include sup in
theorem pass {ε : ℝ} (ep : 0 ≤ ε) (h : quiet G u l ε) :
    ∀ᶠ k : ℕ in atTop, 256^k * Z p k ≤ 256 * (ε * Z p 0) := by
  obtain ⟨m,mh⟩ := eventually_atTop.1 h
  filter_upwards [eventually_ge_atTop m] with k hk
  have a := ((vanishing p sup).const_mul (8*256^k)).const_add (256 * (ε * Z p 0))
  rw [mul_zero,add_zero] at a
  apply ge_of_tendsto a
  filter_upwards [eventually_ge_atTop k] with j hj
  exact interval ct s cy p u l w space matchAxis k j hj ep
    (fun n hn => mh n (hk.trans hn))

#print axioms interval
#print axioms pass
end ObliqueWilson.Time.Regular
