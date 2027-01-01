import Mathlib

namespace GapChain.Thermal
noncomputable section

variable {I : Type*} {m : ℕ}

abbrev CircleIndex (m : ℕ) := Fin (m+1+(m+1))

def joinWord (A B : Fin m → I) (a b : I) : CircleIndex m → I :=
  Fin.addCases (Fin.snoc A a) (Fin.snoc (fun i => B i.rev) b)

theorem split_word (w : CircleIndex m → I) :
    ∃ (A B : Fin m → I) (a b : I), w = joinWord A B a b := by
  let f (i : Fin (m+1)) := w (Fin.castAdd (m+1) i)
  let g (i : Fin (m+1)) := w (Fin.natAdd (m+1) i)
  refine ⟨fun i => f i.castSucc,fun i => g i.rev.castSucc,f (Fin.last m),g (Fin.last m),?_⟩
  funext i
  cases i using Fin.addCases with
  | left i =>
    cases i using Fin.lastCases <;> simp [joinWord,f]
  | right i =>
    cases i using Fin.lastCases <;> simp only [joinWord,Fin.addCases_right,Fin.snoc_last,
      Fin.snoc_castSucc,Fin.rev_rev,g]

theorem word_size (d : I → ℕ) (A B : Fin m → I) (a b : I) :
    ∑ i, d (joinWord A B a b i) = (∑ i, d (A i)) + d a + ((∑ i, d (B i)) + d b) := by
  rw [Fin.sum_univ_add,Fin.sum_univ_castSucc,Fin.sum_univ_castSucc]
  simp only [joinWord,Fin.addCases_left,Fin.addCases_right,Fin.snoc_castSucc,Fin.snoc_last]
  rw [show ∑ i : Fin m, d (B i.rev) = ∑ i, d (B i) from
    Equiv.sum_comp (Fin.revPerm (n := m)) (fun i => d (B i))]

theorem word_maximum [Fintype I] (o : I) (d : I → ℕ) (hd : ∀ i, d i = 0 ↔ i = o)
    (F : (CircleIndex m → I) → ℝ)
    (hs : ∀ (w : CircleIndex m → I) (r : CircleIndex m), F (fun j => w (r+j)) = F w)
    (hr : ∀ (A B : Fin m → I) a b, 2 * F (joinWord A B a b) ≤
      F (joinWord A A o o) + F (joinWord B B o o)) (v : CircleIndex m → I) :
    F v ≤ F (fun _ => o) := by
  classical
  let D (w : CircleIndex m → I) := ∑ i, d (w i)
  obtain ⟨q,_,hq⟩ := Finset.univ.exists_max_image F
    ⟨v,Finset.mem_univ _⟩
  let S := Finset.univ.filter fun w => F w = F q
  have hqS : q ∈ S := Finset.mem_filter.mpr ⟨Finset.mem_univ _,rfl⟩
  obtain ⟨w,hw,hm⟩ := S.exists_min_image D ⟨q,hqS⟩
  have hw' : F w = F q := (Finset.mem_filter.mp hw).2
  have hmin (z) (hz : F z = F q) : D w ≤ D z :=
    hm z (Finset.mem_filter.mpr ⟨Finset.mem_univ _,hz⟩)
  have hzero (r : CircleIndex m) : w (r + Fin.natAdd (m+1) (Fin.last m)) = o := by
    obtain ⟨A,B,a,b,h⟩ := split_word (fun i => w (r+i))
    have hs' : F (joinWord A B a b) = F q := by rw [← h,hs,hw']
    have hD : D (joinWord A B a b) = D w := by
      rw [← h]
      exact Equiv.sum_comp (Equiv.addLeft r) (fun i => d (w i))
    have ha := hq (joinWord A A o o) (Finset.mem_univ _)
    have hb := hq (joinWord B B o o) (Finset.mem_univ _)
    have hh := hr A B a b
    have hA := hmin (joinWord A A o o) (by linarith only [hh,ha,hb,hs'])
    have hB := hmin (joinWord B B o o) (by linarith only [hh,ha,hb,hs'])
    rw [← hD] at hA hB
    simp only [D,word_size,(hd o).mpr rfl] at hA hB
    have hb0 : b = o := (hd b).mp (by omega)
    have hx := congrFun h (Fin.natAdd (m+1) (Fin.last m))
    simpa only [joinWord,Fin.addCases_right,Fin.snoc_last,hb0] using hx
  have he : w = (fun _ => o) := by
    funext i
    simpa using hzero (i - Fin.natAdd (m+1) (Fin.last m))
  rw [← he,hw']
  exact hq v (Finset.mem_univ _)

#print axioms split_word
#print axioms word_size
#print axioms word_maximum
end
end GapChain.Thermal
