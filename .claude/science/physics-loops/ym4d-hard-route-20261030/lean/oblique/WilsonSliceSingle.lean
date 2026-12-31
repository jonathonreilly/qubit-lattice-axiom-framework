import WilsonSliceRadius

/-!
One normalized integral bounds all ordinary paths and inflated
products needed in the estimate at scale R.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Transfer
open Fold Wave Split

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (β : ℝ)

theorem pairing_le {f g : Obs G N} {a : ℝ} (hf : mass β f ≤ a) (hg : mass β g ≤ a) :
    dot β f g ≤ a := by
  have h := positive β (f-g)
  unfold mass at *
  rw [map_sub,sym β (_-_) f,sym β (_-_) g,map_sub,map_sub,sym β g f] at h
  linarith only [hf,hg,h]

namespace Fits
variable (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)
  [IsProbabilityMeasure (law G N β)] {w : Shift N} {j R n : ℕ}
  (h : Fits w j R n) {B : ℝ} (b : 1 ≤ B) (bd : thermal w ct β j R ≤ B)
include h s cy b bd

theorem paths (i : ℕ) (l : j ≤ i) (u : i ≤ endpoint w j R) :
    mass β (profile ct β w.inner (scale G N β w.H) j false i) ≤ B :=
  cap ct s cy β (scale_pos _ _ _ _) w h.shift h.start h.limit.1 b bd i l u

theorem blocks (i : ℕ) (l : R ≤ i) (u : i ≤ 3*R) :
    hs (blockK ct β w.inner (scale G N β w.H) i) ≤ B := by
  have a := h.basic
  have f := h.limit
  exact parity_bound w ct s cy β (scale_pos _ _ _ _) (scale_eq w ct β) h.shift
    (by omega) (by have := h.strip_room; unfold space at *; omega)
    f.1 (by omega) (by omega) (h.paths β ct s cy b bd)

theorem charge {m : ℕ} (e : R = 2^m*j) :
    hs (inflate ct β w.inner (scale G N β w.H) j (2*R+j) (2^m)) ≤ 6*B := by
  have a := h.basic
  have t := budget ct s cy β w.inner (scale_pos G N β w.H) h.start (2*R) m
    (by omega) (by rw [← e,show 2*R+R = 3*R by omega]; exact h.strip_room)
  refine t.trans ?_
  unfold price
  rw [← e]
  linarith only [h.blocks β ct s cy b bd (2*R+j) (by omega) (by omega),
    h.blocks β ct s cy b bd (2*R-R) (by omega) (by omega),
    h.blocks β ct s cy b bd (2*R+R) (by omega) (by omega)]

theorem total_le {m : ℕ} (e : R = 2^m*j) :
    total ct β w.inner (scale G N β w.H) j (2*R+j) n (2^m) ≤ (6*B)^n*B := by
  have p := h.paths β ct s cy b bd
  have f := h.limit
  have bn := zero_le_one.trans b
  have z := h.charge β ct s cy b bd e
  apply pairing_le
  · exact (p (2*j) (by omega) (by omega)).trans (le_mul_of_one_le_left bn
      (one_le_pow₀ (by linarith : 1 ≤ 6*B)))
  · exact (product_mass ct β _ _ _ _ _ _ _).trans
      (mul_le_mul (pow_le_pow_left₀ (hs_nn _) z n)
        (p _ h.reach (by omega)) (positive β _) (by positivity))

#print axioms paths
#print axioms blocks
#print axioms total_le
end Fits
end ObliqueWilson.Time.Transfer
