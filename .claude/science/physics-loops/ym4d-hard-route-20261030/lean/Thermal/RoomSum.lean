import Thermal.RoomEnergy

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {ι : Type} {k r d : ℕ} {o : Fin (N 0)}
variable {C : Rooms N ι k} {X Y : Config N}
variable [DecidableEq ι]

def roomFactor (k : ℕ) : ℝ := 2*k*(k+1)

/-- Charge every transverse link to a stack of spatial plaquettes.
The multiplicity bound uses injectivity of translation at each step. -/
theorem room_stack (h : roomAgree C o r d X Y) (b : ι) {j : Dir} (hj : 1 < j)
    (n : ℕ) (s : Finset (Site N)) (hs : s ⊆ roomSites C o r d b)
    (hr : ∀ x ∈ s, C.rank x ≤ n) :
    ∑ x ∈ s, roomDist X Y j x ≤ roomFactor n * ∑ x ∈ roomSites C o r d b, roomPay X Y x := by
  induction n generalizing s with
  | zero =>
    have he (x) (hx : x ∈ s) : roomDist X Y j x = 0 :=
      room_zero h (room_sites.mp (hs hx)).2.1 (room_sites.mp (hs hx)).2.2
        (Or.inl (Nat.eq_zero_of_le_zero (hr x hx)))
    rw [Finset.sum_eq_zero he]
    simp [roomFactor]
  | succ n ih =>
    let A := s.filter fun x => C.rank x ≠ 0
    let F := stepBijection N 1
    have ha : A ⊆ roomSites C o r d b := (Finset.filter_subset _ _).trans hs
    have he : ∑ x ∈ A, roomDist X Y j x = ∑ x ∈ s, roomDist X Y j x := by
      refine Finset.sum_subset (Finset.filter_subset _ _) fun x hx hn =>
        room_zero h (room_sites.mp (hs hx)).2.1 (room_sites.mp (hs hx)).2.2 (Or.inl ?_)
      exact not_not.mp fun hh => hn (Finset.mem_filter.mpr ⟨hx,hh⟩)
    have ht : A.image F ⊆ roomSites C o r d b := by
      intro _ hy
      obtain ⟨x,hx,rfl⟩ := Finset.mem_image.mp hy
      change step x 1 ∈ _
      rw [room_sites,(C.ahead x (Finset.mem_filter.mp hx).2).1,ribbon_height_space o x 1 (by decide)]
      exact room_sites.mp (ha hx)
    have hl (y) (hy : y ∈ A.image F) : C.rank y ≤ n := by
      obtain ⟨x,hx,rfl⟩ := Finset.mem_image.mp hy
      exact Nat.le_of_lt_succ ((C.ahead x (Finset.mem_filter.mp hx).2).2.trans_le
        (hr x (Finset.mem_filter.mp hx).1))
    have hh := ih _ ht hl
    rw [Finset.sum_image F.injective.injOn] at hh
    let t : ℝ := n+1
    have hp : 0 < t := by unfold t; positivity
    have hm := Finset.sum_le_sum (s := A) fun x hx => room_next h (ha hx) hj hp.le
    rw [← Finset.mul_sum,Finset.sum_add_distrib,← Finset.mul_sum,← Finset.mul_sum,he] at hm
    have hu := Finset.sum_le_sum_of_subset_of_nonneg ha (f := roomPay X Y)
      (fun _ _ _ => room_pay_nn ..)
    apply le_of_mul_le_mul_left _ hp
    refine hm.trans ((add_le_add (mul_le_mul_of_nonneg_left hh (by positivity : 0 ≤ t+1))
      (mul_le_mul_of_nonneg_left hu (by positivity : 0 ≤ 2*t*(t+1)))).trans_eq ?_)
    unfold t roomFactor
    push_cast
    ring

theorem room_all_dist (h : roomAgree C o r d X Y) (b : ι) {j : Dir} (hj : 0 < j) :
    ∑ x ∈ roomSites C o r d b, roomDist X Y j x ≤
      roomFactor k * ∑ x ∈ roomSites C o r d b, roomPay X Y x := by
  by_cases he : j = 1
  · rw [Finset.sum_eq_zero (fun x hx =>
      room_zero h (room_sites.mp hx).2.1 (room_sites.mp hx).2.2 (Or.inr he))]
    exact mul_nonneg (by unfold roomFactor; positivity) (Finset.sum_nonneg fun _ _ => room_pay_nn ..)
  exact room_stack h b (j := j) (by revert hj he; fin_cases j <;> decide) k _ (Finset.Subset.refl _) (fun x _ => C.bound x)

#print axioms room_stack
#print axioms room_all_dist
end
end GapChain.Thermal
