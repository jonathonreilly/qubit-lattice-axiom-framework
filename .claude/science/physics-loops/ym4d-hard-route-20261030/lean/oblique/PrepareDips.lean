import PrepareWitness

/-! Two sufficient tests. The reference reading is allowed to vanish.
Small values need only occur at arbitrarily late distances, with no
specified speed. The bounds may use different refinements. -/
noncomputable section
open Real StressCharge Filter Topology
namespace ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint
open Smear
variable (L : Mesh) (X : Block L) {q : ℕ}

def SmallProducts (q : ℕ) : Prop :=
  ∃ s : ℕ, ∀ ε : ℝ, 0 < ε → ∃ᶠ j in atTop, ∀ i, s ≤ i → i < j →
    ∀ N : ℕ, ∃ n ≥ N, ∃ m ≥ N, eighth L X n i * eighth L X m j ^ q ≤
      ε * discount q ^ (j-(i+1)) * (lag L X n 1 * lag L X m 1 ^ q)

theorem SmallProducts.excludes (h : SmallProducts L X q) : ¬ Persistent L X q := by
  rintro p
  obtain ⟨c,hc,t⟩ := Persistent.product L X p
  obtain ⟨s,k⟩ := h
  obtain ⟨j,a,i,b,d,N,u⟩ := ((k c hc).and_eventually (t s)).exists
  obtain ⟨n,x,m,y,z⟩ := a i b d N
  exact (u n x m y).not_ge z

def Dips : Prop :=
  (∃ B : ℝ, 0 < B ∧ ∀ᶠ j in atTop, ∃ᶠ n in atTop,
    eighth L X n j ≤ B * lag L X n 1) ∧
  ∀ ε : ℝ, 0 < ε → ∃ᶠ j in atTop, ∃ᶠ n in atTop,
    eighth L X n j ≤ ε * lag L X n 1

theorem Persistent.comparison (h : Persistent L X q) :
    ∃ (b : ℕ → ℝ) (c : ℝ), (∀ i, 0 ≤ b i) ∧ 0 < c ∧
      (∀ᶠ j in atTop, ∀ B : ℝ, (∃ᶠ n in atTop,
        eighth L X n j ≤ B * lag L X n 1) → b j < B) ∧
      ∀ s : ℕ, ∀ᶠ j in atTop, ∃ i, s ≤ i ∧ i < j ∧
        c * discount q ^ (j-(i+1)) ≤ b i * b j ^ q := by
  obtain ⟨b,c,bp,cp,r,t⟩ := h
  refine ⟨b,c,bp,cp,?_,t⟩
  filter_upwards [r] with j hj
  intro B f
  obtain ⟨n,u,v,w⟩ := (f.and_eventually (hj.and (anchor_nn L X))).exists
  exact lt_of_not_ge fun l => (v.trans_le u).not_ge (mul_le_mul_of_nonneg_right l w)

theorem Dips.excludes (h : Dips L X) : ¬ Persistent L X 1 := by
  intro p
  obtain ⟨b,c,bp,cp,r,t⟩ := Persistent.comparison L X p
  obtain ⟨⟨B,hB,g⟩,d⟩ := h
  obtain ⟨s,f⟩ := eventually_atTop.1 (r.and g)
  obtain ⟨j,k,hj,i,u,_,v⟩ :=
    ((d (c/B) (by positivity)).and_eventually (r.and (t s))).exists
  have a := (f i u).1 B (f i u).2
  have l := (lt_div_iff₀ hB).mp (hj _ k)
  rw [pow_one] at v
  have y := le_mul_of_one_le_right cp.le
    (one_le_pow₀ (discount_gt (q:=1) one_pos).le (n:=j-(i+1)))
  exact l.not_ge ((y.trans v).trans (by
    rw [mul_comm]
    exact mul_le_mul_of_nonneg_left a.le (bp j)))

#print axioms SmallProducts.excludes
#print axioms Persistent.comparison
#print axioms Dips.excludes
end ObliqueWilson.Time.Shear.Probe.LocalTime.Endpoint
