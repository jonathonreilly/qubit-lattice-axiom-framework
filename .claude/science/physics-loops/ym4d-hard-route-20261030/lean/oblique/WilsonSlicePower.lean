import WilsonSliceProduct

/-!
A finite Wilson bound. Only unmarked Haar integrals occur in
the error term. No scalar growth estimate is assumed.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Transfer
open Fold Wave Split

variable {G : GaugeModel} {N : ℕ} [NeZero N]
  [SecondCountableTopology G.Carrier] (w : Shift N) (ct : Continuous G.normalizedRealTrace)
  (s : SymmTrace G) (cy : Cyclic G) (tr : ∀ g, |G.normalizedRealTrace g| ≤ 1)
  (β : ℝ) (I : Slab N) (ρ : ℝ) (j k n : ℕ) (z : ℝ)

def weighted := A ct β I ρ j k + z • D ct β I ρ j k

def total :=
  dot β (profile ct β I ρ j false (2*j))
    ((weighted ct β I ρ j k z ^ n) (profile ct β I ρ j false (n*k)))

variable [IsProbabilityMeasure (law G N β)] {ρ j k n z} {r d : ℕ} {t : ℝ}
include s cy tr

theorem power (hρ : 0 < ρ) (hs : w.a + 2*j = w.b) (jp : 0 < j)
    (kp : 2*j < k) (h : space w.inner (n*k+2*j)) (hr : space w.inner ((r+2)*j))
    (hz : 1 ≤ z) (ht : 1 ≤ t) (rate : z^d ≤ t^r)
    (hd : d ≤ n) (fit : (n:ℝ) ≤ ((n:ℝ)-d+1)*t) :
    ((n:ℝ)-d+1)*z^d*(w.far ct β - (t^2-1)*corr G N β (2*w.b)) ≤
      16*(((n:ℝ)+1)*total ct β w.inner ρ j k n z +
        n*mass β (profile ct β w.inner ρ j false ((r+2)*j))) := by
  obtain ⟨L,S,⟨c⟩,u,v,x⟩ := product ct s cy β w.inner hρ kp h
  have b := w.amplified ct β (pair w ct β hρ j) s cy tr c
    (x.trans (start w ct s cy β hρ hs)) (v.trans (finish w ct β hρ j))
    (ladder w ct s cy β hρ hs tr jp hr) hz ht rate hd fit
  rw [Chain.loaded_power,u,← start w ct s cy β hρ hs] at b
  exact b

#print axioms total
#print axioms power
end ObliqueWilson.Time.Transfer
