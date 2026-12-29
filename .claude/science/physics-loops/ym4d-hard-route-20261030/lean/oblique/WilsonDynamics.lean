import WilsonGreen
import WilsonWave

/-!
The positive sequence for the Wilson action. A conditional
projection on the even walls fixes the starting prediction.
One moment step is an odd update followed by an even update.
-/
noncomputable section
open YangMills.Wilson MeasureTheory StressCharge Finset Filter
namespace ObliqueWilson.Wave
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (β : ℝ) (b : ℕ)

theorem fixed {K : ℕ → Bool} {f : Obs G N} (hk : Kept d K f) :
    project d K ct β f = f := by
  ext U
  have p := marginal_pos d K (weight_cont ct β) (fun _ => Real.exp_pos _) U
  change marginal d K (fun V => weight β V * f V) U / marginal d K (weight β) U = f U
  rw [div_eq_iff p.ne',mul_comm (f U)]
  simp only [marginal,hk U,integral_mul_const]

theorem twice (K : ℕ → Bool) (f : Obs G N) : reflect d K ct β (reflect d K ct β f) = f := by
  have a := fixed d ct β (project_kept d K ct β f)
  let P := project d K ct β
  change (2:ℝ) • P ((2:ℝ) • P f - f) - ((2:ℝ) • P f - f) = f
  have h : P (P f) = P f := a
  rw [map_sub,map_smul,h]
  module

def backward : Op G N :=
  reflect d (walls b 1) ct β * reflect d (walls b 0) ct β

theorem inverse [IsProbabilityMeasure (law G N β)] :
    InversePair (law G N β) (walk d ct β b) (backward d ct β b) where
  iso := walk_iso d ct β b
  left := by
    apply LinearMap.ext
    intro f
    simp only [backward,walk,Module.End.mul_apply,twice,Module.End.one_apply]
  right := by
    apply LinearMap.ext
    intro f
    simp only [backward,walk,Module.End.mul_apply,twice,Module.End.one_apply]

def sweep : Op G N :=
  project d (walls b 0) ct β * project d (walls b 1) ct β

theorem sweeps (bp : 0 < b) (j : ℕ) :
    (lazyStep (walk d ct β b) (backward d ct β b)^j) (source d ct β b) =
      ((sweep d ct β b)^j) (source d ct β b) := by
  let f := source d ct β b
  let W := sweep d ct β b
  have init : Kept d (walls b 0) f := by
    intro U V
    apply predict_layer d ct β (by omega : 2 < 4*b)
    intro x hx
    have a : walls b 0 (4*b) := by
      classical
      exact decide_eq_true (show ∃ i, 4*b = (0+2*i)*b from ⟨2,rfl⟩)
    simp [sew,hx,a]
  have h (j : ℕ) : Kept d (walls b 0) ((W^j) f) := by
    cases j with
    | zero => simpa using init
    | succ j =>
      rw [pow_succ',Module.End.mul_apply]
      exact project_kept d _ ct β _
  induction j with
  | zero => simp
  | succ j ih =>
    rw [pow_succ',pow_succ' (sweep d ct β b),Module.End.mul_apply,Module.End.mul_apply,ih]
    let g := (W^j) f
    let P := project d (walls b 0) ct β
    let Q := project d (walls b 1) ct β
    have a : P g = g := fixed d ct β (h j)
    have e (v) : backward d ct β b (walk d ct β b v) = v := by
      simp only [backward,walk,Module.End.mul_apply,twice]
    change half (backward d ct β b) (half (walk d ct β b) g) = P (Q g)
    simp only [half,LinearMap.smul_apply,LinearMap.add_apply,Module.End.one_apply,map_smul,map_add,e]
    change (1/2:ℝ) • ((1/2:ℝ) • (g + ((2:ℝ) • Q ((2:ℝ) • P g - g) -
        ((2:ℝ) • P g - g))) + (1/2:ℝ) • (((2:ℝ) • P ((2:ℝ) • Q g - g) -
        ((2:ℝ) • Q g - g)) + g)) = _
    rw [a,show (2:ℝ) • g - g = g by module,map_sub,map_smul,a]
    module

variable (c : Cutoff)
def bill (m : ℕ) : ℝ :=
  letI := probability (N := periodN c) G ct c.beta
  let d := box (periodN c)
  let b := c.L^c.K
  let f := source d ct c.beta b
  total (sweep d ct c.beta b) f (test (law G (periodN c) c.beta) f) (4^m)

theorem bill_trial (m : ℕ) :
    ∃ v, trial ct c v m ≤ 11 * bill ct c m := by
  let := probability (N := periodN c) G ct c.beta
  let d := box (periodN c)
  let b := c.L^c.K
  let f := source d ct c.beta b
  let T := walk d ct c.beta b
  let S := backward d ct c.beta b
  let L := test (law G (periodN c) c.beta) f
  have e : total (lazyStep T S) f L (4^m) = total (sweep d ct c.beta b) f L (4^m) := by
    unfold total
    apply sum_congr rfl
    intro j _
    have p := sweeps d ct c.beta b (pow_pos (NeZero.pos _) _) j
    exact congrArg (fun Z => count 4 j * L Z) p
  refine ⟨candidate T S (4^m) f,?_⟩
  change cost T (square (law G (periodN c) c.beta)) f (candidate T S (4^m) f) m ≤
    11 * total (sweep d ct c.beta b) f L (4^m)
  rw [← e]
  exact (inverse d ct c.beta b).budget m f

theorem gap_of_sweeps {ι α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
    (l : Filter ι) (u : ι → Cutoff) {A : Axis} {D : ℕ} (P : Rotation A D)
    (hd : 6 ≤ D) (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
    (matchPair : Bridge.matchOne p l G u)
    (rate : ∀ ε : ℝ, 0 < ε → ∃ᶠ m : ℕ in atTop, ∃ᶠ i in l,
      (∀ k < m, room (u i) k) ∧ bill ct (u i) m ≤ ε * m * |bare G u 1 (index 0) i|) :
    Gap A := by
  apply gap ct p l u P hd curl matchPair
  intro ε ep
  refine (rate (ε/11) (by positivity)).mono fun m hm => hm.mono ?_
  rintro i ⟨ok,h⟩
  obtain ⟨v,a⟩ := bill_trial ct (u i) m
  exact ⟨ok,v,by linarith only [h,a]⟩

#print axioms inverse
#print axioms sweeps
#print axioms bill_trial
#print axioms gap_of_sweeps
end ObliqueWilson.Wave
