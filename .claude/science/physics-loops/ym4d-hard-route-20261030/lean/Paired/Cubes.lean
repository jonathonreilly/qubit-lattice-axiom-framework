import Limit

open Filter MeasureTheory Module
open scoped Topology InnerProductSpace NNReal ComplexConjugate
open YangMills YangMills.Construction
open SeparatedTuples ReflectionPositivity.TupleForm ReflectionPositivity.Reconstruction
open ReflectionPositivity.LatticeScalarProduct
open HilbertSpaceBasics LimitTheorem TheStatementsProvedTogether
open GapChain TorusRedraw.Transfer TorusRedraw.Fixed Excitation SpatialRank

namespace Paired
noncomputable section

abbrev Cube (n : ℕ) := Fin 3 → Fin n

def coords {n : ℕ} (v : Cube n) : Site := fun d => ((v d).val : ℤ)

theorem coords_injective {n : ℕ} : Function.Injective (coords (n := n)) := by
  intro x y h
  funext d
  apply Fin.ext
  have he := congrFun h d
  unfold coords at he
  exact_mod_cast he

theorem volume (n : ℕ) : Fintype.card (Cube n) = n^3 := by
  simp [Cube]

theorem boundary {m a : ℕ} (hm : 0 < m) (ha : 0 < a) :
    ∃ N : ℕ, 2 * (m*N+a)^3 < 2 * (m*N)^3 + N^3 := by
  let N := 16 * m^2 * a
  have hp : 0 < N := by unfold N; positivity
  have h : a ≤ m*N := (Nat.le_mul_of_pos_left a (show 0 < 16*m^2 by positivity)).trans
    (Nat.le_mul_of_pos_left N hm)
  refine ⟨N,?_⟩
  calc
    _ = 2*(m*N)^3 + 6*(m*N)^2*a + 6*(m*N)*a*a + 2*a*a*a := by ring
    _ ≤ 2*(m*N)^3 + 6*(m*N)^2*a + 6*(m*N)*(m*N)*a + 2*(m*N)*(m*N)*a := by
      gcongr
    _ = 2*(m*N)^3 + 14*m^2*a*N^2 := by ring
    _ < 2*(m*N)^3 + 16*m^2*a*N^2 := by gcongr; norm_num
    _ = _ := by unfold N; ring

/-- J indexes the translates of the stencil, K the containing fine box
and L the coarse grid. -/
def Fits {I : Type} (s : I → Site) (m : ℕ) (J K L : Type)
    [Fintype J] [Fintype K] [Fintype L] :=
  ∃ (t : J → Site) (p : K → Site) (a : L → Site) (f : J → I → K) (g : L → K),
    Function.Injective t ∧ Function.Injective a ∧
    (∀ j i, p (f j i) = t j + s i) ∧ (∀ l, p (g l) = m • a l) ∧
    2 * Fintype.card K < 2 * Fintype.card J + Fintype.card L

theorem cubes {I : Type} [Fintype I] (s : I → Site) {m : ℕ} (hm : 0 < m) :
    ∃ n k N : ℕ, Fits s m (Cube n) (Cube k) (Cube N) := by
  let B (v : I × Fin 3) := (s v.1 v.2).natAbs
  let R := Finset.univ.sup B + 1
  have hb (i d) : -(R:ℤ) ≤ s i d ∧ s i d ≤ R := by
    have h : (s i d).natAbs < R :=
      Nat.lt_succ_of_le (Finset.le_sup (f := B) (Finset.mem_univ (i,d)))
    omega
  obtain ⟨N,hN⟩ := boundary hm (show 0 < 2*R by unfold R; positivity)
  let n := m*N
  let p (u : Cube (n+2*R)) : Site := fun d => coords u d - R
  have ht (x : Site) (h : ∀ d, -(R:ℤ) ≤ x d ∧ x d < (n:ℤ)+R) :
      ∃ u, p u = x := by
    refine ⟨fun d => ⟨(x d + R).toNat, by have := h d; omega⟩,?_⟩
    funext d
    change (((x d + R).toNat : ℤ) - R) = x d
    have := h d
    omega
  have h₁ (j : Cube n) (i : I) : ∃ u, p u = coords j + s i := by
    apply ht
    intro d
    change -(R:ℤ) ≤ ((j d).val : ℤ) + s i d ∧ ((j d).val : ℤ) + s i d < (n:ℤ)+R
    have := hb i d
    have := (j d).isLt
    omega
  have h₂ (l : Cube N) : ∃ u, p u = m • coords l := by
    apply ht
    intro d
    have hl : m*(l d).val < n := Nat.mul_lt_mul_of_pos_left (l d).isLt hm
    simp only [Pi.smul_apply,coords,nsmul_eq_mul]
    have he : (m:ℤ) * (l d).val < n := by exact_mod_cast hl
    omega
  choose f hf using h₁
  choose g hg using h₂
  refine ⟨n,n+2*R,N,coords,p,coords,f,g,coords_injective,coords_injective,hf,hg,?_⟩
  simpa only [volume] using hN

#print axioms coords_injective
#print axioms volume
#print axioms boundary
#print axioms cubes
end
end Paired
