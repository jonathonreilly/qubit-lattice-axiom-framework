import WallStep
import WallMoment
import StressCharge

/-!
The high moment at a distant time is an input. For each physical
separation the axial law, wall space, and distant moment order may
change along the ordered filter. Only the norm of a curl at fixed
positive increments is required to have a specified limit.
-/
noncomputable section
open Filter Topology MeasureTheory StressCharge
namespace WallGap

/-- An axial spectral representation of the second difference norm.
d denotes the SQUARED first difference multiplier. The last bound
is needed on a fine tail and uses the order 2k spatial moment. -/
structure Band (r C : ℝ) (value : ℝ) where
  Ω : Type
  [measurable : MeasurableSpace Ω]
  μ : Measure Ω
  [finite : IsFiniteMeasure μ]
  x : Ω → ℝ
  d : Ω → ℝ
  k : ℕ
  kp : 1 ≤ k
  hx : ∀ i, 0 ≤ x i
  hd : ∀ i, 0 ≤ d i
  mass : μ.real Set.univ ≤ C
  now : Integrable (fun i => x i * d i ^ 2) μ
  late : Integrable (fun i => x i ^ k * d i ^ (2*k)) μ
  pair : value^2 = ∫ i, x i * d i ^ 2 ∂μ
  high : (∫ i, x i ^ k * d i ^ (2*k) ∂μ) ≤
    C * (((2*2*k).factorial:ℝ) / ((k:ℝ)*r)^(2*2*k))

def price (r C : ℝ) := Real.sqrt ((2*2/r)^4 * (C+C))

theorem bounded {r C v : ℝ} (hr : 0 < r) (hc : 0 ≤ C) (b : Band r C v) :
    v ≤ price r C := by
  let := b.measurable
  let := b.finite
  refine Real.le_sqrt_of_sq_le ?_
  rw [b.pair]
  have h := WallMoment.uniform b.μ b.x b.d 2 b.k (by decide) b.kp b.hx b.hd
    r C hr hc b.now b.late b.high
  norm_num at h ⊢
  exact h.trans (mul_le_mul_of_nonneg_left (add_le_add_left b.mass C) (by positivity))

/-- v is the one-step derivative of a wall prediction. -/
structure Leg (H : Type) [NormedAddCommGroup H] where
  v : H
  U : H → H
  contraction : ∀ x y, ‖U x - U y‖ ≤ ‖x - y‖

structure Experiment where
  H : Type
  [group : NormedAddCommGroup H]
  [space : NormedSpace ℝ H]
  a : ℝ
  mesh : 0 < a
  left : Leg H
  right : Leg H
  steps : ℝ → ℕ

variable (e : Experiment)

def fine (e : Experiment) : ℝ :=
  letI := e.group
  ‖e.left.v - e.right.v‖
def coarse (e : Experiment) (h : ℝ) : ℝ :=
  letI := e.group
  letI := e.space
  ‖WallStep.avg e.left.U (e.steps h) e.left.v - WallStep.avg e.right.U (e.steps h) e.right.v‖

def Good (e : Experiment) (r C h : ℝ) : Prop :=
  letI := e.group
  0 < e.steps h ∧ (e.steps h : ℝ) * e.a ≤ 2*h ∧
  Nonempty (Band r C (‖e.left.U e.left.v - e.left.v‖ / e.a)) ∧
  Nonempty (Band r C (‖e.right.U e.right.v - e.right.v‖ / e.a))

theorem error {r C h : ℝ} (hr : 0 < r) (hc : 0 ≤ C) (good : Good e r C h) :
    |coarse e h - fine e| ≤ 4 * price r C * h := by
  let := e.group
  let := e.space
  obtain ⟨steps,len,⟨u⟩,⟨v⟩⟩ := good
  have one (w : Leg e.H) (b : Band r C (‖w.U w.v - w.v‖ / e.a)) :
      ‖WallStep.avg w.U (e.steps h) w.v - w.v‖ ≤ 2*h * price r C := by
    have diff := (div_le_iff₀ e.mesh).mp (bounded hr hc b)
    have a := WallStep.replace w.U w.contraction (e.steps h) 1 steps w.v
    rw [Function.iterate_one, Nat.cast_one, one_mul] at a
    refine a.trans ((mul_le_mul_of_nonneg_left diff (Nat.cast_nonneg _)).trans ?_)
    have p : 0 ≤ price r C := Real.sqrt_nonneg _
    nlinarith only [mul_le_mul_of_nonneg_right len p]
  refine (WallStep.curl _ _ _ _ _ _ (one _ u) (one _ v)).trans ?_
  exact le_of_eq (by ring)

variable {ι : Type} {l : Filter ι}

/-- A separate r,C can be used at each physical separation. -/
structure Limit (l : Filter ι) (w : ι → Experiment) (Q : ℝ) where
  r : ℝ
  C : ℝ
  hr : 0 < r
  hc : 0 ≤ C
  good : ∀ h : ℝ, 0 < h → ∀ᶠ i in l, Good (w i) r C h
  readout : ℝ → ℝ
  fixed : ∀ h : ℝ, 0 < h → Tendsto (fun i => coarse (w i) h) l (𝓝 (readout h))
  derivative : Tendsto readout (𝓝[>] 0) (𝓝 (Real.sqrt Q))

theorem one_cell {w : ι → Experiment} {Q : ℝ} (hq : 0 ≤ Q) (data : Limit l w Q) :
    Tendsto (fun i => fine (w i) ^ 2) l (𝓝 Q) := by
  have ht := WallStep.recover (fun i => fine (w i)) (fun h i => coarse (w i) h)
    data.readout _ (4 * price data.r data.C) data.derivative data.fixed
    (fun h hh => (data.good h hh).mono fun i good => error (w i) data.hr data.hc good)
  simpa only [Real.sq_sqrt hq] using ht.pow 2

/-- Test actual fine-mesh values along the ordered filter. The same
finite list is required to recur arbitrarily far out on that filter. -/
def Test (l : Filter ι) (w : ℕ → ι → Experiment) (k : ℕ) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∀ m : ℕ, ∃ n : ℕ, m ≤ n ∧ ∃ I : Finset ℕ,
    I ⊆ Finset.range n ∧ n ≤ k * I.card ∧
    ∃ᶠ i in l, ∀ j ∈ I, R j ^ 10 * fine (w j i) ^ 2 ≤ ε

theorem gap {A : Axis} {D : ℕ} (P : Rotation A D)
    {w : ℕ → ι → Experiment} (data : ∀ j, Limit l (w j) (A.Q (R j)))
    {k : ℕ} (enough : 10*k ≤ D) (test : Test l w k) :
    Gap A := by
  apply sparse P k enough
  intro ε hp m
  obtain ⟨n,mn,I,sub,size,recurs⟩ := test ε hp m
  refine ⟨n,mn,size.trans (Nat.mul_le_mul_left k (Finset.card_le_card ?_))⟩
  intro j hj
  refine Finset.mem_filter.mpr ⟨sub hj, ?_⟩
  have h := (one_cell (A.pos _ (R_pos j)) (data j)).const_mul (R j ^ 10)
  have bound : R j ^ 10 * A.Q (R j) ≤ ε := by
    by_contra! bad
    exact recurs ( (h.eventually (lt_mem_nhds bad)).mono fun i hi ok =>
      (not_lt.mpr (ok j hj)) hi )
  unfold reading
  rw [A.realize _ (R_pos j)]
  rw [← mul_assoc, ← pow_add]
  exact bound

#print axioms bounded
#print axioms error
#print axioms one_cell
#print axioms gap
end WallGap
