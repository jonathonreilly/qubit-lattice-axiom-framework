import PrepareArray

/-! Use the future estimate in opposite directions to make a purely
spatial step. Apply the discrete argument to *averages* at infinity. -/
noncomputable section
open Filter Topology Matrix MeasureTheory
open scoped InnerProductSpace
open YangMills.Construction MinkowskiSpace WightmanTheory ProjectionMeasures
  PVMCalculus OneLoopNotation
namespace StressCharge.Preparation
open StressCharge.Wightman

variable {H : Type} [NormedAddCommGroup H] [InnerProductSpace ℂ H] [CompleteSpace H]
variable {T : HermitianScalarTheory H} {E : FourBorelSet → BddOp H}
  (hE : T.IsEnergyMomentumMeasure E) {v : H} {u K : ℝ} {D : Op H}

omit [CompleteSpace H] in
theorem Segment.flip {p q : Site → ℝ} (h : Segment v K p q) : Segment v K q p := by
  obtain ⟨U,A,B,pos,lim,chg,comm,e⟩ := h
  exact ⟨U,A,B,pos,lim,chg,comm,fun i => (sub_sq_comm _ _).trans (e i)⟩

omit [CompleteSpace H] in
theorem pairs (p : RealVec4 → Site → ℝ) (d e : RealVec4)
    (f : ∀ b, Segment v K (p b) (p (d+b))) (g : ∀ b, Segment v K (p b) (p (e+b)))
    (n : ℕ) (b : RealVec4) : Path v K (2*n) (p b) (p (n • (d-e) + b)) := by
  induction n generalizing b with
  | zero =>
    simp only [Nat.mul_zero,zero_smul,zero_add]
    exact ⟨fun _ => p b,rfl,rfl,fun _ h => (Nat.not_lt_zero _ h).elim⟩
  | succ n ih =>
    obtain ⟨r,r0,rn,h⟩ := ih (d-e+b)
    rw [Nat.mul_succ,add_smul,one_smul,add_assoc]
    let w : ℕ → Site → ℝ
      | 0 => p b
      | 1 => p (d+b)
      | j+2 => r j
    refine ⟨w,rfl,rn,?_⟩
    rintro (_|_|j) hj
    · exact f _
    · change Segment v K (p (d+b)) (r 0)
      rw [r0]
      have a := (g (d-e+b)).flip
      rwa [show e + (d-e+b) = d+b by abel] at a
    · exact h j (by omega)

include hE in
theorem array_network (hv : ‖v‖ = 1) (hu : 0 < u) (h : Pulse.SlowAt T v (K*u))
    (loc : Local T u D) : Network v (1+K^2) 8 (sample T u D v 0) := by
  intro a ha
  obtain ⟨k,hk⟩ := step_light u a ha
  have e : (fun i => sample T u D v 0 (i+a)) =
      sample T u D v ((4:ℕ) • (light u k 1 - light u k (-1)) + 0) := by
    funext i
    simp only [sample,spot_add,← hk,zero_add,add_comm (spot u a)]
  rw [e]
  exact pairs _ _ _ (fun b => light_segment hE hv hu h loc b k (by norm_num : |(1:ℝ)| = 1))
    (fun b => light_segment hE hv hu h loc b k (by norm_num : |(-1:ℝ)| = 1)) 4 0

include hE in
theorem large_reading (hv : ‖v‖ = 1) (hu : 0 < u) (h : Pulse.SlowAt T v (K*u))
    (loc : Local T u D) {n : ℕ} (hn : 0 < n) (hn' : 2097152*(1 + K^2) ≤ n)
    (near : ∀ a ∈ cube n, 3/4 ≤ reading (move T (spot u (patch n a)) D) v) (R : ℕ) :
    ∃ k ≥ R, (k:ℝ)^3 * (1/2) < total (sample T u D v 0) k := by
  have g := (array_network hE hv hu h loc).grid hv
  apply high g hn (by push_cast; linarith) _ R
  rw [← flat n n 0 0 (3/4),total,block,block]
  simpa only [zero_add,sample,patch] using Finset.sum_le_sum
    (s := cube n) (f := fun _ => (3/4:ℝ))
    (g := fun a => reading (move T (spot u (patch n a)) D) v) near

#print axioms pairs
#print axioms array_network
#print axioms large_reading
end StressCharge.Preparation
