import WilsonTwoMasks
import WilsonBandRadius

/-!
An exponential relative estimate on the original Wilson measure
for small plaquette coefficient. Unlike an absolute estimate,
it survives arbitrary common rescaling of the marks.
-/
noncomputable section
open MeasureTheory YangMills.Wilson StressCharge
namespace ObliqueWilson.Wave.Band
open Fold

def layer (i x : ℕ) : Bool := decide (x = i)

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G)
  (β : ℝ) [IsProbabilityMeasure (law G N β)]

omit [IsProbabilityMeasure (law G N β)] in
theorem kept_layer {t : ℕ} (h : 2 < t) : Kept d (layer t) (probe d ct β t) := by
  intro U V
  apply predict_layer d ct β h
  intro x hx
  simp [sew,layer,hx]

include ct s in
theorem relative_drop {t z : ℕ} (h : 2 < t) (hz : t ≤ z) {r : ℝ} (rp : 0 < r)
    (a : relative (G := G) d β (layer t) (layer z) r)
    (b : relative (G := G) d β (layer z) (layer t) r) :
    powerAt d β G z ≤ r^2 * powerAt d β G t := by
  let μ := law G N β
  let f := probe d ct β t
  let g := probe d ct β z
  have kg : Kept d (layer z) g := kept_layer d ct β (h.trans_le hz)
  have x : Kept d (tailMask t) g := by
    apply Kept.mono d kg
    intro i hi
    exact decide_eq_true (show t ≤ i from hz.trans_eq (of_decide_eq_true hi).symm)
  have y : Kept d (tailMask z) g := predict_keep d β z
  have e : test μ g f = test μ g g :=
    (test_prediction d ct β t g.continuous x).symm.trans (test_prediction d ct β z g.continuous y)
  have m := two_masks d ct s β rp a b f (kept_layer d ct β h) (predict_turn d s β t)
  have l := (min_square μ _ g ((project_test d (layer z) ct β f g kg).trans e)).trans m
  change (∫ U, g U ^ 2 ∂μ) ≤ r^2 * ∫ U, f U ^ 2 ∂μ
  simp only [sq] at l ⊢
  exact l

variable (tr : ∀ x, |G.normalizedRealTrace x| ≤ 1)

include ct s tr in
theorem small_layer (small : |β| ≤ 1/64000) {x y t : ℕ}
    (far : 2*t ≤ Nat.dist x y) (outer : y ≤ 4*t) (big : 128 ≤ t) :
    relative (G := G) (box N) β (layer x) (layer y) (1/R t) := by
  intro f v kf kv af bv
  let d := box N
  have a := relative_mix d ct s β tr small (weightOn d (layer x) (2*t))
    (weightOn_pos _ _ _) (anchor _ _ _) (weightOn_near _ _ _) f v kf kv af bv
  have gap : apart (layer x) (layer y) (2*t) := by
    intro i j hi hj
    simp only [layer,decide_eq_true_eq] at hi hj
    rw [hi,hj]
    exact far
  rw [mask_cost d _ _ _ gap] at a
  have num : (volumeOn d (layer y) : ℝ) ≤ (4096*(t:ℝ)+1)^4 := by
    have h := box_volume (N := N) (layer y) (R := 2048*t) (by
      intro i he
      simp only [layer,decide_eq_true_eq] at he
      omega)
    rw [show (4096:ℝ)*t = 2*(2048*t) by ring]
    exact_mod_cast h
  have b : (volumeOn d (layer y) : ℝ) * (2/(2:ℝ)^(2*t)) ≤ 1/R t := by
    have p := R_pos t
    rw [← mul_div_assoc,show (2:ℝ)^(2*t)=R t * R t by rw [two_mul,pow_add,R],
      div_le_div_iff₀ (by positivity) p,one_mul]
    apply mul_le_mul_of_nonneg_right _ p.le
    have q : 4 * (4096*(t:ℝ)+1)^4 ≤ R t := volume_budget t big
    linarith only [q,num,show (0:ℝ) ≤ volumeOn d (layer y) by positivity]
  rw [symmetry]
  exact a.trans (mul_le_mul_of_nonneg_right b (integral_nonneg fun _ => abs_nonneg _))

include ct s tr in
theorem exponential (c : Cutoff) (small : |c.beta| ≤ 1/64000) (k : ℕ) :
    R (shell c (k+1)) * power c G (k+2) ≤ power c G (k+1) := by
  let := probability (N := periodN c) G ct c.beta
  let t := shell c k
  have p : 0 < c.L^c.K := pow_pos (NeZero.pos _) _
  have a : 128 ≤ index k :=
    pow_le_pow_right₀ (by decide : 1 ≤ (2:ℕ)) (show 7 ≤ k+7 by omega)
  have big : 128 ≤ t := a.trans (Nat.le_mul_of_pos_left _ p)
  have e : shell c (k+1) = 2*t := by
    unfold t
    rw [shell,shell,index,index,show k+1+7=k+7+1 by omega,pow_succ]
    ring
  have u : shell c (k+2) = 4*t := by
    unfold t
    rw [shell,shell,index,index,show k+2+7=k+7+2 by omega,pow_add]
    ring
  have r := R_pos t
  have v := relative_drop (G := G) (box (periodN c)) ct s c.beta
    (by omega : 2 < 2*t) (by omega : 2*t ≤ 4*t) (by positivity : 0 < 1/R t)
    (small_layer ct s c.beta tr small (by unfold Nat.dist; omega) le_rfl big)
    (small_layer ct s c.beta tr small (by unfold Nat.dist; omega) (by omega) big)
  rw [power,power,e,u,show R (2*t) = R t ^ 2 by simp only [two_mul,R,pow_add,sq]]
  rw [mul_comm,← le_div_iff₀ (by positivity)]
  rw [div_pow,one_pow,div_mul_eq_mul_div,one_mul] at v
  exact v

#print axioms relative_drop
#print axioms small_layer
#print axioms exponential
end ObliqueWilson.Wave.Band
