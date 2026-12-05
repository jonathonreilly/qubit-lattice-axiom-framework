import Family0
import Family1
import Family2
import Family3
import Short
import Prices
namespace Walk45

-- Chunk n checks exactly the n consecutive starting indices.
def sequence (P : Nat → Prop) : Nat → Nat → Prop
  | 0, _ => True
  | n+1, a => P a ∧ sequence P n (a+1)

def boardFacts : Prop :=
  (selected == ((List.range 64).map link |>.filter (fun p => colour p < 2)).toArray ∧
   otherLinks == ((List.range 64).map link |>.filter (fun p => colour p ≥ 2)).toArray ∧
   board.size = 192) ∧
  sequence (fun j => (List.range 16).all (fun i => validArc (16*j+i)) = true) 12 0 ∧
  sequence (fun j => (List.range 32).all (fun i => arcEdge (32*j+i)) = true) 6 0 ∧
  (List.range 32).all linkEdge = true ∧
  (List.range generators.size).all (fun j => isometry generators[j]! 0 1) = true ∧
  sequence (fun j => isometry pairMaps[j]! pairs[j]!.1 pairs[j]!.2 = true) 6 0 ∧
  (List.range 192).all (fun a =>
    arcParents[board[a]!.rev]![3]! == arcParents[a]![3]!) = true ∧
  (List.range 32).all (fun v =>
    let roots := (List.range 6).map (fun j => 6*v+j)
    let ts := (List.range 192).filter (through v)
    ([0,4].map (fun k => (roots.filter (fun a => arcParents[a]![3]! == k)).length)) == [4,2] &&
    ([0,4].map (fun k => (ts.filter (fun a => arcParents[a]![3]! == k)).length)) == [8,4]) = true

theorem checkedBoard : boardFacts :=
  ⟨colourBoard, ⟨arcs0,arcs1,arcs2,arcs3,arcs4,arcs5,arcs6,arcs7,arcs8,arcs9,arcs10,arcs11,True.intro⟩,
   ⟨arcMaps0,arcMaps1,arcMaps2,arcMaps3,arcMaps4,arcMaps5,True.intro⟩,holeMaps,generatorsOK,
   ⟨pair0,pair1,pair2,pair3,pair4,pair5,True.intro⟩,reverseTypes,incidence⟩
#print axioms checkedBoard

def shortFacts : Prop :=
  (List.range 7).all (fun a => (List.range 7).all (fun b =>
    (List.range 7).all (fun c => (List.range 7).all (fun d =>
      noShortPeriod (Int.ofNat a-3) (Int.ofNat b-3) (Int.ofNat c-3) (Int.ofNat d-3))))) = true ∧
  (shortWords.size = 344 ∧ 8*counts0[1]!.1+4*counts1[1]!.1 = 8 ∧
   8*counts0[2]!.1+4*counts1[2]!.1 = 336 ∧ 8*counts2[2]!.2+4*counts3[2]!.2 = 48) ∧
  flatMarks.toList.all (fun h => ((List.range 8).filter (fun i =>
    let (n,a,c) := shortWords[i]!
    (shortResult n a c).mark == h)).length ≤ 2) = true ∧
  sequence (fun j => (List.range (min 24 (344-24*j))).all (fun i => shortOK (24*j+i)) = true) 15 0

theorem checkedShort : shortFacts :=
  ⟨shortLift,shortSize,flatMultiplicity,
   ⟨words0,words1,words2,words3,words4,words5,words6,words7,words8,words9,
    words10,words11,words12,words13,words14,True.intro⟩⟩
#print axioms checkedShort

theorem finiteWalkCertificate :
    boardFacts ∧ shortFacts ∧
    certified box0 board linkPlanes 0 counts0 ∧ certified box1 board linkPlanes 4 counts1 ∧
    certified box2 board linkPlanes 0 counts2 ∧ certified box3 board linkPlanes 4 counts3 ∧
    budgetOK mainPrice ∧ fugacityOK mainPrice ∧ budgetOK extraPrice ∧ fugacityOK extraPrice :=
  ⟨checkedBoard,checkedShort,family0,family1,family2,family3,
   budget45,fugacity45,budgetExtra,fugacityExtra⟩
#print axioms finiteWalkCertificate

end Walk45
