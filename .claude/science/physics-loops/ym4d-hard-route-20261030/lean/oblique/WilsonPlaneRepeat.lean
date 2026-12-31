import WilsonPlaneJoin

/-!
A uniform improvement in a double strip must fit in the difference
between the short entropy slope and the full free energy slope.
-/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.Information.Junction
open Fold Wave Split Strip

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)

def earns (t : ℕ) (z : ℝ) :=
  ∀ L A B : Slab N, L.a = A.a → L.b = B.b → ∀ e : A.b = B.a,
    A.b = A.a+t → B.b = B.a+t →
    ∀ g : Obs G N, (one N L.b).reads g → (∀ U, 0 < g U) →
      ∃ v h : Obs G N, admissible ct β L g v ∧ (∀ U, 0 < v U) ∧
        (∀ U, h U ≤ Real.log (v U)) ∧ z ≤ trial (cut A B e) ct β h

theorem strips {t : ℕ} {z : ℝ} (ht : 2 ≤ t) (d : earns (N:=N) ct β t z)
    (q : ℕ) (hq : 0 < q) (L : Slab N) (wide : L.b = L.a+q*(2*t))
    (g : Obs G N) (hg : (one N L.b).reads g) (pg : ∀ U, 0 < g U) :
    fee ct β L g + q*z ≤ 2*q * rise ct β N t := by
  have base (J : Slab N) (w : J.b = J.a+2*t)
      (f : Obs G N) (hf : (one N J.b).reads f) (pf : ∀ U, 0 < f U) :
      fee ct β J f + z ≤ rise ct β N t + rise ct β N t := by
    have := J.left
    have := J.right
    let A : Slab N := ⟨J.a,J.a+t,J.left,by omega,by omega⟩
    let B : Slab N := ⟨J.a+t,J.b,by omega,by omega,J.right⟩
    obtain ⟨v,h,ok,pos,lo,b⟩ := d J A B rfl rfl rfl rfl
      (show J.b = J.a+t+t by omega) f hf pf
    have a := cost_join ct β J A B rfl rfl rfl hf pf v h ok pos lo
    rw [show A.b-A.a=t by simp [A],show B.b-B.a=t by simp only [B]; omega] at a
    exact (add_le_add le_rfl b).trans a
  induction q, hq using Nat.le_induction generalizing L g with
  | base =>
    norm_num at wide ⊢
    linarith only [base L wide g hg pg]
  | succ q hq ih =>
    rw [Nat.succ_mul] at wide
    have := L.left
    have := L.right
    have k := Nat.mul_le_mul_right (2*t) hq
    let A : Slab N := ⟨L.a,L.a+q*(2*t),L.left,by omega,by omega⟩
    let B : Slab N := ⟨L.a+q*(2*t),L.b,by omega,by omega,L.right⟩
    have a := ih A rfl (send ct β B g) ((one N B.a).reads_avg _) (positive ct β B pg)
    have b := base B (by simp only [B]; omega) g hg pg
    rw [fee_join ct β L A B rfl rfl rfl hg,Nat.cast_succ]
    linarith only [a,b]

theorem repeated (s : SymmTrace G) (cy : Cyclic G) (p : Partition N)
    {t q : ℕ} {z : ℝ} (ht : 2 ≤ t) (d : earns (N:=N) ct β t z) (hq : 0 < q)
    (wide : p.H = q*(2*t)) :
    q*z ≤ 2*q * slack ct β p t := by
  let := probability (N := N) G ct β
  have w := p.opp
  have op : p.L.opposed := by
    unfold Slab.opposed
    have := p.per
    omega
  have a := terminal ct β p.L op s cy
  have b := initial (N:=N) ct β p.L.b (by have := p.L.right; omega)
  have k := strips ct β ht d q hq p.L (by rw [w,wide]) _ (root_kept ct β _) (root_pos ct β _)
  have h := full ct β p
  rw [wide,Nat.cast_mul,Nat.cast_mul,Nat.cast_ofNat] at h
  unfold fee at k
  unfold slack
  linarith only [a,b,k,h,half ct β p]

#print axioms strips
#print axioms repeated
end ObliqueWilson.Time.Information.Junction
