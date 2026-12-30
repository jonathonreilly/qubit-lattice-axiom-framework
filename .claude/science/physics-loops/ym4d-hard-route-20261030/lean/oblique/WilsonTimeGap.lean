import WilsonTimeGrowth
import WilsonTimePacket

/-!
A test in bare reference units. The physical length of a list is
chosen first. No uniform convergence in its length is assumed.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Filter Topology Finset StressCharge
namespace ObliqueWilson.Time.Dyadic
open Fold Wave.Band.Transverse

variable {G : GaugeModel}
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)
  {A : Axis} {D : ℕ} (P : Rotation A D) (hd : 6 ≤ D)
  {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
  {ι : Type*} (u : ι → Cutoff) (l : Filter ι) (w : ι → ℝ)
  (space : ∀ k, ∀ᶠ i in l, room (u i) k) (matchAxis : matched p G u l w)

include matchAxis in
theorem converge (m : ℕ) :
    Tendsto (fun i => w i ^ 2 * series (u i) G m) l (𝓝 (cumulative p m)) := by
  apply (tendsto_finsetSum (range m) (fun k _ => (matchAxis k).const_mul ((256:ℝ)^k))).congr'
  filter_upwards with i
  simp only [series,diag,diagonal,mul_sum,mul_left_comm (w i ^ 2)]

include P hd curl matchAxis
theorem obstruction (low : ¬Gap A) :
    ∃ ε : ℝ, 0 < ε ∧ ∀ᶠ m : ℕ in atTop, ∀ᶠ i in l,
      ε*m*entry (u i) G 0 0 < series (u i) G m := by
  let B := Z p 0 + 1
  have bp : 0 < B := add_pos_of_nonneg_of_pos (Z_nn p _) one_pos
  let ε := floorW P / (factor 8 * B)
  have ep : 0 < ε := div_pos (floor_pos P) (mul_pos (factor_pos _) bp)
  have eq : ε * (factor 8 * B) = floorW P :=
    div_mul_cancel₀ _ (mul_pos (factor_pos _) bp).ne'
  refine ⟨ε,ep,?_⟩
  filter_upwards [growth P hd p curl low] with m h
  have ref : Z p 0 < B := lt_add_one _
  have a := ((converge p u l w matchAxis m).const_mul (factor 8)).eventually (lt_mem_nhds h)
  filter_upwards [a,(matchAxis 0).eventually (gt_mem_nhds ref)] with i hi small
  rw [diagonal]
  by_contra! bad
  have z := mul_le_mul_of_nonneg_left bad (sq_nonneg (w i))
  rw [mul_left_comm] at z
  have b := z.trans (mul_le_mul_of_nonneg_left (le_of_lt small)
    (by positivity : (0:ℝ) ≤ ε*m))
  apply (not_le_of_gt hi)
  exact (mul_le_mul_of_nonneg_left b (factor_pos _).le).trans_eq (by rw [← eq]; ring)

def sublinear (G : GaugeModel) (u : ι → Cutoff) (l : Filter ι) (F : Cutoff → ℕ → ℝ) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ᶠ m : ℕ in atTop, ∃ᶠ i in l,
    F (u i) m ≤ ε*m*entry (u i) G 0 0

theorem gap_of_series (h : sublinear G u l (fun c => series c G)) : Gap A := by
  by_contra low
  obtain ⟨ε,ep,r⟩ := obstruction P hd p curl u l w matchAxis low
  obtain ⟨m,a,b⟩ := ((h ε ep).and_eventually r).exists
  obtain ⟨i,x,y⟩ := (a.and_eventually b).exists
  exact not_lt.mpr x y

variable [SecondCountableTopology G.Carrier]
include space ct s cy
theorem gap_of_packet (h : sublinear G u l (fun c => total c ct)) : Gap A := by
  apply gap_of_series P hd p curl u l w matchAxis
  intro ε ep
  refine (h ε ep).mono fun m hm => ?_
  have r : ∀ᶠ i in l, ∀ k ∈ range m, room (u i) k :=
    (eventually_all_finset _).mpr (fun k _ => space k)
  exact (hm.and_eventually r).mono fun i z =>
    (equivalence (u i) ct s cy (fun k hk => z.2 k (mem_range.mpr hk))).1.trans z.1

#print axioms converge
#print axioms obstruction
#print axioms gap_of_series
#print axioms gap_of_packet
end ObliqueWilson.Time.Dyadic
