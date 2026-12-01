import Init

/- Fourier characters on cell offsets diagonalize the signed fine Laplacian.
   In each link direction the straight or averaged pin adds one rank.
   Dropping the missing even-vertex divergence penalty subtracts one rank
   from the full block. The sign and Schur tests are derived in the report. -/
namespace AgyCheck.Bloch

def bitSign (r mu : Nat) : Rat := if r.testBit mu then -1 else 1

def sectorOK (neg : Nat) (avg : Bool) (alpha shift : Rat) : Bool := Id.run do
  let mut response : Rat := 0
  for mu in [:4] do
    let mut ww : Rat := 0
    let mut wg : Rat := 0
    let mut gg : Rat := 0
    for r in [:16] do
      let mut denom := 8 - shift
      for k in [neg:4] do
        denom := denom - 2 * bitSign r k
      if denom == 0 then return false
      let parity := bitSign r mu
      let w : Rat := if avg then (if r == 0 then 1/2 else 0) else (1+parity)/4
      let g : Rat := (1 - (if mu < neg then -1 else 1) * parity)/4
      ww := ww + w*w/denom
      wg := wg + w*g/denom
      gg := gg + g*g/denom
    let p := 1 + alpha * ww
    if !(if neg == 0 then p < 0 else p > 0) then return false
    response := response + gg - alpha*wg*wg/p
  return response < 1

def allSectors (avg : Bool) (alpha shift : Rat) := (List.range 5).all (sectorOK · avg alpha shift)

theorem straightTorus :
    allSectors false (3/20) (1/50) && allSectors false (1/2) (1/16) &&
    allSectors false 1 (1/10) = true := by decide +kernel

theorem averagedTorusWithAllInteriorDivergences :
    allSectors true (3/20) (1/500) && allSectors true 1 (1/100) = true := by decide +kernel

#print axioms straightTorus
#print axioms averagedTorusWithAllInteriorDivergences
end AgyCheck.Bloch
