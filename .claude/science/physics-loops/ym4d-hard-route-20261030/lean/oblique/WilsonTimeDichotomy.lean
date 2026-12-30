import WilsonTimeTail
import WilsonTimeGap

/-!
Under the stated continuum and matching assumptions, sublinear
growth along arbitrarily late lists cannot be intermediate between
boundedness and linear growth. The reference is a bare pair on
the very same lattice. The large-cutoff threshold may vary with m.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Filter Finset StressCharge
namespace ObliqueWilson.Time.Dyadic
open Fold Wave.Band.Transverse

variable {A : Axis} {D : ℕ} (P : Rotation A D) (hd : 6 ≤ D)
  {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
  (sup : supported p A) (live : 0 < Z p 0)
  {G : GaugeModel} {ι : Type*} (u : ι → Cutoff) (l : Filter ι) (w : ι → ℝ)
  (space : ∀ k, ∀ᶠ i in l, room (u i) k) (matchAxis : matched p G u l w)

def uniform (G : GaugeModel) (u : ι → Cutoff) (l : Filter ι) (F : Cutoff → ℕ → ℝ) :=
  ∃ B : ℝ, 0 < B ∧ ∀ m : ℕ, ∀ᶠ i in l, F (u i) m < B*entry (u i) G 0 0

include sup live matchAxis in
theorem uniform_series (gap : Gap A) : uniform G u l (fun c => series c G) := by
  obtain ⟨B,b,h⟩ := bounded p A sup gap
  let r := B/Z p 0
  refine ⟨r,div_pos b live,fun m => ?_⟩
  have a : cumulative p m < r * Z p 0 := by
    unfold r
    rw [div_mul_cancel₀ _ live.ne']
    exact h m
  have v := (converge p u l w matchAxis m).eventually_lt ((matchAxis 0).const_mul r) a
  filter_upwards [v] with i t
  rw [diagonal]
  apply lt_of_mul_lt_mul_left _ (sq_nonneg (w i))
  rwa [mul_left_comm (w i ^ 2)]

variable [SecondCountableTopology G.Carrier] (ct : Continuous G.normalizedRealTrace)
  (s : SymmTrace G) (cy : Cyclic G)
include ct s cy space

include sup live matchAxis in
theorem uniform_packet (gap : Gap A) : uniform G u l (fun c => total c ct) := by
  obtain ⟨B,b,h⟩ := uniform_series p sup live u l w matchAxis gap
  have p' : (0:ℝ) < 1+512/15 := by norm_num
  refine ⟨(1+512/15)*B,mul_pos p' b,fun m => ?_⟩
  have ok : ∀ᶠ i in l, ∀ k ∈ range m, room (u i) k :=
    (eventually_all_finset _).mpr (fun k _ => space k)
  filter_upwards [ok,h m] with i r a
  rw [mul_assoc]
  exact (equivalence (u i) ct s cy (fun k hk => r k (mem_range.mpr hk))).2.trans_lt
    (mul_lt_mul_of_pos_left a p')

theorem weaken [l.NeBot] {F : Cutoff → ℕ → ℝ} (h : uniform G u l F) : sublinear G u l F := by
  obtain ⟨B,_,v⟩ := h
  intro ε ep
  obtain ⟨n,hn⟩ := exists_nat_gt (B/ε)
  apply Eventually.frequently
  filter_upwards [eventually_ge_atTop n] with m large
  have e : B ≤ ε*m := (div_le_iff₀' ep).mp (hn.le.trans (by exact_mod_cast large))
  apply Eventually.frequently
  filter_upwards [v m,space 0] with i t ok
  exact t.le.trans (mul_le_mul_of_nonneg_right e (positive (u i) ct s cy ok ok))

include P hd curl sup live matchAxis in
theorem dichotomy [l.NeBot] :
    (Gap A ↔ uniform G u l (fun c => total c ct)) ∧
    (Gap A ↔ sublinear G u l (fun c => total c ct)) := by
  have a := uniform_packet p sup live u l w space matchAxis ct s cy
  have b := weaken u l space ct s cy (F := fun c => total c ct)
  have c := gap_of_packet ct s cy P hd p curl u l w space matchAxis
  exact ⟨⟨a,c ∘ b⟩,⟨b ∘ a,c⟩⟩

#print axioms uniform_series
#print axioms uniform_packet
#print axioms weaken
#print axioms dichotomy
end ObliqueWilson.Time.Dyadic
