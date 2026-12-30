import WilsonTimeThreshold

/-!
The local difference criterion is conditional. Among its
hypotheses are the full rotation estimate, the signal identity,
the heat data and matching to the finite Wilson observable.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Filter StressCharge
namespace ObliqueWilson.Time.Regular
open Fold Wave.Band.Transverse ObliqueWilson.Time.Dyadic

variable {A : Axis} {D : ℕ} (P : Rotation A D) (hd : 6 ≤ D)
  {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
  (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
  (sup : supported p A) (live : 0 < Z p 0)
  {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)
  {ι : Type*} (u : ι → Cutoff) (l : Filter ι) (w : ι → ℝ)
  (space : ∀ k, ∀ᶠ i in l, room (u i) k) (matchAxis : matched p G u l w)

include hd curl in
theorem threshold (tail : ∀ᶠ k : ℕ in atTop, factor 8 * (256^k * Z p k) ≤ floorW P) :
    Gap A := by
  by_contra low
  obtain ⟨k,hk⟩ := eventually_atTop.mp tail
  have bound (m : ℕ) :
      2 * W P (k+m+8) + m * floorW P ≤ 2 * W P (k+8) := by
    induction m with
    | zero => simp
    | succ m ih =>
      rw [Nat.cast_succ,show k+(m+1)+8 = k+m+8+1 by omega]
      linarith only [ih,step P hd p curl (k+m),hk (k+m) (by omega),
        sustained P low (k+m+8)]
  obtain ⟨m,large⟩ := exists_nat_gt (2 * W P (k+8) / floorW P)
  linarith only [bound m,W_nonnegative P (k+m+8),(div_lt_iff₀ (floor_pos P)).mp large]

include sup ct s cy space matchAxis

include hd curl in
theorem gap [l.NeBot] {ε : ℝ} (ep : 0 ≤ ε)
    (budget : factor 8 * (256 * (ε * Z p 0)) ≤ floorW P)
    (h : quiet G u l ε) : Gap A := by
  apply threshold P hd p curl
  filter_upwards [pass ct s cy p sup u l w space matchAxis ep h] with k hk
  exact (mul_le_mul_of_nonneg_left hk (factor_pos _).le).trans budget

include live in
theorem necessary (g : Gap A) (ε : ℝ) (ep : 0 < ε) : quiet G u l ε := by
  let B := (256:ℝ)*16^8
  have r := (weighted p g sup).const_mul B
  rw [mul_zero] at r
  obtain ⟨k,hk⟩ := eventually_atTop.mp (r.eventually (gt_mem_nhds (mul_pos ep live)))
  apply eventually_atTop.mpr
  refine ⟨k+1,fun n hn => ?_⟩
  obtain ⟨j,rfl⟩ := Nat.exists_eq_succ_of_ne_zero (show n ≠ 0 by omega)
  have a := ((matchAxis j).const_mul ((256:ℝ)^j)).const_mul B
  have h := a.eventually_lt ((matchAxis 0).const_mul ε) (hk j (by omega))
  filter_upwards [h,space (j+5),space (j+1)] with i b ok x
  have c := (cost_bound (u i) ct s cy ok).trans (mul_le_mul_of_nonneg_left
    (sub_le_self _ (positive (u i) ct s cy x x)) (by positivity))
  apply (mul_le_mul_of_nonneg_left c (by positivity : (0:ℝ) ≤ 256^(j+1))).trans
  rw [Dyadic.diagonal,Dyadic.diagonal,pow_succ]
  apply le_of_lt
  apply lt_of_mul_lt_mul_left _ (sq_nonneg (w i))
  unfold B at b
  linarith only [b]

include hd curl live in
theorem criterion [l.NeBot] {ε : ℝ} (ep : 0 < ε)
    (budget : factor 8 * (256 * (ε * Z p 0)) ≤ floorW P) :
    Gap A ↔ quiet G u l ε :=
  ⟨fun g => necessary p sup live ct s cy u l w space matchAxis g ε ep,
    gap P hd p curl sup ct s cy u l w space matchAxis ep.le budget⟩

#print axioms threshold
#print axioms gap
#print axioms necessary
#print axioms criterion
end ObliqueWilson.Time.Regular
