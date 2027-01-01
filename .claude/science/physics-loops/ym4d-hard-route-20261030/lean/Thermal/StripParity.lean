import Thermal.StripColumn

namespace GapChain.Thermal
open Wilson MeasureTheory
noncomputable section
variable {N : Sides} {r d : ℕ} {o : Fin (N 0)}

def stripParity (c : StripKey N) := (c.2.1.val+c.2.2.val)%2

def stripKeys (N : Sides) : Finset (StripKey N) :=
  Finset.univ.filter fun c => stripParity (N := N) c = 0

def stripGrid (N : Sides) := (stripKeys N).biUnion (stripColumn (N := N))

theorem strip_grid_mem (x : Site N) :
    x ∈ stripGrid N ↔ ((x 2).val+(x 3).val)%2 = 0 := by
  unfold stripGrid
  simp only [Finset.mem_biUnion,strip_column_mem]
  rw [show (∃ i ∈ stripKeys N, stripKey x = i) ↔ stripKey x ∈ stripKeys N from
    ⟨by rintro ⟨_,h,rfl⟩; exact h, fun h => ⟨_,h,rfl⟩⟩]
  exact ⟨fun h => (Finset.mem_filter.mp h).2,
    fun h => Finset.mem_filter.mpr ⟨Finset.mem_univ _,h⟩⟩

theorem strip_even_rotate {n : ℕ} (hn : n%2 = 0) (t : Fin n) :
    (finRotate _ t).val%2 ≠ t.val%2 := by
  by_cases h : t.val+1 < n
  · rw [turn_no_wrap t h]
    omega
  cases n with
  | zero => exact t.elim0
  | succ n =>
    have he : t = Fin.last n := Fin.ext (by simp; omega)
    rw [he,finRotate_last]
    simp only [Fin.val_zero,Fin.val_last]
    omega

theorem strip_grid_step (h₂ : N 2 % 2 = 0) (h₃ : N 3 % 2 = 0)
    (x : Site N) {j : Dir} (hj : j = 2 ∨ j = 3) :
    step x j ∈ stripGrid N ↔ x ∉ stripGrid N := by
  rw [strip_grid_mem,strip_grid_mem]
  have par (a b : ℕ) : (a+b)%2 = 0 ↔ a%2 = b%2 := by
    rw [Nat.add_mod]
    omega
  have flip {a b c : ℕ} (ha : a < 2) (hb : b < 2) (hc : c < 2)
      (h : a ≠ b) : a = c ↔ b ≠ c := by omega
  simp only [par]
  rcases hj with rfl|rfl
  · have he := strip_even_rotate h₂ (x 2)
    simp only [step,if_neg (show (3:Dir) ≠ 2 by decide)]
    exact flip (Nat.mod_lt _ (by decide)) (Nat.mod_lt _ (by decide)) (Nat.mod_lt _ (by decide)) he
  have he := strip_even_rotate h₃ (x 3)
  simp only [step,if_neg (show (2:Dir) ≠ 3 by decide)]
  rw [eq_comm,show (x 2).val%2 = (x 3).val%2 ↔ (x 3).val%2 = (x 2).val%2 from eq_comm]
  exact flip (Nat.mod_lt _ (by decide)) (Nat.mod_lt _ (by decide)) (Nat.mod_lt _ (by decide)) he

theorem strip_grid_disjoint (h₂ : N 2 % 2 = 0) (h₃ : N 3 % 2 = 0)
    {u v : StripKey N} (hu : u ∈ stripKeys N) (hv : v ∈ stripKeys N) (hne : u ≠ v) :
    stripApart (stripColumn (N := N) u) (stripColumn (N := N) v) := by
  intro x j hj
  have diff (y : Site N) (hy : y ∈ stripColumn u) (hz : y ∈ stripColumn v) : False :=
    hne (((strip_column_mem ..).mp hy).symm.trans ((strip_column_mem ..).mp hz))
  by_cases he : j = 0
  · have eq : stripKey (step x j) = stripKey x := by subst j; simp [stripKey,step]
    simp only [strip_column_mem,eq,and_self]
    exact or_iff_not_imp_left.mpr fun h => fun hv => h (fun hu => hne (hu.symm.trans hv))
  have hx := strip_grid_step h₂ h₃ x (j := j) (by fin_cases j <;> first | decide | contradiction)
  have a {y : Site N} (hy : y ∈ stripColumn u) : y ∈ stripGrid N :=
    Finset.mem_biUnion.mpr ⟨_,hu,hy⟩
  have b {y : Site N} (hy : y ∈ stripColumn v) : y ∈ stripGrid N :=
    Finset.mem_biUnion.mpr ⟨_,hv,hy⟩
  by_cases h : x ∈ stripColumn u
  · exact Or.inr ⟨diff x h,fun k => hx.mp (b k) (a h)⟩
  by_cases k : step x j ∈ stripColumn u
  · exact Or.inr ⟨fun t => hx.mp (a k) (b t),diff _ k⟩
  exact Or.inl ⟨h,k⟩

#print axioms strip_grid_mem
#print axioms strip_even_rotate
#print axioms strip_grid_step
#print axioms strip_grid_disjoint
end
end GapChain.Thermal
