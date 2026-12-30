import WilsonSliceDescent
import WilsonTimeSmoothGap

/-!
A test for the far error in physical units. The two conditions are
separate. Use a bounded approximation to a normalized prediction
at fixed physical separation, and a sublinear estimate on the
ordinary information of an unmarked plane.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Filter
namespace ObliqueWilson.Time.Dyadic
open Fold Wave Response
attribute [local instance] Response.countable Response.prob

variable (c : Cutoff) {k : ℕ}

def slide (h : room c (k+1)) : Shift (periodN c) where
  a := shell c k
  b := shell c (k+1)
  H := half c
  per := period_eq c
  start := (start c).trans_le ((growing c).monotone (Nat.zero_le _))
  le := (growing c).monotone (by omega)
  room := fit c h

def buffer (h : room c (k+1)) : (slide c h).Buffer where
  c := shell c (k+1)
  start := (ready c h).1
  room := by have := fit c h; simp only [slide]; omega

def approximate (t M ε : ℝ) (h : room c (k+1)) :=
  let r := buffer c h
  ∃ g : Obs G (periodN c), r.diagram.A.reads g ∧ (∀ U, |g U| ≤ M) ∧
    energyOf c.beta (t • pred ct c.beta r.bridge - g) ≤ ε

def small (δ : ℝ) (h : room c (k+1)) :=
  ∃ (q : ℕ) (R : (slide c h).Buffer), 0 < q ∧
    R.c + shell c k = (buffer c h).c + q*shell c k ∧ R.distant ct c.beta ≤ q*δ

theorem far_small (h : room c (k+1)) {t M ε δ : ℝ}
    (a : approximate c t M ε h) (s : small c δ h) :
    t^2 * (slide c h).far ct c.beta ≤ 2*ε + 8*M^2*δ := by
  obtain ⟨g,hg,bd,err⟩ := a
  obtain ⟨q,R,pos,eq,b⟩ := s
  have le : (slide c h).b - (slide c h).a = shell c k := by
    simp only [slide,double]
    omega
  have p := (buffer c h).smooth_pack ct c.beta R q (by rwa [le]) t g hg bd
  apply le_of_mul_le_mul_left _ (Nat.cast_pos.mpr pos : (0:ℝ) < q)
  linarith only [p,mul_le_mul_of_nonneg_left b (by positivity : (0:ℝ) ≤ 8*M^2),
    mul_le_mul_of_nonneg_left err (Nat.cast_nonneg (α := ℝ) q)]

variable {ι : Type*} (u : ι → Cutoff) (l : Filter ι) (w : ι → ℝ) (k : ℕ)

def tails :=
  ∀ ε : ℝ, 0 < ε → ∃ M : ℝ, ∀ᶠ i in l, ∀ h : room (u i) (k+1), approximate (u i) (w i) M ε h

def unmarked :=
  ∀ δ : ℝ, 0 < δ → ∀ᶠ i in l, ∀ h : room (u i) (k+1), small (u i) δ h

theorem negligible (a : tails u l w k) (s : unmarked u l k) {ε : ℝ} (ep : 0 < ε) :
    ∀ᶠ i in l, ∀ h : room (u i) (k+1), w i ^ 2 * (slide (u i) h).far ct (u i).beta ≤ ε := by
  obtain ⟨M,m⟩ := a (ε/4) (by positivity)
  let δ := ε / (16*M^2 + 1)
  have dp : 0 < δ := by unfold δ; positivity
  have e : δ * (16*M^2+1) = ε := div_mul_cancel₀ _ (by positivity)
  filter_upwards [m,s δ dp] with i hi p
  intro h
  linarith only [far_small (u i) h (hi h) (p h),dp,e]

#print axioms slide
#print axioms far_small
#print axioms negligible
end ObliqueWilson.Time.Dyadic
