import WilsonMarks
import OffsetRaw

/-!
Reading the signed-sum test on the finite fields of the fixture.
The product matching and bounds for the changes of weight are inputs.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Filter Topology
namespace ObliqueWilson

/-- The Wilson family may be indexed by a subsequence or by an
ordered pair of parameters for iterated limits. -/
structure Cutoff where
  L : ℕ
  pos : NeZero L
  K : ℕ
  m : ℕ
  beta : ℝ

attribute [instance] Cutoff.pos

def site (c : Cutoff) (a n : ℕ) : Site (siteCount c.L c.m c.K) :=
  let b : ZMod (siteCount c.L c.m c.K) := (c.L:ℕ)^c.K
  ![b*(5*n+5*a),b*(5*n-5*a),b*(6*a),b*(8*a)]

/-- The challenge uses 2 times an odd integer for the number of
sites per side. Such periods are not divisible by four. -/
theorem period (c : Cutoff) (odd : Odd c.L) :
    Even (siteCount c.L c.m c.K) ∧ ¬ 4 ∣ siteCount c.L c.m c.K := by
  obtain ⟨k,hk⟩ := (show Odd (c.L^(c.m+c.K)) from odd.pow)
  unfold siteCount
  rw [hk]
  constructor
  · exact ⟨2*k+1,by ring⟩
  · omega

variable (G : GaugeModel) {ι : Type*} (u : ι → Cutoff)

def bare (a n : ℕ) (i : ι) := pair G (u i).beta (site (u i) a n)
def changed (a n : ℕ) (i : ι) := contrast G (u i).beta (site (u i) a n)

variable [SecondCountableTopology G.Carrier] {α : Type*} [MeasurableSpace α]
  {p : FaceRay.Data α} {l : Filter ι}

theorem transfer (ct : Continuous G.normalizedRealTrace)
    (matched : Offset.Common p l (bare G u 1) (bare G u 2)) :
    Offset.Common p l (changed G u 1) (changed G u 2) := by
  obtain ⟨w,hw⟩ := matched
  refine ⟨fun i => 4*w i,fun n hn => ?_⟩
  have h (a : ℕ) : (fun i => w i^2 * bare G u a n i) =
      (fun i => (4*w i)^2 * changed G u a n i) := by
    funext i
    rw [bare,changed,identity G ct]
    ring
  rw [← h,← h]
  exact hw n hn

theorem gap (ct : Continuous G.normalizedRealTrace) (ch : Offset.Channels p)
    (matched : Offset.Common p l (bare G u 1) (bare G u 2))
    (test : Offset.Pass l (changed G u 1) (changed G u 2))
    {A : StressCharge.Axis} {D : ℕ} (charge : StressCharge.Rotation A D) (enough : 20 ≤ D)
    (curl : ∀ t, 0 < t → A.signal t = (p.u t).H) : StressCharge.Gap A :=
  Offset.gap_of_sum ch (transfer G u ct matched) test charge enough curl

#print axioms period
#print axioms transfer
#print axioms gap
end ObliqueWilson
