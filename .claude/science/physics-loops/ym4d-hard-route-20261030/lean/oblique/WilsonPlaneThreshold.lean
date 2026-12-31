import WilsonPlaneEarlier

/-! A single list length m and delay r suffice. Only the
dyadic pairs up to m enter the matching argument. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset Filter
namespace ObliqueWilson.Time.Curvature
open Fold Wave ObliqueWilson.Time.Dyadic
open StressCharge Wave.Band.Transverse

variable {A : Axis} {d : ℕ} (P : Rotation A d) (hd : 6 ≤ d)
variable {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)
  {ι : Type*} (u : ι → Cutoff) (l : Filter ι) (w : ι → ℝ)
  (matchAxis : matched p G u l w)

include s cy hd curl in
theorem energy_floor {m r : ℕ} (hm : 3 ≤ m)
    (align : ∀ k ≤ m, Tendsto (fun i => scaledPair G (u i) (w i) k) l (nhds (Z p k)))
    (test : ∃ᶠ i in l, listTest P ct (u i) (w i) m r) :
    ∀ e ∈ A.energy, 0 < e → 1/(4*R (8+m+r)) ≤ e := by
  have b : earlier P m r (Z p) := by
    obtain ⟨i,v⟩ := test.exists
    refine ⟨v.2.1.1,fun k hk => ?_⟩
    by_contra! lt
    have a := (align k hk.le).const_mul (factor 8 * 1024^k)
    obtain ⟨j,x,y⟩ := (test.and_eventually (a.eventually (lt_mem_nhds lt))).exists
    exact (not_lt_of_ge (x.2.1.2 k hk)) y
  apply window P hd _ _ (history P hd p curl b)
  have recent : 1024^r * (factor 8 * (256^m * Z p m)) ≤ 128 * floorW P := by
    by_contra! lt
    have a := (((align m le_rfl).const_mul ((256:ℝ)^m)).const_mul
      (factor 8)).const_mul ((1024:ℝ)^r)
    obtain ⟨i,⟨fit,_,h⟩,y⟩ := (test.and_eventually (a.eventually (lt_mem_nhds lt))).exists
    have lo := (two_sides (u i) ct s cy hm fit).1
    have x := mul_le_mul_of_nonneg_left lo (sq_nonneg (w i))
    have v := mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left x (factor_pos 8).le)
      (by positivity : (0:ℝ) ≤ 1024^r)
    unfold scaledPair at y
    linarith only [y,v,h]
  linarith only [mul_le_mul_of_nonneg_left (current_reading p curl m)
    (by positivity : (0:ℝ) ≤ 1024^r),recent,floor_pos P]

#print axioms energy_floor
end ObliqueWilson.Time.Curvature
