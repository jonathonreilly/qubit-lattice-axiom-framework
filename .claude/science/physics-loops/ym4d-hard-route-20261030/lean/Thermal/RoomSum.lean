import Thermal.RoomEnergy

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {ι : Type} {k r d : ℕ} {o : Fin (N 0)}
variable {C : Rooms N ι k} {X Y : Config N}
variable [DecidableEq ι]

def roomFactor (k : ℕ) : ℝ := 2*k*(k+1)

/-- Charge a family of discrepancies to a nonnegative function
on a block. At every step the translation is injective. -/
theorem room_stack {A : Finset (Site N)} {i : Dir} {u : Site N → ℕ}
    {F G : Site N → ℝ} {P : Site N → Prop} (hg : ∀ x, 0 ≤ G x)
    (hz : ∀ x ∈ A, ¬ P x → F x = 0)
    (hn : ∀ x ∈ A, P x → step x i ∈ A ∧ u (step x i) < u x)
    (hf : ∀ x ∈ A, P x → ∀ t : ℝ, 0 ≤ t →
      t * F x ≤ (t+1) * F (step x i) + 2*t*(t+1)*G x)
    (n : ℕ) (s : Finset (Site N)) (hs : s ⊆ A) (hr : ∀ x ∈ s, u x ≤ n) :
    ∑ x ∈ s, F x ≤ roomFactor n * ∑ x ∈ A, G x := by
  classical
  induction n generalizing s with
  | zero =>
    have he (x) (hx : x ∈ s) : F x = 0 :=
      hz x (hs hx) fun hp => ((hn x (hs hx) hp).2.trans_le (hr x hx)).not_ge (Nat.zero_le _)
    rw [Finset.sum_eq_zero he]
    simp [roomFactor]
  | succ n ih =>
    let B := s.filter P
    let f := stepBijection N i
    have ha : B ⊆ A := (Finset.filter_subset _ _).trans hs
    have he : ∑ x ∈ B, F x = ∑ x ∈ s, F x := by
      refine Finset.sum_subset (Finset.filter_subset _ _) fun x hx h => hz x (hs hx) ?_
      exact fun hp => h (Finset.mem_filter.mpr ⟨hx,hp⟩)
    have ht : B.image f ⊆ A := by
      intro _ hy
      obtain ⟨x,hx,rfl⟩ := Finset.mem_image.mp hy
      exact (hn x (ha hx) (Finset.mem_filter.mp hx).2).1
    have hl (y) (hy : y ∈ B.image f) : u y ≤ n := by
      obtain ⟨x,hx,rfl⟩ := Finset.mem_image.mp hy
      exact Nat.le_of_lt_succ ((hn x (ha hx) (Finset.mem_filter.mp hx).2).2.trans_le
        (hr x (Finset.mem_filter.mp hx).1))
    have hh := ih _ ht hl
    rw [Finset.sum_image f.injective.injOn] at hh
    let t : ℝ := n+1
    have hp : 0 < t := by unfold t; positivity
    have hm := Finset.sum_le_sum (s := B) fun x hx =>
      hf x (ha hx) (Finset.mem_filter.mp hx).2 t hp.le
    rw [← Finset.mul_sum,Finset.sum_add_distrib,← Finset.mul_sum,← Finset.mul_sum,he] at hm
    have hu := Finset.sum_le_sum_of_subset_of_nonneg ha (f := G) (fun x _ _ => hg x)
    apply le_of_mul_le_mul_left _ hp
    refine hm.trans ((add_le_add (mul_le_mul_of_nonneg_left hh (by positivity : 0 ≤ t+1))
      (mul_le_mul_of_nonneg_left hu (by positivity : 0 ≤ 2*t*(t+1)))).trans_eq ?_)
    unfold t roomFactor
    push_cast
    ring

theorem room_stay {x : Site N} {i : Dir} {b : ι} (hx : x ∈ roomSites C o r d b)
    (hi : i ≠ 0) (hk : C.key (step x i) = C.key x) : step x i ∈ roomSites C o r d b := by
  rw [room_sites,hk,ribbon_height_space o x i hi]
  exact room_sites.mp hx

theorem room_transverse (h : roomAgree C o r d X Y) (b : ι) {j : Dir} (hj : 1 < j) :
    ∑ x ∈ roomSites C o r d b, roomDist X Y j x ≤
      roomFactor k * ∑ x ∈ roomSites C o r d b, roomPay X Y x := by
  refine room_stack (i := 1) (u := fun x => C.depth x 1) (P := fun x => roomActive C.rank x j)
    (fun _ => room_pay_nn ..) (fun _ hx => room_zero h hx) ?_
    (fun _ hx hp _ ht => room_next h hx hj hp ht) k _ (Finset.Subset.refl _) (fun x _ => C.small x 1)
  intro x hx hp
  obtain ⟨he,hr,_⟩ := C.across x j hj hp
  exact ⟨room_stay hx (by decide) he,hr⟩

#print axioms room_stack
#print axioms room_stay
#print axioms room_transverse
end
end GapChain.Thermal
