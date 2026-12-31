import WilsonPlaneContrast

/-! The conditional price per origin can be made arbitrarily small.
Choose the patch, then the slab width and the lower bound on beta. -/
noncomputable section
open MeasureTheory YangMills.Wilson Finset
namespace ObliqueWilson.Time.SlabEnergy
open Fold Wave Information

variable {N : ℕ} [NeZero N] {G : GaugeModel} [SecondCountableTopology G.Carrier]
  (ct : Continuous G.normalizedRealTrace) (β : ℝ)

variable {a L : ℕ} (l : 2 ≤ a) (h : a+L < N)

include l h in
theorem size_bound (w : 1 ≤ L) :
    ((frame l h).I.card : ℝ) ≤ 2*(frame l h).S.card ∧
    (L:ℝ)*(frame l h).E.card ≤ 2*(frame l h).S.card := by
  have c := card_union_le (slab N a 1) (slab N (a+L) 1)
  rw [amount (by omega) (by omega),amount (by omega : 0 < a+L) (by omega)] at c
  simp only [frame,amount (by omega : 0 < a) (show a+(L+1) ≤ N by omega),
    amount (by omega : 0 < a) (show a+L ≤ N by omega)]
  constructor
  · exact_mod_cast (show (L+1) * Fintype.card (Spatial N) ≤ 2 * (L*Fintype.card (Spatial N)) by
      rw [← Nat.mul_assoc]
      exact Nat.mul_le_mul_right _ (by omega))
  have b := Nat.mul_le_mul_left L c
  rw [one_mul,← two_mul,Nat.mul_left_comm L 2] at b
  exact_mod_cast b

include l h in
theorem inhabited (w : 1 ≤ L) : (slab N a L).Nonempty := by
  let z : Spatial N := ⟨0,rfl⟩
  exact ⟨loc a z,mem.mpr (by rw [lag_loc z (by omega) (by omega : a < N)]; omega)⟩

omit [SecondCountableTopology G.Carrier] in
include l h in
theorem cheap (w : 1 ≤ L) {O : Set G.Carrier} {δ ε : ℝ}
    (dp : 0 ≤ δ) (ep : 0 < ε) (d : 96*δ ≤ ε) (width : 192 ≤ (L:ℝ)*ε)
    (cold : -(12*Real.log ((haar G).real O)) / β ≤ ε) :
    price β (frame l h) O δ ≤ (slab N a L).card * ε := by
  let F := frame l h
  obtain ⟨u,v⟩ := size_bound l h w
  have x : 48*F.I.card*δ ≤ (F.S.card:ℝ)*ε := by
    linarith only [mul_le_mul_of_nonneg_right u dp,mul_le_mul_of_nonneg_left d
      (Nat.cast_nonneg (frame l h).S.card)]
  have y : 96*(F.E.card:ℝ) ≤ (F.S.card:ℝ)*ε := by
    linarith only [mul_le_mul_of_nonneg_right v ep.le,mul_le_mul_of_nonneg_right width
      (Nat.cast_nonneg (frame l h).E.card)]
  change 16*F.I.card*δ + 32*F.E.card - F.S.card*(4*Real.log ((haar G).real O))/β ≤ F.S.card*ε
  have z := mul_le_mul_of_nonneg_left cold (Nat.cast_nonneg F.S.card)
  simp only [div_eq_mul_inv] at z ⊢
  linarith only [x,y,z]

omit [SecondCountableTopology G.Carrier] in
include ct in
theorem thresholds (unit : G.normalizedRealTrace 1 = 1) {ε : ℝ} (ep : 0 < ε) :
    ∃ (L : ℕ) (B : ℝ) (O : Set G.Carrier) (δ : ℝ),
    1 ≤ L ∧ IsOpen O ∧ 1 ∈ O ∧ Pressure.small G O δ ∧ 0 ≤ δ ∧
    ∀ β : ℝ, B ≤ β → 0 < β ∧ ∀ {N a : ℕ} [NeZero N] (l : 2 ≤ a) (h : a+L < N),
      price β (frame l h) O δ ≤ (slab N a L).card * ε := by
  obtain ⟨L,y⟩ := exists_nat_gt (192/ε)
  obtain ⟨O,o,e,s⟩ := Pressure.patch ct unit (show 0 < ε/96 by positivity)
  let x := -(12*Real.log ((haar G).real O))
  have w : 1 ≤ L := Nat.cast_pos (α:=ℝ) |>.mp (lt_trans (by positivity) y)
  refine ⟨L,max 1 (x/ε),O,ε/96,w,o,e,s,by positivity,?_⟩
  intro β b
  obtain ⟨p,d⟩ := max_le_iff.mp b
  have bp : 0 < β := by linarith
  refine ⟨bp,fun l h => cheap β l h w (by positivity) ep (by linarith)
    ((div_lt_iff₀ ep).mp y).le ?_⟩
  apply (div_le_iff₀ bp).mpr
  rw [mul_comm ε β]
  exact (div_le_iff₀ ep).mp d

#print axioms size_bound
#print axioms cheap
#print axioms thresholds
end ObliqueWilson.Time.SlabEnergy
