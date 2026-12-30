import WilsonTimeStage

/-!
The update count can depend on both the cutoff and the list.
This theorem does not prove a bound on the left sides of the
finite tests as the number of physical scales increases.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Filter Finset StressCharge
namespace ObliqueWilson.Time.Dyadic
open Fold Wave.Band.Transverse

variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)
  {ι : Type*} (u : ι → Cutoff) (l : Filter ι) (space : ∀ k, ∀ᶠ i in l, room (u i) k)

def passes : Prop := ∃ B : ℝ, 0 < B ∧ ∀ m : ℕ, ∀ᶠ i in l, ∃ n, stage (u i) ct m n B

include s cy space

theorem translate : passes ct u l ↔ uniform G u l (fun c => series c G) := by
  have h (B : ℝ) (b : 0 < B) (m : ℕ) :
      ∀ᶠ i in l, (∃ n, stage (u i) ct m n B) ↔ series (u i) G m < B * entry (u i) G 0 0 := by
    have r : ∀ᶠ i in l, ∀ k ∈ range (m+1), room (u i) k :=
      (eventually_all_finset _).mpr (fun k _ => space k)
    filter_upwards [r] with i ok
    exact exact_stage _ ct s cy (fun k hk => ok k (mem_range.mpr (by omega))) b.le
  constructor
  · rintro ⟨B,b,t⟩
    exact ⟨B,b,fun m => ((h B b m).and (t m)).mono fun _ z => z.1.mp z.2⟩
  · rintro ⟨B,b,t⟩
    exact ⟨B,b,fun m => ((h B b m).and (t m)).mono fun _ z => z.1.mpr z.2⟩

variable {A : Axis} {D : ℕ} (P : Rotation A D) (hd : 6 ≤ D)
  {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
  (w : ι → ℝ) (matchAxis : matched p G u l w)

include P hd curl matchAxis

theorem gap_of_finite [l.NeBot] (h : passes ct u l) : Gap A :=
  gap_of_series P hd p curl u l w matchAxis
    (weaken u l space ct s cy ((translate ct s cy u l space).mp h))

theorem finite_iff [l.NeBot] (sup : supported p A) (live : 0 < Z p 0) :
    Gap A ↔ passes ct u l :=
  ⟨fun gap => (translate ct s cy u l space).mpr
      (uniform_series p sup live u l w matchAxis gap),
    gap_of_finite ct s cy u l space P hd p curl w matchAxis⟩

#print axioms translate
#print axioms gap_of_finite
#print axioms finite_iff
end ObliqueWilson.Time.Dyadic
