import Thermal.FluxGraph
import Thermal.FluxFill

namespace GapChain.Thermal
open Wilson
noncomputable section

variable {N : Sides}

def bitAt (c : BitLink N) (p : Site N × Plane) :=
  bitCurl c p.1 p.2.val.1 p.2.val.2

def fluxSupport (c : BitLink N) : Plaquettes N :=
  Finset.univ.filter (fun p => bitAt c p ≠ 0)

def isolated (c : BitLink N) (s : Plaquettes N) :=
  ∀ p ∈ s, ∀ q ∈ fluxSupport c, neighbours (cubeMoves N) p q → q ∈ s

def fluxPart (c : BitLink N) (s : Plaquettes N) : BitFace N := fun x i j =>
  if x ∈ s.image Prod.fst then bitCurl c x i j else 0

theorem support_mem (c : BitLink N) (p : Site N × Plane) :
    p ∈ fluxSupport c ↔ bitAt c p ≠ 0 := by simp [fluxSupport]

theorem flux_plane (c : BitLink N) (x : Site N) (j k : Dir)
    (h : bitCurl c x j k ≠ 0) : ∃ p : Plane, (x,p) ∈ fluxSupport c := by
  rcases lt_trichotomy j k with hj|he|hk
  · exact ⟨⟨(j,k),hj⟩,(support_mem _ _).mpr h⟩
  · exact (h (by rw [he,bitCurl,sub_self])).elim
  rw [(curl_closed c).1,neg_ne_zero] at h
  exact ⟨⟨(k,j),hk⟩,(support_mem _ _).mpr h⟩

theorem part_closed {c : BitLink N} {s : Plaquettes N} (hs : isolated c s) :
    bitClosed (fluxPart c s) := by
  constructor
  · intro x i j
    simp only [fluxPart]
    split
    · exact (curl_closed c).1 x i j
    simp
  intro x i j k
  by_cases h : ∃ a : Option Dir, crossStep N a x ∈ s.image Prod.fst
  · obtain ⟨a,ha⟩ := h
    obtain ⟨⟨y,p⟩,hp,hy⟩ := Finset.mem_image.mp ha
    change y = _ at hy
    subst y
    have he (b : Option Dir) (l r : Dir) :
        fluxPart c s (crossStep N b x) l r = bitCurl c (crossStep N b x) l r := by
      by_cases hz : bitCurl c (crossStep N b x) l r = 0
      · simp [fluxPart,hz]
      obtain ⟨q,hq⟩ := flux_plane _ _ _ _ hz
      have hh := hs _ hp _ hq (cross_neighbours x a b p q)
      exact if_pos (Finset.mem_image.mpr ⟨_,hh,rfl⟩)
    have h₀ : fluxPart c s x = bitCurl c x := funext fun l => funext (he none l)
    have h₁ (d : Dir) : fluxPart c s (step x d) = bitCurl c (step x d) :=
      funext fun l => funext (he (some d) l)
    rw [h₀,h₁,h₁,h₁]
    exact (curl_closed c).2 x i j k
  push Not at h
  have h₀ : x ∉ s.image Prod.fst := h none
  have h₁ (d : Dir) : step x d ∉ s.image Prod.fst := h (some d)
  simp [fluxPart,h₀,h₁]

theorem switch_component {c : BitLink N} {s : Plaquettes N} (hs : isolated c s)
    (hn : ∀ i : Dir, s.card < N i) :
    ∃ z : BitLink N, ∀ p, bitAt z p = if p ∈ s then bitAt c p else 0 := by
  have hm (i : Dir) : ∃ m, emptySlice (fluxPart c s) i m := by
    let t := s.image fun p => p.1 i
    have ht : t.card < (Finset.univ : Finset (Fin (N i))).card := by
      rw [Finset.card_univ,Fintype.card_fin]
      exact Finset.card_image_le.trans_lt (hn i)
    obtain ⟨m,_,he⟩ := Finset.exists_mem_notMem_of_card_lt_card ht
    refine ⟨m,?_⟩
    intro x hx j k _ _
    apply if_neg
    intro hz
    obtain ⟨p,hp,rfl⟩ := Finset.mem_image.mp hz
    exact he (Finset.mem_image.mpr ⟨p,hp,hx⟩)
  obtain ⟨z,hz⟩ := fill_from_slices (part_closed hs) hm
  refine ⟨z,?_⟩
  rintro ⟨x,p⟩
  change bitCurl z x p.val.1 p.val.2 = _
  rw [hz,fluxPart]
  by_cases hp : (x,p) ∈ s
  · rw [if_pos hp,if_pos (Finset.mem_image.mpr ⟨(x,p),hp,rfl⟩)]
    rfl
  rw [if_neg hp]
  split
  · rename_i h
    obtain ⟨⟨y,q⟩,hq,hy⟩ := Finset.mem_image.mp h
    change y = x at hy
    subst y
    by_contra hc
    exact hp (hs _ hq (x,p) ((support_mem c _).mpr hc) (cross_neighbours x none none q p))
  rfl

#print axioms support_mem
#print axioms flux_plane
#print axioms part_closed
#print axioms switch_component
end
end GapChain.Thermal
