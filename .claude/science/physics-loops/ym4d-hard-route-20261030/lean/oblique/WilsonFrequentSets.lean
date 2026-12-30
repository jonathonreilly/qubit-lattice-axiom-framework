import WilsonBandClip

/-!
Only test events of probability at least δ. The cutoff is on
the first event alone. A height limit L on the observable
converts the untested levels into an additive error 768 δ L.
-/
noncomputable section
open Set MeasureTheory YangMills.Wilson StressCharge
namespace ObliqueWilson.Wave.Band
open Fold
variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (d : Depth N) (β : ℝ) [IsProbabilityMeasure (law G N β)]

def frequent (G : GaugeModel) (r : ℕ → ℕ) (k : ℕ) (δ : ℝ) : Prop :=
  let μ := law G N β
  ∀ A B : Set (Field G N), event d (mask r k 0) A → event d (mask r k 1) B →
    δ ≤ μ.real A → 384 * μ.real A ≤ R k * μ.real ((A \ B) ∪ (B \ A))

variable {r : ℕ → ℕ} {k : ℕ} {δ : ℝ}

omit [IsProbabilityMeasure (law G N β)] in
theorem frequent_hit (dp : 0 ≤ δ) (bound : frequent d β G r k δ)
    (f g : Obs G N) (kf : Kept d (mask r k 0) f) (kg : Kept d (mask r k 1) g)
    (af : antisymmetric f) (ag : antisymmetric g) {L : ℝ} (b : ∀ U, |f U| ≤ L) (t : ℝ) :
    384 * (∫ U, bit (f U) t ∂law G N β) ≤
      R k * (∫ U, |bit (f U) t - bit (g U) t| ∂law G N β) + 384*δ*bit L t := by
  obtain ⟨x,y⟩ := hit_measures d β f g kf kg af ag t
  rw [x,y]
  have nn := mul_nonneg (R_pos k).le (measureReal_nonneg (μ := law G N β)
    (s := (hit f t \ hit g t) ∪ (hit g t \ hit f t)))
  by_cases ht : t ∈ Ico 0 L
  · rw [bit,indicator_of_mem ht,mul_one]
    by_cases large : δ ≤ (law G N β).real (hit f t)
    · exact (bound _ _ (hit_event d kf af t) (hit_event d kg ag t) large).trans
        (le_add_of_nonneg_right (by positivity))
    · linarith only [nn,not_le.mp large]
  · have emp : hit f t = ∅ := by
      ext U
      simp only [hit,mem_ofPred_eq,mem_Ico,notMem_empty,iff_false]
      exact fun h => ht ⟨h.1,h.2.trans_le ((le_abs_self _).trans (b U))⟩
    rw [emp,measureReal_empty,bit,indicator_of_notMem ht,mul_zero,mul_zero,add_zero]
    rw [emp] at nn
    exact nn

theorem frequent_compare (dp : 0 ≤ δ) (bound : frequent d β G r k δ)
    (f g : Obs G N) (kf : Kept d (mask r k 0) f) (kg : Kept d (mask r k 1) g)
    (af : antisymmetric f) (ag : antisymmetric g)
    {L : ℝ} (lp : 0 ≤ L) (b : ∀ U, |f U| ≤ L) :
    384 * (∫ U, |f U| ∂law G N β) ≤
      R k * (∫ U, |f U - g U| ∂law G N β) + 768*δ*L := by
  have neg {K : ℕ → Bool} {u : Obs G N} (h : Kept d K u) : Kept d K (-u) :=
    fun U V => congrArg Neg.neg (h U V)
  have odd {u : Obs G N} (h : antisymmetric u) : antisymmetric (-u) :=
    fun U => congrArg Neg.neg (h U)
  have z := signed_compare β f g 384 (R k) ((bit_int L).const_mul (384*δ)) (by
    rintro u v (⟨rfl,rfl⟩|⟨rfl,rfl⟩)
    · exact frequent_hit d β dp bound _ _ kf kg af ag b
    · exact frequent_hit d β dp bound _ _ (neg kf) (neg kg) (odd af) (odd ag)
        (fun U => by simpa using b U))
  rw [integral_const_mul,area,max_eq_left lp] at z
  linarith only [z]

theorem clipped_mass (dp : 0 ≤ δ) (large : 128 ≤ R k) (bound : frequent d β G r k δ)
    (g h : Obs G N) (kg : Kept d (mask r k 0) g) (kh : Kept d (mask r k 1) h)
    (og : antisymmetric g) (oh : antisymmetric h) {t p : ℝ} (tp : 0 ≤ t)
    (eq : 65536*δ*t^2 = p) (near : R k^2*(square (law G N β)).q (g-h) ≤ p) :
    (square (law G N β)).q (clip t g) ≤ p/8192 := by
  let u := clip t g
  let v := clip t h
  have b (U) : |lifted u U| ≤ t^2 := by
    change |cap t (g U) * (|cap t (g U)|)| ≤ _
    rw [abs_mul,abs_abs,← sq]
    exact pow_le_pow_left₀ (abs_nonneg _) (cap_bound tp _) 2
  have a := frequent_compare d β dp bound (lifted u) (lifted v)
    (lift_kept d (clip_kept d kg t)) (lift_kept d (clip_kept d kh t))
    (lift_odd (clip_odd og tp)) (lift_odd (clip_odd oh tp)) (sq_nonneg t) b
  rw [lifted_mass] at a
  have c := lifted_cost β (n := R k/4) (by linarith only [large]) u v
  have e : R k^2*(square (law G N β)).q (u-v) ≤ p :=
    (mul_le_mul_of_nonneg_left (clip_close β t g h) (sq_nonneg _)).trans near
  change (square (law G N β)).q u ≤ _
  linarith only [a,c,e,eq,mul_nonneg dp (sq_nonneg t)]

#print axioms frequent_hit
#print axioms frequent_compare
#print axioms clipped_mass
end ObliqueWilson.Wave.Band
