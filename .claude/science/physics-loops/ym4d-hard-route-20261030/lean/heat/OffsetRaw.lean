import OffsetCurl
import OffsetTest

/-!
One bare finite sum per endpoint, with possible cancellation across
different distances. The physical Wilson inequality is an open input.
-/
noncomputable section
open MeasureTheory Real FaceRay Finset Filter Topology StressCharge
namespace Offset

variable {α ι : Type*} [MeasurableSpace α] {p : Data α}
  {l : Filter ι} {f g : ℕ → ι → ℝ}

def Common (p : Data α) (l : Filter ι) (f g : ℕ → ι → ℝ) :=
  ∃ w : ι → ℝ, ∀ n : ℕ, 2 < n →
    Tendsto (fun i => w i ^ 2 * f n i) l (𝓝 (corr p unit 1 n)) ∧
    Tendsto (fun i => w i ^ 2 * g n i) l (𝓝 (corr p unit 2 n))

def raw (f g : ℕ → ι → ℝ) (n : ℕ) (i : ι) :=
  ∑ j ∈ Ico 7 (n+1), ((j:ℝ)+16)^7 *
    ((j:ℝ)^2*(g j i - f j i) + critical*f j i)

/-- At each selected endpoint compare against any one fixed pair.
The comparison is homogeneous even if its expectation is very small. -/
def Pass (l : Filter ι) (f g : ℕ → ι → ℝ) :=
  ∃ (k : ℕ) (C : ℝ), 2 < k ∧
    ∃ᶠ n in atTop, ∃ᶠ i in l, 0 ≤ raw f g n i + C*f k i

theorem lift_sum (matchPair : Common p l f g) (test : Pass l f g) :
    ∃ B : ℝ, ∃ᶠ n in atTop, B ≤ total p unit n := by
  obtain ⟨w,hw⟩ := matchPair
  obtain ⟨k,C,hk,test⟩ := test
  refine ⟨-C*corr p unit 1 k,test.mono ?_⟩
  intro n hits
  have one (j : ℕ) (hj : j ∈ Ico 7 (n+1)) :
      Tendsto (fun i => ((j:ℝ)+16)^7 *
        ((j:ℝ)^2*(w i^2*g j i - w i^2*f j i) + critical*(w i^2*f j i))) l
        (𝓝 (((j:ℝ)+16)^7 * score p unit j)) := by
    have j7 := (mem_Ico.mp hj).1
    obtain ⟨a,b⟩ := hw j (by omega)
    exact (((b.sub a).const_mul _).add (a.const_mul _)).const_mul _
  have lim : Tendsto (fun i => w i ^ 2 * (raw f g n i + C*f k i)) l
      (𝓝 (total p unit n + C*corr p unit 1 k)) := by
    apply ((tendsto_finsetSum _ one).add ((hw k hk).1.const_mul C)).congr'
    filter_upwards with i
    rw [raw,mul_add,mul_sum,mul_left_comm _ C]
    congr 1
    exact sum_congr rfl fun j _ => by ring
  by_contra! bad
  have z : total p unit n + C*corr p unit 1 k < 0 := by linarith
  exact hits ((lim.eventually (gt_mem_nhds z)).mono fun i hi pass =>
    (not_lt.mpr (mul_nonneg (sq_nonneg _) pass)) hi)

theorem gap_of_sum (ch : Channels p) (matchPair : Common p l f g) (test : Pass l f g)
    {A : Axis} {D : ℕ} (charge : Rotation A D) (enough : 20 ≤ D)
    (curl : ∀ t, 0 < t → A.signal t = (p.u t).H) : Gap A := by
  obtain ⟨_,good⟩ := lift_sum matchPair test
  exact full_gap p ch good charge enough curl

/-- The phase average needs no uniform bound on the charge constants.
Assume the curl heat in the common shell law is decreasing and that its
dyadic readings are the phase averages appearing in the charge test. -/
theorem phases_of_sum (ch : Channels p) (matchPair : Common p l f g) (test : Pass l f g)
    (q : ℝ → ℝ) (pos : ∀ t, 0 < t → 0 ≤ q t)
    (mono : ∀ x y, 0 < x → x ≤ y → q y ≤ q x)
    (curl : ∀ t, 0 < t → (p.u t).H = t^2*q t)
    {Ω : Type*} [MeasurableSpace Ω] (ν : Measure Ω) [IsProbabilityMeasure ν]
    (phase : Ω → Axis)
    (meas : ∀ i, Measurable (fun w => StressCharge.reading (phase w) i))
    (int : ∀ i, Integrable (fun w => StressCharge.reading (phase w) i) ν)
    (charges : ∀ᵐ w ∂ν, ∃ D : ℕ, 40 ≤ D ∧ Nonempty (Rotation (phase w) D))
    (ident : ∀ j, StressCharge.mean ν phase j = R j ^ 8 * (p.u (R j)).H) :
    ∀ᵐ w ∂ν, Gap (phase w) := by
  obtain ⟨_,good⟩ := lift_sum matchPair test
  exact mixture ν phase 2 meas int charges
    (late p (summable p ch unit_pos good) q pos mono curl _ ident)

#print axioms lift_sum
#print axioms gap_of_sum
#print axioms phases_of_sum
end Offset
