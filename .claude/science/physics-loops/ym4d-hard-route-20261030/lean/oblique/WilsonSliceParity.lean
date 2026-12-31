import WilsonSliceBetween

/-!
Compare an even block with profiles of the required parity.
Shift the start by two sites for even H or three for odd H.
The two normalizations combine before estimating the pairing.
-/
noncomputable section
open YangMills.Wilson MeasureTheory
namespace ObliqueWilson.Time.Transfer
open Fold Wave Split

variable {G : GaugeModel} {N : ℕ} [NeZero N] [SecondCountableTopology G.Carrier]
  (w : Shift N) (ct : Continuous G.normalizedRealTrace) (s : SymmTrace G) (cy : Cyclic G)
  (β : ℝ) {ρ : ℝ} {j k : ℕ}
  (p : 0 < ρ) (z : ρ^w.H = (Z G N β)⁻¹) (shift : w.a+2*j = w.b)
include s cy p z shift

theorem compare {i u d : ℕ} (dl : 2 ≤ d) (du : d ≤ 3)
    (l : 3 ≤ k) (h : space w.inner k) (fi : space w.inner i) (fu : space w.inner u)
    (x : 2*k+2*i = w.H+2*j+d) (y : 2*k+2*u+d = w.H+2*j) :
    hs (blockK ct β w.inner ρ k) =
      dot β (profile ct β w.inner ρ j false i) (profile ct β w.inner ρ j false u) := by
  have a := w.start
  have b := w.room
  have n := w.per
  have e : w.inner.b = w.H+w.a := rfl
  have f : w.inner.a = w.b := rfl
  have g : 0 < k ∧ space w.inner (0+k) := ⟨by omega,by simpa⟩
  let K := strip w.inner 0 k g.1 g.2
  have ka : K.a = w.inner.b := by simp [K,strip]
  have kb : K.b = w.inner.b+2*k := by simp [K,strip]
  let J : Slab N := ⟨K.a+d,K.b,by omega,by omega,K.right⟩
  let M : Slab N := ⟨K.a-d,K.b,by omega,by omega,K.right⟩
  have L : Complement (extend w.inner i fi) J :=
    ⟨w.a+k+i,by simp only [extend,J]; omega,by simp only [extend,J]; omega⟩
  have R : Complement (extend w.inner u fu) M :=
    ⟨w.a+k+u,by simp only [extend,M]; omega,by simp only [extend,M]; omega⟩
  have t := pull_scaled ct s cy β L R p z (j:=j) (k:=k) (by omega)
  rw [between ct s cy β w.inner.b J M K (by simp only [J,M]; omega)
    (by simp only [J]; omega) rfl rfl] at t
  rw [t,blockK,segment,dif_pos g,hs,hs,map_smul,interchange (_ • _),map_smul]
  simp only [K,smul_eq_mul,mul_assoc]

theorem parity_bound {B : ℝ} {m : ℕ} (l : 3 ≤ k)
    (h : space w.inner k) (hm : space w.inner m)
    (x : 2*k+3 ≤ w.H) (y : w.H+2*j+3 ≤ 2*k+2*m)
    (bound : ∀ i, j ≤ i → i ≤ m → mass β (profile ct β w.inner ρ j false i) ≤ B) :
    hs (blockK ct β w.inner ρ k) ≤ B := by
  let d := 2 + w.H % 2
  let i := (w.H+2*j+d-2*k)/2
  let u := (w.H+2*j-d-2*k)/2
  have a : 2 ≤ d := by unfold d; omega
  have b : d ≤ 3 := by unfold d; omega
  have r : 2*k+2*i = w.H+2*j+d := by unfold i d; omega
  have t : 2*k+2*u+d = w.H+2*j := by unfold u d; omega
  have fi : space w.inner i := by unfold space at *; omega
  have fu : space w.inner u := by unfold space at *; omega
  rw [compare w ct s cy β p z shift a b l h fi fu r t]
  let v := profile ct β w.inner ρ j false
  have nn := positive β (v i - v u)
  unfold mass at nn
  rw [map_sub,sym β (_-_) (v i),sym β (_-_) (v u),map_sub,map_sub,sym β (v u) (v i)] at nn
  have bi : dot β (v i) (v i) ≤ B := bound i (by omega) (by omega)
  have bu : dot β (v u) (v u) ≤ B := bound u (by omega) (by omega)
  change dot β (v i) (v u) ≤ B
  linarith only [nn,bi,bu]

#print axioms compare
#print axioms parity_bound
end ObliqueWilson.Time.Transfer
