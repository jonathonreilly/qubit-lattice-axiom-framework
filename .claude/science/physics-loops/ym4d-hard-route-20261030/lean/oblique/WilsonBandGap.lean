import WilsonBandCost

/-!
Compare static tests on the two alternating lists with prediction
powers in both directions. Smallness at the physical cutoffs remains
a hypothesis, along with matching and the continuum charge data.
-/
noncomputable section
open MeasureTheory YangMills.Wilson StressCharge Finset Filter
namespace ObliqueWilson.Wave.Band
open Fold
variable {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (c : Cutoff)

include ct in
theorem pair_le (k : ℕ) (ok : room c k) :
    |pair G c.beta (site c 1 (index k))| ≤ power c G k := by
  let y := site c 1 (index k)
  have sep : 2 * shell c k ≤ radius (y 0) := Fold.separate c k ok
  have a := (start c).trans_le ((growing c).monotone (Nat.zero_le k))
  apply pair_bound y ct c.beta (box (periodN c)) a
  · exact (show shell c k + 2 ≤ radius (y 0) by omega).trans (component y 0)
  intro x hx
  have l : radius (x 0) ≤ shell c k := (component x 0).trans hx.le
  have v := radius_sub (x 0) ((-y+x) 0)
  rw [show x 0 - (-y+x) 0 = y 0 by simp only [Pi.add_apply,Pi.neg_apply]; abel] at v
  exact (show shell c k ≤ radius ((-y+x) 0) by omega).trans (component _ _)

theorem back (m : ℕ) :
    ∃ B : ℕ → ℝ, (∀ k < m, fits ct c k (B k)) ∧ cost B m ≤ 513 * cost (power c G) m := by
  let := probability (N := periodN c) G ct c.beta
  let d := box (periodN c)
  let P := power c G
  let B := fun k : ℕ => P (k-1)
  refine ⟨B,?_,?_⟩
  · intro k _
    cases k with
    | zero =>
      rw [fits]
      refine ⟨power_nn _ _ _,?_⟩
      intro g kg _
      let r := fun i => shell c 0 + i
      have keep : Kept d (mask r 0 0) g := by
        apply Kept.mono d kg
        intro i hi
        have : i = shell c 0 := of_decide_eq_true hi
        subst i
        exact mem r 0 0 0 (by decide)
      exact inner d ct c.beta (show StrictMono r from fun _ _ h => Nat.add_lt_add_left h _) keep
    | succ k =>
      rw [fits]
      let r := fun i => shell c k + i
      have inc : StrictMono r := fun _ _ h => Nat.add_lt_add_left h _
      have a : r 2 ≤ shell c (k+1) := by
        have big := (start c).trans_le ((growing c).monotone (Nat.zero_le k))
        have e : shell c (k+1) = 2 * shell c k := by
          rw [shell,shell,index,index,show k+1+7=k+7+1 by omega,pow_succ]
          ring
        change shell c k + 2 ≤ _
        omega
      exact ⟨power_nn c G k,r,0,inc,rfl,a,upper d ct c.beta inc 0⟩
  · cases m with
    | zero => simp [cost]
    | succ m =>
      have p : cost P m ≤ cost P (m+1) := by
        rw [cost,cost,sum_range_succ]
        exact le_add_of_nonneg_right (mul_nonneg (cp _).le (power_nn _ _ _))
      have h : coeff 0 * P 0 ≤ cost P (m+1) :=
        single_le_sum (f := fun k => coeff k * P k)
          (fun k _ => mul_nonneg (cp k).le (power_nn _ _ _)) (mem_range.mpr (by omega))
      have e : cost B (m+1) = 512 * cost P m + coeff 0 * P 0 := by
        rw [cost,cost,sum_range_succ',mul_sum]
        simp only [B,Nat.succ_sub_one,Nat.zero_sub,shifted,mul_assoc]
      change cost B (m+1) ≤ 513 * cost P (m+1)
      linarith only [h,p,e]

variable {ι : Type*} (u : ι → Cutoff) (l : Filter ι)

def staticTest : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ᶠ m : ℕ in atTop, ∃ᶠ i in l,
    (∀ k < m, room (u i) k) ∧ ∃ B : ℕ → ℝ, (∀ k < m, fits ct (u i) k (B k)) ∧
      cost B m ≤ ε * R m * |bare G u 1 (index 0) i|

def powerTest (G : GaugeModel) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ᶠ m : ℕ in atTop, ∃ᶠ i in l,
    (∀ k < m, room (u i) k) ∧ cost (power (u i) G) m ≤ ε * R m * |bare G u 1 (index 0) i|

include s in
theorem tests : staticTest ct u l ↔ powerTest u l G := by
  constructor
  · intro h ε ep
    refine (h (ε/2) (by positivity)).mono fun m hm => hm.mono ?_
    rintro i ⟨ok,B,hb,sm⟩
    exact ⟨ok,by linarith only [sm,forward ct s (u i) B m hb]⟩
  · intro h ε ep
    refine (h (ε/513) (by positivity)).mono fun m hm => hm.mono ?_
    rintro i ⟨ok,sm⟩
    obtain ⟨B,hb,t⟩ := back ct (u i) m
    exact ⟨ok,B,hb,by linarith only [sm,t]⟩

include s in
theorem gap {α : Type*} [MeasurableSpace α] (p : FaceRay.Data α)
    {A : Axis} {D : ℕ} (P : Rotation A D)
    (hd : 6 ≤ D) (curl : ∀ t, 0 < t → A.signal t = (p.u t).H)
    (matchPair : Bridge.matchOne p l G u) (rate : staticTest ct u l) : Gap A := by
  apply Bridge.gap p l G u P hd curl matchPair
  intro ε ep
  refine ((tests ct s u l).mp rate ε ep).mono fun m hm => hm.mono ?_
  rintro i ⟨ok,h⟩
  apply le_trans _ h
  apply sum_le_sum
  intro k hk
  rw [← mul_assoc]
  exact mul_le_mul_of_nonneg_left ((neg_le_abs _).trans
    (pair_le ct _ k (ok k (mem_range.mp hk)))) (cp k).le

#print axioms pair_le
#print axioms back
#print axioms tests
#print axioms gap
end ObliqueWilson.Wave.Band
