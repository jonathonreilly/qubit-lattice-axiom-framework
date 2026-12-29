import WilsonFaces
import WilsonIntegrate

/-!
The exchange identity survives integrating out every layer except
the chosen separators. The proof works on a product of two Haar
integration domains with different fixed data.
-/
noncomputable section
open MeasureTheory YangMills.Wilson
namespace ObliqueWilson.Fold

variable {N : ℕ} {G : GaugeModel} (d : Depth N)

private theorem local_block {A C : Field G N} (x : Site N) (a b : Fin 4)
    (h : a < b) (S : ℕ → Prop) (agree : ∀ y, S (d.r y) → C y = A y)
    (hx : S (d.r x)) (ha : S (d.r (x+Pi.single a 1))) (hb : S (d.r (x+Pi.single b 1))) :
    block C ⟨(x,a,b),h⟩ = block A ⟨(x,a,b),h⟩ := by
  have mir (y : Site N) (hy : S (d.r y)) : C (mirror y) = A (mirror y) :=
    agree _ (by rwa [d.stable])
  simp only [block,energy,turn,agree _ hx,agree _ ha,agree _ hb,mir _ hx,mir _ ha,mir _ hb]

theorem inside_outside (j : ℕ) (x : Site N) (a b : Fin 4) :
    (d.r x ≤ j ∧ d.r (x+Pi.single a 1) ≤ j ∧ d.r (x+Pi.single b 1) ≤ j) ∨
    (j ≤ d.r x ∧ j ≤ d.r (x+Pi.single a 1) ∧ j ≤ d.r (x+Pi.single b 1)) := by
  have ha := d.near x a
  have hb := d.near x b
  have ab := d.face x a b
  have ba := d.face x b a
  omega

variable [NeZero N]

/-- Turn both interiors, exchange both exteriors. On the common
separator the two descriptions must give the same fields. -/
theorem splice (symm : SymmTrace G) (j : ℕ) (A B C D : Field G N)
    (cin : ∀ y, d.r y ≤ j → C y = turn A y)
    (din : ∀ y, d.r y ≤ j → D y = turn B y)
    (cout : ∀ y, j ≤ d.r y → C y = B y)
    (dout : ∀ y, j ≤ d.r y → D y = A y) :
    action G C + action G D = action G A + action G B := by
  have loc (p : Face N) : block C p + block D p = block A p + block B p := by
    obtain ⟨⟨x,a,b⟩,h⟩ := p
    rcases inside_outside d j x a b with ⟨hx,ha,hb⟩|⟨hx,ha,hb⟩
    · rw [local_block d x a b h (· ≤ j) cin hx ha hb,
        local_block d x a b h (· ≤ j) din hx ha hb]
      simp only [block,turn_turn,add_comm (energy G (turn A) _),add_comm (energy G (turn B) _)]
    · rw [local_block d x a b h (j ≤ ·) cout hx ha hb,
        local_block d x a b h (j ≤ ·) dout hx ha hb, add_comm]
  have tot := Finset.sum_congr (show (Finset.univ : Finset (Face N)) = Finset.univ from rfl)
    (fun p _ => loc p)
  simp only [Finset.sum_add_distrib,action_block symm] at tot
  linarith

def recouple (j : ℕ) (V W : Field G N) :=
  sew d (fun k => decide (k ≤ j)) (flip d j V) W

theorem recouple_int (j : ℕ) (f : Field G N × Field G N → ℝ) :
    (∫ p, f (recouple d j p.1 p.2,recouple d j p.2 p.1) ∂(base G N).prod (base G N)) =
    ∫ p, f p ∂(base G N).prod (base G N) := by
  have hf := flip_pres (G := G) d j
  let e : Field G N ≃ᵐ Field G N :=
    ⟨⟨flip d j,flip d j,flip_flip d j,flip_flip d j⟩,hf.measurable,hf.measurable⟩
  have ht : MeasurePreserving (e.prodCongr e) ((base G N).prod (base G N))
      ((base G N).prod (base G N)) := hf.prod hf
  let k := fun n : ℕ => decide (n ≤ j)
  rw [← exchange_int d k f,← ht.integral_comp' (fun p => f (exchange d k p))]
  apply integral_congr_ae
  filter_upwards with p
  have aux (U V : Field G N) : recouple d j U V = sew d k (flip d j U) (flip d j V) := by
    funext x
    by_cases h : d.r x ≤ j <;> simp [recouple,sew,k,h,flip]
  change f _ = f (sew d k (flip d j p.1) (flip d j p.2),sew d k (flip d j p.2) (flip d j p.1))
  rw [aux,aux]

variable (K : ℕ → Bool)

theorem action_join (symm : SymmTrace G) {i j : ℕ} (h : i < j) (hk : K j)
    (U V W : Field G N) :
    action G (sew d K (flip d i U) (recouple d j V W)) +
    action G (sew d K (flip d j U) (recouple d j W V)) =
    action G (sew d K (flip d i (flip d j U)) V) + action G (sew d K U W) := by
  apply splice d symm j
  · intro y hy
    funext a
    by_cases e : d.r y ≤ i <;> cases b : K (d.r y) <;>
      simp [sew,recouple,flip,turn,d.stable,e,hy,b]
  · intro y hy
    funext a
    cases b : K (d.r y) <;> simp [sew,recouple,flip,turn,d.stable,hy,b]
  · intro y hy
    have t : ¬d.r y ≤ i := by omega
    rcases hy.eq_or_lt with e|e
    · simp [sew,not_le.mpr h,flip,← e,hk]
    · simp [sew,recouple,t,flip,not_le.mpr e]
  · intro y hy
    have t : ¬d.r y ≤ i := by omega
    rcases hy.eq_or_lt with e|e
    · simp [sew,not_le.mpr h,flip,← e,hk]
    · simp [sew,recouple,t,flip,not_le.mpr e]

def weight (β : ℝ) (U : Field G N) := Real.exp (-β * action G U)

theorem marginal_flat (symm : SymmTrace G) {i j : ℕ} (h : i < j) (hk : K j)
    (β : ℝ) (U : Field G N) :
    marginal d K (weight β) (flip d i (flip d j U)) * marginal d K (weight β) U =
      marginal d K (weight β) (flip d i U) * marginal d K (weight β) (flip d j U) := by
  let g := fun (X V : Field G N) => weight β (sew d K X V)
  unfold marginal
  rw [← integral_prod_mul (g (flip d i (flip d j U))) (g U),
      ← integral_prod_mul (g (flip d i U)) (g (flip d j U)),
      ← recouple_int d j (fun p => g (flip d i U) p.1 * g (flip d j U) p.2)]
  apply integral_congr_ae
  filter_upwards with p
  simp only [g,weight,← Real.exp_add,← mul_add,action_join d K symm h hk]

#print axioms splice
#print axioms marginal_flat
end ObliqueWilson.Fold
