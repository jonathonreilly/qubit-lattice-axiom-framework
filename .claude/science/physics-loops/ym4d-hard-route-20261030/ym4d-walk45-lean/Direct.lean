import Packed
namespace Walk45
set_option maxRecDepth 16000

structure Box where
  q : Nat
  bits : Nat
  depth : Nat
  deriving Inhabited, BEq

def field (p : Box) := 64*(p.depth+1)
def bins (p : Box) := 1 <<< p.bits
def cell (p : Box) := field p * bins p
def width (p : Box) := cell p * p.q

-- Repeat with shifts. The operands are long radix words.
def tileLoop (word bits : Nat) : Nat → Nat → Nat
  | 0, _ => 0
  | n+1, copies =>
    let k := copies/2
    let z := tileLoop word bits n k
    let pair := (z <<< (bits*k)) + z
    if copies % 2 == 0 then pair else (pair <<< bits) + word

def tile (word bits copies : Nat) := tileLoop word bits (copies.log2+1) copies

-- A q-bit selector chooses entire spatial cells. Double the group size
-- in the output position before splitting each next pair of bit groups.
def spread (bits stride logsize : Nat) : Nat :=
  (List.range logsize).foldl (fun x i =>
    let g := 1 <<< (logsize-1-i)
    let m := tile (mask g) (2*g*stride) (1 <<< i)
    let lo := x &&& m
    lo + ((x-lo) <<< (g*(stride-1)))) bits

def faceBits (q : Nat) (planes : Array (Array Nat)) (r : Rule) (k : Nat) :=
  let shifted := fun (l : Nat) (d : Int) =>
    rot (planes[l]![k]! &&& mask q) q (imod (-d) q)
  shifted r.l₁ r.s₁ ^^^ shifted r.l₂ r.s₂

def transport (p : Box) (r : Rule) (planes : Array (Array Nat)) (word : Nat) : Nat :=
  let marked := (List.range p.bits).foldl (fun x k =>
    let s := field p * (1 <<< k)
    let lows := tile (mask s) (2*s) (p.q*(bins p / (2*(1 <<< k))))
    let tag := spread (faceBits p.q planes r k) (cell p) ((p.q-1).log2+1)
    let active := (tag <<< cell p) - tag
    let flips := ((x >>> s) ^^^ x) &&& lows &&& active
    x ^^^ flips ^^^ (flips <<< s)) word
  rot marked (width p) (cell p * imod r.jump p.q)

def allowedWord (p : Box) (word : Nat) : Bool :=
  let digits := p.q*bins p*(p.depth+1)
  word >>> width p == 0 && (word &&& tile (7 <<< 61) 64 digits) == 0

def rowEq (p : Box) (isRoot : Bool) (word arrive total : Nat) : Bool :=
  let slots := p.q*bins p
  let first := tile (mask 64) (field p) slots
  let earlier := tile (mask (64*p.depth)) (field p) slots
  allowedWord p word && (word &&& first == if isRoot then 1 else 0) &&
    ((((word >>> 64) + arrive) &&& earlier) == (total &&& earlier))

-- For all hash bins at cell zero, compare the indicated time to a cap.
def returnBound (p : Box) (word n maxAt zeroAt : Nat) : Bool :=
  let every := tile 1 (field p) (bins p)
  let vals := ((word &&& mask (cell p)) >>> (64*n)) &&& (every * mask 64)
  let guard := every <<< 63
  maxAt < (1 <<< 61) && (vals &&& mask 64) == zeroAt &&
    (((guard + every*maxAt - vals) &&& guard) == guard)

end Walk45

namespace Walk45

abbrev Counts := Array (Nat × Nat)
abbrev History := Nat → Nat
abbrev Window := Nat → Prop

-- Finite conjunction on consecutive indices, built in powers of two.
def All (P : Window) (a : Nat) : Nat → Prop
  | 0 => P a
  | n+1 => All P a n ∧ All P (a+2^n) n

def certified (p : Box) (rules : Array Rule) (planes : Array (Array Nat))
    (source : Nat) (out : Counts) : Prop :=
  ∃ (history sent : History),
    (All (fun a => transport p rules[a]! planes (history a) = sent a) 0 6 ∧
     All (fun a => transport p rules[a]! planes (history a) = sent a) 64 6 ∧
     All (fun a => transport p rules[a]! planes (history a) = sent a) 128 6) ∧
    (All (fun v =>
      let b := 6*v
      let recv := fun i => sent (rules[b+i]!.rev)
      let total := recv 0 + recv 1 + recv 2 + recv 3 + recv 4 + recv 5
      let ck := fun i => rowEq p (b+i == source) (history (b+i)) (recv i) total
      (ck 0 && ck 1 && ck 2 && ck 3 && ck 4 && ck 5) = true) 0 5) ∧
    (out.size = p.depth/2 ∧ (List.range out.size).all (fun i =>
      returnBound p (history source) (2*(i+1)) out[i]!.2 out[i]!.1) = true)

end Walk45
