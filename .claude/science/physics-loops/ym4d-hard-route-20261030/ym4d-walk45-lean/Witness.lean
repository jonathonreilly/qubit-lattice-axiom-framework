import Lean.Elab.Term

open Lean Elab Term Meta

-- Untrusted input. The elaborator can only supply a natural literal.
-- Every use in a proof is checked against the finite recurrence.
private partial def readNatLE (bytes : ByteArray) (start size : Nat) : Nat :=
  if size ≤ 8 then
    (List.range size).foldr (fun i acc => (acc <<< 8) + bytes[start+i]!.toNat) 0
  else
    let mid := size/2
    readNatLE bytes start mid + (readNatLE bytes (start+mid) (size-mid) <<< (8*mid))

elab "walkNat% " file:str : term => do
  let bytes ← IO.FS.readBinFile file.getString
  return mkNatLit (readNatLE bytes 0 bytes.size)
