import WilsonTransported
import WilsonContact

/-!
When each moving boundary has a retained exterior neighbor,
the cost of the positive product remains high. No fourth moment
or normalization assumption on the source is needed.
-/
noncomputable section
open YangMills.Wilson MeasureTheory Finset
namespace ObliqueWilson.Wave.Orbit
open Fold Overlap
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) {β : ℝ} (w : Frame G β)
  [IsProbabilityMeasure (law G N β)] {K : ℕ → Bool} {b : ℕ}
  (h : Grid K b) (symm : SymmTrace G) (cy : Cyclic G)

include w cy h in
theorem at_boundary (j : ℕ) (hr : 24 ≤ (4+2*j)*b)
    (room : 2*((4+2*j)*b)+6 ≤ N) (next : K ((4+2*j)*b+1)) :
    exposure (box N) ct β b symm K j ≤ rho^((4+2*j)*b) * corr (box N) ct β b 0 := by
  let r := (4+2*j)*b
  let d := box N
  let μ := law G N β
  let x := contact d ct β symm r
  let g := transported d ct β b j
  let a := weakest d ct β symm K b (2*(j+2)+1)
  let f := source d ct β b
  have even : ∀ U, g (flip d r U) = g U := transported_flip d ct β h.pos symm j
  have kg : Kept d K g := Kept.mono d (compress_kept d ct β b j (f*f)) (h.sub 0)
  have kx : Kept d K x := contact_kept d ct β symm r (h.keep _) next
  have nn : 0 ≤ g := transported_nn d ct β b j
  have l : test μ g (a*a) ≤ test μ g ((1-x)*(1-x)) :=
    weighted_test d ct β h symm kg nn kx (4+2*j) j (by omega) even
      (contact_odd d ct β symm r)
  let p : Patches d β G r := assemble w cy symm r hr room
  have keep (s U) : g (vary (p.rotate s) (p.frame s) U) = g U :=
    transported_vary d ct β h.pos cy j _ _ (untouched w s hr room) U
  have e : test μ g 1 = corr d ct β b 0 := by
    change test μ (compress d ct β b j (f*f)) 1 = _
    rw [compress_adj d ct β b j,compress_one,corr,moment,pow_zero,Module.End.one_apply]
    change (∫ U, 1 * (f U*f U) ∂μ) = ∫ U, f U * f U ∂μ
    simp
  have u := contact_bound d ct β symm p nn even keep
  change test μ (f*f) (compress d ct β b j (a*a)) ≤ _
  rw [← compress_adj d ct β b j,← e]
  exact l.trans u

/-- The extra sites are needed only along the outer boundary
for one window. The mesh b need not tend to infinity. -/
def neighbors (K : ℕ → Bool) (b t : ℕ) :=
  ∀ l < t, K ((4+2*(t+l))*b+1)

private theorem geom (t n : ℕ) :
    (∑ l ∈ range n, rho^(t+l)) * (1-rho) = rho^t - rho^(t+n) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ,add_mul,ih,← Nat.add_assoc,pow_succ]
    ring

include w cy h in
theorem screened (t : ℕ) (ht : 24 ≤ t) (big : rho^t/(1-rho) ≤ 128)
    (room : 2*((4+4*t)*b)+6 ≤ N) (next : neighbors K b t) :
    corr (box N) ct β b 0 / 2 ≤ unmarked (box N) ct β symm K b t t := by
  let c := corr (box N) ct β b 0
  have cp : 0 ≤ c := corr_nn (box N) ct β b h.pos 0
  have l : (∑ i ∈ range t, exposure (box N) ct β b symm K (t+i)) ≤
      ∑ i ∈ range t, rho^(t+i) * c := by
    apply sum_le_sum
    intro i hi
    have it := mem_range.mp hi
    have lo : t+i ≤ (4+2*(t+i))*b :=
      le_trans (by omega : t+i ≤ 4+2*(t+i)) (Nat.le_mul_of_pos_right _ h.pos)
    have up := Nat.mul_le_mul_right b (by omega : 4+2*(t+i) ≤ 4+4*t)
    exact (at_boundary ct w h symm cy (t+i) (by omega) (by omega) (next i it)).trans
      (mul_le_mul_of_nonneg_right (pow_le_pow_of_le_one rho_mem.1.le rho_mem.2.le lo) cp)
  have g : (∑ i ∈ range t, rho^(t+i)) ≤ 128 := by
    apply le_trans _ big
    rw [le_div_iff₀ (sub_pos.mpr rho_mem.2),geom]
    exact sub_le_self _ (pow_nonneg rho_mem.1.le _)
  rw [← sum_mul] at l
  have e := l.trans (mul_le_mul_of_nonneg_right g cp)
  linarith only [exposure_lower (box N) ct β b symm K t t,e]

#print axioms at_boundary
#print axioms screened
end ObliqueWilson.Wave.Orbit
