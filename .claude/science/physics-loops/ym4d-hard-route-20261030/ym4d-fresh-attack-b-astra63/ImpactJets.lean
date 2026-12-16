/- OpenAI gpt-6.3-astra | persistent | FINISH 2467 | not an audit
   Exact arithmetic for the position equations in build.md.
   Kronecker substitution is justified there by bounds on every coefficient.
   Orders along each dimension start at zero. No native reflection.
-/
set_option maxHeartbeats 2000000
set_option maxRecDepth 4096

namespace SpinImpact

-- Entry E m j t c represents c * s^(-t) * L^j m, L=s d/ds.
structure Entry where
  m : Nat
  j : Nat
  t : Nat
  c : Int
def E := Entry.mk
abbrev Row := List Entry
def radix (i : Nat) : Int := Int.ofNat (Nat.shiftLeft 1 i)
def encode (bits : Nat) (D : Row) : Int :=
  D.foldr (fun d v => d.c * radix (bits * (d.m + 13*d.j + 39*d.t)) + v) 0
def R00 : Row := [
  E 6 1 1 4,
  E 7 0 2 2,
  E 7 2 2 (-2),
  E 7 0 0 270,
  E 8 0 2 (-3),
  E 8 2 2 3,
  E 8 0 0 (-341),
  E 9 0 1 8,
  E 9 1 1 4,
  E 7 1 0 40,
  E 7 2 0 2,
  E 8 1 0 (-56),
  E 8 2 0 (-3),
  E 1 0 0 (-56),
  E 1 1 0 (-8),
  E 2 0 1 48,
  E 2 1 1 32,
  E 2 2 1 4,
  E 3 0 1 (-72),
  E 3 1 1 (-48),
  E 3 2 1 (-6),
  E 10 1 1 (-32),
  E 12 1 1 4,
  E 10 2 1 (-4)]
def R01 : Row := [
  E 1 0 1 (-36),
  E 1 1 1 (-40),
  E 6 2 2 2,
  E 6 0 0 (-256),
  E 7 0 1 72,
  E 7 1 1 76,
  E 8 0 1 (-76),
  E 8 1 1 (-80),
  E 6 1 0 (-36),
  E 6 2 0 (-2),
  E 0 0 0 128,
  E 0 1 0 16,
  E 1 2 1 (-4),
  E 7 2 1 4,
  E 10 0 0 720,
  E 12 0 0 (-48),
  E 10 1 0 72,
  E 8 2 1 (-4)]
def R02 : Row := [
  E 1 0 2 2,
  E 1 2 2 (-2),
  E 1 0 0 318,
  E 6 1 1 (-24),
  E 1 1 0 40,
  E 1 2 0 2,
  E 0 1 1 32,
  E 0 2 1 4,
  E 2 0 1 (-80),
  E 2 1 1 (-48),
  E 2 2 1 (-4),
  E 7 0 0 (-528),
  E 7 1 0 (-48),
  E 3 0 1 64,
  E 3 1 1 40,
  E 3 2 1 4,
  E 8 0 0 432,
  E 8 1 0 48]
def R03 : Row := [
  E 1 0 1 (-20),
  E 1 1 1 20,
  E 2 0 0 480,
  E 2 1 0 40,
  E 3 0 0 (-400),
  E 3 1 0 (-40)]
def R10 : Row := [
  E 7 0 1 (-72),
  E 7 1 1 68,
  E 8 0 1 76,
  E 8 1 1 (-72),
  E 9 0 2 (-8),
  E 9 2 2 2,
  E 9 0 0 (-256),
  E 5 0 1 (-108),
  E 5 1 1 (-48),
  E 9 1 0 (-36),
  E 9 2 0 (-2),
  E 2 0 0 (-736),
  E 2 1 0 (-88),
  E 3 0 0 896,
  E 3 1 0 112,
  E 5 2 1 (-4),
  E 7 2 1 4,
  E 8 2 1 (-4)]
def R11 : Row := [
  E 6 1 1 (-20),
  E 7 0 2 (-4),
  E 7 2 2 4,
  E 7 0 0 (-2100),
  E 8 0 2 3,
  E 8 2 2 (-3),
  E 8 0 0 2293,
  E 9 0 1 (-40),
  E 9 1 1 (-20),
  E 7 1 0 (-176),
  E 7 2 0 (-4),
  E 8 1 0 184,
  E 8 2 0 3,
  E 1 0 0 472,
  E 1 1 0 40,
  E 2 0 1 (-240),
  E 2 1 1 (-136),
  E 2 2 1 (-8),
  E 3 0 1 264,
  E 3 1 1 144,
  E 3 2 1 6,
  E 10 1 1 136,
  E 12 1 1 4,
  E 10 2 1 8]
def R12 : Row := [
  E 1 0 1 24,
  E 1 1 1 20,
  E 6 2 2 2,
  E 6 0 0 608,
  E 7 0 1 (-48),
  E 7 1 1 (-44),
  E 8 0 1 44,
  E 8 1 1 40,
  E 6 1 0 12,
  E 6 2 0 (-2),
  E 0 0 0 (-304),
  E 0 1 0 (-8),
  E 1 2 1 (-4),
  E 7 2 1 4,
  E 10 0 0 (-1872),
  E 12 0 0 (-48),
  E 10 1 0 (-72),
  E 8 2 1 (-4)]
def R13 : Row := [
  E 1 0 2 4,
  E 1 2 2 (-4),
  E 1 0 0 (-164),
  E 6 1 1 (-8),
  E 1 1 0 40,
  E 1 2 0 4,
  E 0 1 1 24,
  E 0 2 1 8,
  E 2 0 1 (-80),
  E 2 1 1 (-56),
  E 2 2 1 (-8),
  E 7 0 0 464,
  E 7 1 0 (-16),
  E 3 0 1 48,
  E 3 1 1 40,
  E 3 2 1 8,
  E 8 0 0 (-496),
  E 8 1 0 16]
def R14 : Row := [
  E 1 0 1 (-20),
  E 1 1 1 20,
  E 2 1 0 40,
  E 3 0 0 80,
  E 3 1 0 (-40)]
def R20 : Row := [
  E 9 0 1 48,
  E 9 1 1 (-24),
  E 5 0 2 18,
  E 5 2 2 (-2),
  E 5 0 0 750,
  E 5 1 0 88,
  E 5 2 0 2,
  E 4 0 1 128,
  E 4 1 1 48,
  E 4 2 1 4,
  E 2 0 1 80,
  E 2 1 1 (-32),
  E 2 2 1 (-4),
  E 3 0 1 (-64),
  E 3 1 1 24,
  E 3 2 1 4]
def R21 : Row := [
  E 7 0 1 48,
  E 7 1 1 (-52),
  E 8 0 1 (-44),
  E 8 1 1 48,
  E 9 0 2 (-8),
  E 9 2 2 2,
  E 9 0 0 608,
  E 5 0 1 72,
  E 5 1 1 12,
  E 9 1 0 12,
  E 9 2 0 (-2),
  E 2 0 0 2048,
  E 2 1 0 80,
  E 3 0 0 (-2128),
  E 3 1 0 (-56),
  E 5 2 1 (-4),
  E 7 2 1 4,
  E 8 2 1 (-4)]
def R22 : Row := [
  E 6 1 1 (-12),
  E 7 0 2 (-12),
  E 7 2 2 12,
  E 7 0 0 1476,
  E 8 0 2 15,
  E 8 2 2 (-15),
  E 8 0 0 (-1191),
  E 9 0 1 (-24),
  E 9 1 1 (-12),
  E 7 1 0 (-144),
  E 7 2 0 (-12),
  E 8 1 0 216,
  E 8 2 0 15,
  E 1 0 0 (-408),
  E 1 1 0 24,
  E 2 0 1 (-144),
  E 2 1 1 (-120),
  E 2 2 1 (-24),
  E 3 0 1 264,
  E 3 1 1 192,
  E 3 2 1 30,
  E 10 1 1 120,
  E 12 1 1 (-12),
  E 10 2 1 24]
def R23 : Row := [
  E 1 0 1 56,
  E 1 1 1 60,
  E 6 2 2 (-2),
  E 6 0 0 (-96),
  E 7 0 1 (-112),
  E 7 1 1 (-116),
  E 8 0 1 116,
  E 8 1 1 120,
  E 6 1 0 52,
  E 6 2 0 2,
  E 0 0 0 48,
  E 0 1 0 (-24),
  E 1 2 1 4,
  E 7 2 1 (-4),
  E 10 0 0 336,
  E 12 0 0 48,
  E 10 1 0 (-120),
  E 8 2 1 4]
def R24 : Row := [
  E 1 0 2 2,
  E 1 2 2 (-2),
  E 6 1 1 16,
  E 1 0 0 (-2),
  E 1 2 0 2,
  E 0 1 1 (-8),
  E 0 2 1 4,
  E 2 1 1 (-8),
  E 2 2 1 (-4),
  E 7 0 0 32,
  E 7 1 0 32,
  E 3 0 1 (-16),
  E 3 2 1 4,
  E 8 0 0 32,
  E 8 1 0 (-32)]
def R30 : Row := [
  E 5 0 1 (-60),
  E 5 1 1 20,
  E 4 0 0 (-400),
  E 4 1 0 (-40)]
def R31 : Row := [
  E 9 0 1 16,
  E 9 1 1 (-8),
  E 5 0 2 36,
  E 5 2 2 (-4),
  E 5 0 0 (-660),
  E 5 1 0 56,
  E 5 2 0 4,
  E 4 0 1 96,
  E 4 1 1 56,
  E 4 2 1 8,
  E 2 0 1 80,
  E 2 1 1 (-24),
  E 2 2 1 (-8),
  E 3 0 1 (-48),
  E 3 1 1 8,
  E 3 2 1 8]
def R32 : Row := [
  E 7 0 1 112,
  E 7 1 1 (-108),
  E 8 0 1 (-116),
  E 8 1 1 112,
  E 9 0 2 8,
  E 9 2 2 (-2),
  E 9 0 0 (-96),
  E 5 0 1 168,
  E 5 1 1 68,
  E 9 1 0 52,
  E 9 2 0 2,
  E 2 0 0 (-576),
  E 2 1 0 144,
  E 3 0 0 336,
  E 3 1 0 (-168),
  E 5 2 1 4,
  E 7 2 1 (-4),
  E 8 2 1 4]
def R33 : Row := [
  E 6 1 1 12,
  E 7 0 2 (-4),
  E 7 2 2 4,
  E 7 0 0 12,
  E 8 0 2 9,
  E 8 2 2 (-9),
  E 9 0 1 24,
  E 9 1 1 12,
  E 7 1 0 80,
  E 7 2 0 (-4),
  E 8 0 0 15,
  E 8 1 0 (-24),
  E 8 2 0 9,
  E 1 0 0 24,
  E 1 1 0 (-24),
  E 2 0 1 144,
  E 2 1 1 56,
  E 2 2 1 (-8),
  E 3 0 1 (-72),
  E 3 2 1 18,
  E 10 1 1 (-56),
  E 12 1 1 (-20),
  E 10 2 1 8]
def R34 : Row := [
  E 6 2 2 (-2),
  E 7 0 1 8,
  E 7 1 1 4,
  E 6 1 0 4,
  E 6 2 0 2,
  E 1 0 1 (-4),
  E 1 2 1 4,
  E 7 2 1 (-4),
  E 10 0 0 48,
  E 12 0 0 48,
  E 10 1 0 24,
  E 8 0 1 (-4),
  E 8 2 1 4]
def R41 : Row := [
  E 5 0 1 (-60),
  E 5 1 1 20,
  E 4 0 0 80,
  E 4 1 0 (-40)]
def R42 : Row := [
  E 9 0 1 (-32),
  E 9 1 1 16,
  E 5 0 2 18,
  E 5 2 2 (-2),
  E 5 0 0 30,
  E 5 1 0 (-32),
  E 5 2 0 2,
  E 4 0 1 (-32),
  E 4 1 1 8,
  E 4 2 1 4,
  E 2 1 1 8,
  E 2 2 1 (-4),
  E 3 0 1 16,
  E 3 1 1 (-16),
  E 3 2 1 4]
def R43 : Row := [
  E 7 0 1 (-8),
  E 7 1 1 12,
  E 9 0 2 8,
  E 9 2 2 (-2),
  E 9 1 0 4,
  E 9 2 0 2,
  E 2 1 0 (-24),
  E 5 0 1 (-12),
  E 5 1 1 8,
  E 5 2 1 4,
  E 7 2 1 (-4),
  E 8 0 1 4,
  E 8 1 1 (-8),
  E 8 2 1 4]
def R44 : Row := [
  E 7 0 2 2,
  E 7 2 2 (-2),
  E 7 0 0 6,
  E 7 1 0 8,
  E 7 2 0 2,
  E 2 1 1 8,
  E 2 2 1 4,
  E 10 1 1 (-8),
  E 12 1 1 (-8),
  E 10 2 1 (-4)]
def S00 : Row := [
  E 0 0 0 16,
  E 1 0 1 (-8),
  E 1 1 1 (-8),
  E 2 1 2 4,
  E 2 2 2 2,
  E 3 1 2 (-6),
  E 3 2 2 (-3),
  E 6 0 0 (-40),
  E 6 1 0 (-4),
  E 7 0 1 18,
  E 7 1 1 20,
  E 7 2 1 2,
  E 8 0 1 (-27),
  E 8 1 1 (-30),
  E 8 2 1 (-3),
  E 10 0 0 160,
  E 12 0 0 (-20),
  E 10 1 0 36,
  E 12 1 0 (-2),
  E 10 2 0 2]
def S01 : Row := [
  E 0 1 1 16,
  E 1 0 2 2,
  E 1 2 2 (-2),
  E 1 0 0 88,
  E 1 1 0 8,
  E 6 1 1 (-20),
  E 6 2 1 (-2),
  E 7 0 0 (-198),
  E 7 1 0 (-40),
  E 7 2 0 (-2),
  E 8 0 0 154,
  E 8 1 0 36,
  E 8 2 0 2]
def S02 : Row := [
  E 0 1 2 (-4),
  E 0 2 2 2,
  E 1 0 1 (-22),
  E 1 1 1 20,
  E 1 2 1 2,
  E 2 0 0 240,
  E 2 1 0 44,
  E 2 2 0 2,
  E 3 0 0 (-192),
  E 3 1 0 (-40),
  E 3 2 0 (-2)]
def S10 : Row := [
  E 1 0 0 96,
  E 2 0 1 (-144),
  E 2 1 1 (-72),
  E 3 0 1 192,
  E 3 1 1 96,
  E 5 0 2 (-6),
  E 5 1 2 (-8),
  E 5 2 2 (-2),
  E 7 0 0 (-594),
  E 7 1 0 (-76),
  E 8 0 0 682,
  E 8 1 0 84,
  E 9 0 1 (-40),
  E 9 1 1 (-24),
  E 9 2 1 (-2),
  E 7 2 0 (-2),
  E 8 2 0 2]
def S11 : Row := [
  E 0 0 0 (-128),
  E 1 0 1 40,
  E 1 1 1 40,
  E 2 1 2 (-8),
  E 2 2 2 (-4),
  E 3 1 2 6,
  E 3 2 2 3,
  E 6 0 0 296,
  E 6 1 0 20,
  E 7 0 1 (-72),
  E 7 1 1 (-76),
  E 7 2 1 (-4),
  E 8 0 1 75,
  E 8 1 1 78,
  E 8 2 1 3,
  E 10 0 0 (-1040),
  E 12 0 0 4,
  E 10 1 0 (-144),
  E 12 1 0 (-2),
  E 10 2 0 (-4)]
def S12 : Row := [
  E 0 1 1 (-8),
  E 1 0 2 2,
  E 1 2 2 (-2),
  E 1 0 0 (-164),
  E 1 1 0 (-4),
  E 6 1 1 4,
  E 6 2 1 (-2),
  E 7 0 0 330,
  E 7 1 0 8,
  E 7 2 0 (-2),
  E 8 0 0 (-326),
  E 8 1 0 (-12),
  E 8 2 0 2]
def S13 : Row := [
  E 0 1 2 (-8),
  E 0 2 2 4,
  E 1 0 1 (-24),
  E 1 1 1 20,
  E 1 2 1 4,
  E 2 1 0 48,
  E 2 2 0 4,
  E 3 0 0 56,
  E 3 1 0 (-40),
  E 3 2 0 (-4)]
def S20 : Row := [
  E 2 0 0 816,
  E 3 0 0 (-912),
  E 5 0 1 210,
  E 5 1 1 76,
  E 4 0 2 16,
  E 4 1 2 12,
  E 4 2 2 2,
  E 9 0 0 288,
  E 9 1 0 24,
  E 5 2 1 2,
  E 2 1 0 44,
  E 2 2 0 2,
  E 3 1 0 (-40),
  E 3 2 0 (-2)]
def S21 : Row := [
  E 1 0 0 (-288),
  E 2 0 1 144,
  E 2 1 1 72,
  E 3 0 1 (-96),
  E 3 1 1 (-48),
  E 5 0 2 (-6),
  E 5 1 2 (-8),
  E 5 2 2 (-2),
  E 7 0 0 1302,
  E 7 1 0 44,
  E 8 0 0 (-1310),
  E 8 1 0 (-36),
  E 9 0 1 8,
  E 9 2 1 (-2),
  E 7 2 0 (-2),
  E 8 2 0 2]
def S22 : Row := [
  E 0 0 0 96,
  E 1 0 1 24,
  E 1 1 1 24,
  E 2 1 2 (-24),
  E 2 2 2 (-12),
  E 3 1 2 30,
  E 3 2 2 15,
  E 6 0 0 (-168),
  E 6 1 0 12,
  E 7 0 1 (-72),
  E 7 1 1 (-84),
  E 7 2 1 (-12),
  E 8 0 1 111,
  E 8 1 1 126,
  E 8 2 1 15,
  E 10 0 0 336,
  E 12 0 0 84,
  E 10 1 0 (-144),
  E 12 1 0 6,
  E 10 2 0 (-12)]
def S23 : Row := [
  E 0 1 1 (-24),
  E 1 0 2 (-2),
  E 1 2 2 2,
  E 1 0 0 (-12),
  E 1 1 0 (-12),
  E 6 1 1 28,
  E 6 2 1 2,
  E 7 0 0 54,
  E 7 1 0 56,
  E 7 2 0 2,
  E 8 0 0 6,
  E 8 1 0 (-52),
  E 8 2 0 (-2)]
def S24 : Row := [
  E 0 1 2 (-4),
  E 0 2 2 2,
  E 1 0 1 (-2),
  E 1 2 1 2,
  E 2 1 0 4,
  E 2 2 0 2,
  E 3 0 0 8,
  E 3 2 0 (-2)]
def S30 : Row := [
  E 5 0 0 (-580),
  E 4 0 1 (-160),
  E 4 1 1 (-40),
  E 5 1 0 (-20)]
def S31 : Row := [
  E 2 0 0 (-768),
  E 3 0 0 776,
  E 5 0 1 120,
  E 5 1 1 52,
  E 4 0 2 32,
  E 4 1 2 24,
  E 4 2 2 4,
  E 9 0 0 (-224),
  E 9 1 0 8,
  E 5 2 1 4,
  E 2 1 0 48,
  E 2 2 0 4,
  E 3 1 0 (-40),
  E 3 2 0 (-4)]
def S32 : Row := [
  E 1 0 0 96,
  E 2 0 1 240,
  E 2 1 1 120,
  E 3 0 1 (-288),
  E 3 1 1 (-144),
  E 5 0 2 6,
  E 5 1 2 8,
  E 5 2 2 2,
  E 7 0 0 (-54),
  E 7 1 0 116,
  E 8 0 0 (-66),
  E 8 1 0 (-124),
  E 9 0 1 56,
  E 9 1 1 32,
  E 9 2 1 2,
  E 7 2 0 2,
  E 8 2 0 (-2)]
def S33 : Row := [
  E 1 0 1 (-24),
  E 1 1 1 (-24),
  E 2 1 2 (-8),
  E 2 2 2 (-4),
  E 3 1 2 18,
  E 3 2 2 9,
  E 6 0 0 (-24),
  E 6 1 0 (-12),
  E 7 0 1 24,
  E 7 1 1 20,
  E 7 2 1 (-4),
  E 8 0 1 9,
  E 8 1 1 18,
  E 8 2 1 9,
  E 10 0 0 112,
  E 12 0 0 76,
  E 10 1 0 48,
  E 12 1 0 10,
  E 10 2 0 (-4)]
def S34 : Row := [
  E 1 0 2 (-2),
  E 1 2 2 2,
  E 6 1 1 4,
  E 6 2 1 2,
  E 7 0 0 6,
  E 7 1 0 8,
  E 7 2 0 2,
  E 8 0 0 6,
  E 8 1 0 (-4),
  E 8 2 0 (-2)]
def S40 : Row := [
  E 4 0 0 240]
def S41 : Row := [
  E 5 0 0 140,
  E 4 0 1 (-160),
  E 4 1 1 (-40),
  E 5 1 0 (-20)]
def S42 : Row := [
  E 2 0 0 96,
  E 5 0 1 (-90),
  E 5 1 1 (-24),
  E 4 0 2 16,
  E 4 1 2 12,
  E 4 2 2 2,
  E 9 0 0 (-32),
  E 9 1 0 (-16),
  E 5 2 1 2,
  E 2 1 0 4,
  E 2 2 0 2,
  E 3 0 0 8,
  E 3 2 0 (-2)]
def S43 : Row := [
  E 2 0 1 (-48),
  E 2 1 1 (-24),
  E 5 0 2 6,
  E 5 1 2 8,
  E 5 2 2 2,
  E 7 0 0 (-30),
  E 7 1 0 (-4),
  E 9 0 1 8,
  E 9 1 1 8,
  E 9 2 1 2,
  E 7 2 0 2,
  E 8 0 0 6,
  E 8 1 0 (-4),
  E 8 2 0 (-2)]
def S44 : Row := [
  E 2 1 2 4,
  E 2 2 2 2,
  E 7 0 1 6,
  E 7 1 1 8,
  E 7 2 1 2,
  E 10 0 0 16,
  E 12 0 0 16,
  E 10 1 0 12,
  E 12 1 0 4,
  E 10 2 0 2]
def T00 : Row := [
  E 7 0 0 (-270),
  E 7 1 0 (-48),
  E 7 2 0 (-2),
  E 8 0 0 301,
  E 8 1 0 64,
  E 8 2 0 3,
  E 7 0 2 (-2),
  E 7 2 2 2,
  E 8 0 2 3,
  E 8 2 2 (-3),
  E 6 1 1 (-8),
  E 1 0 0 16,
  E 10 1 1 64,
  E 12 1 1 (-8),
  E 10 2 1 8]
def T01 : Row := [
  E 6 0 0 256,
  E 6 1 0 36,
  E 6 2 0 2,
  E 9 1 2 (-4),
  E 9 2 2 (-2),
  E 7 0 1 (-144),
  E 7 1 1 (-152),
  E 8 0 1 152,
  E 8 1 1 160,
  E 7 2 1 (-8),
  E 10 0 0 (-1440),
  E 12 0 0 96,
  E 10 1 0 (-144),
  E 8 2 1 8]
def T02 : Row := [
  E 1 0 0 (-198),
  E 1 1 0 (-40),
  E 1 2 0 (-2),
  E 5 0 2 6,
  E 5 1 2 8,
  E 5 2 2 2,
  E 9 0 1 96,
  E 9 1 1 48,
  E 7 0 0 1632,
  E 8 0 0 (-1584),
  E 2 0 1 160,
  E 2 1 1 96,
  E 2 2 1 8,
  E 7 1 0 96,
  E 3 0 1 (-128),
  E 3 1 1 (-80),
  E 3 2 1 (-8),
  E 8 1 0 (-96)]
def T03 : Row := [
  E 5 0 1 (-120),
  E 5 1 1 (-40),
  E 9 0 0 (-320),
  E 2 0 0 (-960),
  E 2 1 0 (-80),
  E 3 0 0 800,
  E 3 1 0 80]
def T04 : Row := [
  E 5 0 0 240]
def T10 : Row := [
  E 9 0 0 160,
  E 9 1 0 36,
  E 9 2 0 2,
  E 6 1 2 4,
  E 6 2 2 (-2),
  E 1 0 1 (-16),
  E 1 1 1 16,
  E 7 0 1 72,
  E 7 1 1 (-64),
  E 7 2 1 (-8),
  E 2 0 0 320,
  E 2 1 0 32,
  E 8 0 1 (-56),
  E 8 1 1 48,
  E 8 2 1 8,
  E 3 0 0 (-256),
  E 3 1 0 (-32)]
def T11 : Row := [
  E 7 0 0 2004,
  E 7 1 0 216,
  E 7 2 0 4,
  E 8 0 0 (-1997),
  E 8 1 0 (-224),
  E 8 2 0 (-3),
  E 7 0 2 4,
  E 7 2 2 (-4),
  E 8 0 2 (-3),
  E 8 2 2 3,
  E 6 1 1 40,
  E 1 0 0 (-128),
  E 10 1 1 (-272),
  E 12 1 1 (-8),
  E 10 2 1 (-16)]
def T12 : Row := [
  E 6 0 0 (-608),
  E 6 1 0 (-12),
  E 6 2 0 2,
  E 9 1 2 (-4),
  E 9 2 2 (-2),
  E 7 0 1 96,
  E 7 1 1 88,
  E 8 0 1 (-88),
  E 8 1 1 (-80),
  E 7 2 1 (-8),
  E 10 0 0 3744,
  E 12 0 0 96,
  E 10 1 0 144,
  E 8 2 1 8]
def T13 : Row := [
  E 1 0 0 44,
  E 1 1 0 (-40),
  E 1 2 0 (-4),
  E 5 0 2 12,
  E 5 1 2 16,
  E 5 2 2 4,
  E 9 0 1 32,
  E 9 1 1 16,
  E 7 0 0 (-1696),
  E 8 0 0 1712,
  E 2 0 1 160,
  E 2 1 1 112,
  E 2 2 1 16,
  E 7 1 0 32,
  E 3 0 1 (-96),
  E 3 1 1 (-80),
  E 3 2 1 (-16),
  E 8 1 0 (-32)]
def T14 : Row := [
  E 5 0 1 (-120),
  E 5 1 1 (-40),
  E 9 0 0 160,
  E 2 1 0 (-80),
  E 3 0 0 (-160),
  E 3 1 0 80]
def T20 : Row := [
  E 5 0 0 (-198),
  E 5 1 0 (-40),
  E 5 2 0 (-2),
  E 1 0 2 6,
  E 1 1 2 (-8),
  E 1 2 2 2,
  E 2 0 1 (-160),
  E 2 1 1 64,
  E 2 2 1 8,
  E 3 0 1 128,
  E 3 1 1 (-48),
  E 3 2 1 (-8)]
def T21 : Row := [
  E 9 0 0 (-320),
  E 9 1 0 (-12),
  E 9 2 0 2,
  E 6 1 2 4,
  E 6 2 2 (-2),
  E 1 0 1 8,
  E 1 1 1 (-8),
  E 7 0 1 (-24),
  E 7 1 1 32,
  E 7 2 1 (-8),
  E 2 0 0 (-640),
  E 2 1 0 (-16),
  E 8 0 1 40,
  E 8 1 1 (-48),
  E 8 2 1 8,
  E 3 0 0 608,
  E 3 1 0 16]
def T22 : Row := [
  E 7 0 0 (-1188),
  E 7 1 0 168,
  E 7 2 0 12,
  E 8 0 0 1023,
  E 8 1 0 (-240),
  E 8 2 0 (-15),
  E 7 0 2 12,
  E 7 2 2 (-12),
  E 8 0 2 (-15),
  E 8 2 2 15,
  E 6 1 1 24,
  E 1 0 0 96,
  E 10 1 1 (-240),
  E 12 1 1 24,
  E 10 2 1 (-48)]
def T23 : Row := [
  E 6 0 0 96,
  E 6 1 0 (-52),
  E 6 2 0 (-2),
  E 9 1 2 4,
  E 9 2 2 2,
  E 7 0 1 224,
  E 7 1 1 232,
  E 8 0 1 (-232),
  E 8 1 1 (-240),
  E 7 2 1 8,
  E 10 0 0 (-672),
  E 12 0 0 (-96),
  E 10 1 0 240,
  E 8 2 1 (-8)]
def T24 : Row := [
  E 1 0 0 2,
  E 1 2 0 (-2),
  E 5 0 2 6,
  E 5 1 2 8,
  E 5 2 2 2,
  E 9 0 1 (-64),
  E 9 1 1 (-32),
  E 7 0 0 32,
  E 2 1 1 16,
  E 2 2 1 8,
  E 7 1 0 (-64),
  E 3 0 1 32,
  E 3 2 1 (-8),
  E 8 0 0 (-64),
  E 8 1 0 64]
def T31 : Row := [
  E 5 0 0 44,
  E 5 1 0 (-40),
  E 5 2 0 (-4),
  E 1 0 2 12,
  E 1 1 2 (-16),
  E 1 2 2 4,
  E 2 0 1 (-160),
  E 2 1 1 48,
  E 2 2 1 16,
  E 3 0 1 96,
  E 3 1 1 (-16),
  E 3 2 1 (-16)]
def T32 : Row := [
  E 9 1 0 (-52),
  E 9 2 0 (-2),
  E 6 1 2 (-4),
  E 6 2 2 2,
  E 1 0 1 24,
  E 1 1 1 (-24),
  E 7 0 1 (-104),
  E 7 1 1 96,
  E 7 2 1 8,
  E 2 1 0 (-48),
  E 8 0 1 88,
  E 8 1 1 (-80),
  E 8 2 1 (-8),
  E 3 0 0 (-96),
  E 3 1 0 48]
def T33 : Row := [
  E 7 0 0 (-108),
  E 7 1 0 (-104),
  E 7 2 0 4,
  E 8 0 0 (-39),
  E 8 1 0 48,
  E 8 2 0 (-9),
  E 7 0 2 4,
  E 7 2 2 (-4),
  E 8 0 2 (-9),
  E 8 2 2 9,
  E 6 1 1 (-24),
  E 10 1 1 112,
  E 12 1 1 40,
  E 10 2 1 (-16)]
def T34 : Row := [
  E 6 1 0 (-4),
  E 6 2 0 (-2),
  E 9 1 2 4,
  E 9 2 2 2,
  E 7 0 1 (-16),
  E 7 1 1 (-8),
  E 7 2 1 8,
  E 10 0 0 (-96),
  E 12 0 0 (-96),
  E 10 1 0 (-48),
  E 8 0 1 8,
  E 8 2 1 (-8)]
def T42 : Row := [
  E 5 0 0 2,
  E 5 2 0 (-2),
  E 1 0 2 6,
  E 1 1 2 (-8),
  E 1 2 2 2,
  E 2 1 1 (-16),
  E 2 2 1 8,
  E 3 0 1 (-32),
  E 3 1 1 32,
  E 3 2 1 (-8)]
def T43 : Row := [
  E 9 1 0 (-4),
  E 9 2 0 (-2),
  E 6 1 2 (-4),
  E 6 2 2 2,
  E 7 0 1 (-8),
  E 7 2 1 8,
  E 8 0 1 (-8),
  E 8 1 1 16,
  E 8 2 1 (-8)]
def T44 : Row := [
  E 7 0 0 (-6),
  E 7 1 0 (-8),
  E 7 2 0 (-2),
  E 7 0 2 (-2),
  E 7 2 2 2,
  E 10 1 1 16,
  E 12 1 1 16,
  E 10 2 1 8]

-- The 13 labels in order are PP PQ Pa Pb Pp Pq QQ Qa Qb Qq aa ab bb.
-- Rows and columns here have order p q a b Q P, where p,q have weights
-- 2,1 and capital letters their negatives; both a,b have weight zero.
def plab (i j : Nat) : Nat :=
  [[0,1,2,3,5,4],[1,6,7,8,9,5],[2,7,10,11,7,2],
   [3,8,11,12,8,3],[5,9,7,8,6,1],[4,5,2,3,1,0]].getD i [] |>.getD j 0
-- For the zero block use the representatives aa = C+F, ab = bb = F.
-- Label 10 is C, label 12 is F, label 11 is unused.
def labCode (i j : Nat) : Int :=
  let m := plab i j
  if m == 10 then radix (32*10) + radix (32*12)
  else if m == 11 then radix (32*12) else radix (32*m)
def wt (j : Nat) : Int := [2,1,0,0,-1,-2].getD j 0

-- Times two, exponents of w and its conjugate, coefficient.
abbrev Mon := Nat × Nat × Int
def vs (j : Nat) : List Mon :=
  [[(0,2,2)],[(0,1,-2),(1,2,2)],[(0,0,2),(1,1,-8),(2,2,2)],
   [(0,0,-3),(1,1,9)],[(1,0,-2),(2,1,2)],[(2,0,2)]].getD j []

def bits := 32
def x := radix (bits*13)
def t := radix (bits*39)
def w := radix (bits*117)
def wc := radix (bits*117*5)
def ww (a b : Nat) := radix (bits*117*(a + 5*b))
def g := ww 1 1
def d := 1 + g
-- For an A-variable Fourier monomial exp(ik theta) with radial Euler
-- indeterminate x, and a d-variable monomial w^a wc^b, compute the raw
-- first and second derivatives before division by (1+w wc)^5.
def p1 (k : Int) (a b : Nat) :=
  t*(x-k)*ww a b + 2*(b:Int)*ww a (b-1)
def n1 (k : Int) (a b : Nat) :=
  t*(x+k)*ww a b + 2*(a:Int)*ww (a-1) b
def p2 (k : Int) (a b : Nat) :=
  t*t*(x-k)*(x-k-2)*ww a b + 4*(b:Int)*t*(x-k)*ww a (b-1) +
  4*(b:Int)*((b:Int)-1)*ww a (b-2)
def n2 (k : Int) (a b : Nat) :=
  t*t*(x+k)*(x+k-2)*ww a b + 4*(a:Int)*t*(x+k)*ww (a-1) b +
  4*(a:Int)*((a:Int)-1)*ww (a-2) b
def pn (k : Int) (a b : Nat) :=
  t*t*(x-k)*(x+k)*ww a b + 2*(b:Int)*t*(x+k)*ww a (b-1) +
  2*(a:Int)*t*(x-k)*ww (a-1) b + 4*(a:Int)*(b:Int)*ww (a-1) (b-1)

-- Cleared by d^7. Use the ordinary product rule on d^(-5).
def ppRow (k : Int) (a b : Nat) :=
  d*d*p2 k a b - 20*d*w*p1 k a b + 120*w*w*ww a b
def nnRow (k : Int) (a b : Nat) :=
  d*d*n2 k a b - 20*d*wc*n1 k a b + 120*wc*wc*ww a b
def pnRow (k : Int) (a b : Nat) :=
  d*d*pn k a b - 10*d*(w*n1 k a b + wc*p1 k a b + 2*ww a b) +
  120*g*ww a b
def ell (c e : Int) (a b : Nat) :=
  let u := x + (a:Int) + (b:Int)
  (d*d*(u+c)*(u+e) - 10*g*d*(2*u+c+e+2) + 120*g*g)*ww a b
def ep (c z y : Int) (a b : Nat) :=
  let u := x + (a:Int) + (b:Int)
  (d*d*(u+c-1) - 10*g*d)*z + (-10*d*(u+c+1) + 120*g)*y*ww a b
def ppE (c k : Int) (a b : Nat) := ep c (p1 k a b) w a b
def nnE (c k : Int) (a b : Nat) := ep c (n1 k a b) wc a b

def slot (l i : Nat) (k : Int) (a b : Nat) : Int :=
  match l, i with
  | 0,0 => ppRow k a b
  | 0,1 => ppE 10 k a b
  | 0,2 => ell 10 8 a b
  | 0,3 => -ell 10 6 a b
  | 1,0 => 2*ppE 7 k a b
  | 1,1 => ell 9 7 a b - pnRow k a b
  | 1,2 => -2*nnE 9 k a b
  | 1,3 => 2*nnE 7 k a b
  | 2,1 => -ell 9 7 a b
  | 2,2 => 4*nnE 9 k a b
  | 2,3 => -4*nnE 7 k a b
  | 2,4 => nnRow k a b
  | _,_ => 0
def whole (l : Nat) : Int :=
  (List.range 5).foldr (fun i v =>
    (List.range 6).foldr (fun j u =>
      (vs j).foldr (fun h c =>
        h.2.2 * slot l i (wt j - wt i) h.1 h.2.1 * labCode i j + c) u) v) 0

theorem jetS : whole 0 =
  encode bits S00 * ww 0 0 +
  encode bits S01 * ww 0 1 +
  encode bits S02 * ww 0 2 +
  encode bits S10 * ww 1 0 +
  encode bits S11 * ww 1 1 +
  encode bits S12 * ww 1 2 +
  encode bits S13 * ww 1 3 +
  encode bits S20 * ww 2 0 +
  encode bits S21 * ww 2 1 +
  encode bits S22 * ww 2 2 +
  encode bits S23 * ww 2 3 +
  encode bits S24 * ww 2 4 +
  encode bits S30 * ww 3 0 +
  encode bits S31 * ww 3 1 +
  encode bits S32 * ww 3 2 +
  encode bits S33 * ww 3 3 +
  encode bits S34 * ww 3 4 +
  encode bits S40 * ww 4 0 +
  encode bits S41 * ww 4 1 +
  encode bits S42 * ww 4 2 +
  encode bits S43 * ww 4 3 +
  encode bits S44 * ww 4 4 := by decide
#print axioms jetS

theorem jetR : whole 1 =
  encode bits R00 * ww 0 0 +
  encode bits R01 * ww 0 1 +
  encode bits R02 * ww 0 2 +
  encode bits R03 * ww 0 3 +
  encode bits R10 * ww 1 0 +
  encode bits R11 * ww 1 1 +
  encode bits R12 * ww 1 2 +
  encode bits R13 * ww 1 3 +
  encode bits R14 * ww 1 4 +
  encode bits R20 * ww 2 0 +
  encode bits R21 * ww 2 1 +
  encode bits R22 * ww 2 2 +
  encode bits R23 * ww 2 3 +
  encode bits R24 * ww 2 4 +
  encode bits R30 * ww 3 0 +
  encode bits R31 * ww 3 1 +
  encode bits R32 * ww 3 2 +
  encode bits R33 * ww 3 3 +
  encode bits R34 * ww 3 4 +
  encode bits R41 * ww 4 1 +
  encode bits R42 * ww 4 2 +
  encode bits R43 * ww 4 3 +
  encode bits R44 * ww 4 4 := by decide
#print axioms jetR

theorem jetT : whole 2 =
  encode bits T00 * ww 0 0 +
  encode bits T01 * ww 0 1 +
  encode bits T02 * ww 0 2 +
  encode bits T03 * ww 0 3 +
  encode bits T04 * ww 0 4 +
  encode bits T10 * ww 1 0 +
  encode bits T11 * ww 1 1 +
  encode bits T12 * ww 1 2 +
  encode bits T13 * ww 1 3 +
  encode bits T14 * ww 1 4 +
  encode bits T20 * ww 2 0 +
  encode bits T21 * ww 2 1 +
  encode bits T22 * ww 2 2 +
  encode bits T23 * ww 2 3 +
  encode bits T24 * ww 2 4 +
  encode bits T31 * ww 3 1 +
  encode bits T32 * ww 3 2 +
  encode bits T33 * ww 3 3 +
  encode bits T34 * ww 3 4 +
  encode bits T42 * ww 4 2 +
  encode bits T43 * ww 4 3 +
  encode bits T44 * ww 4 4 := by decide
#print axioms jetT


-- Multiply a row by radial power s^(2-j), clearing the shifts by one common s^(-2).
def move (r : Row) (j : Nat) := encode 72 r * radix (72 * 39 * j)

theorem getPa :
  1 * move R03 2 +
  11 * move R14 2 +
  (-12) * move S13 2 +
  24 * move S24 2 =
  480 * move [E 2 0 0 1] 2 := by decide
#print axioms getPa

theorem getPb :
  (-1) * move S13 2 +
  2 * move S24 2 +
  1 * move R14 2 =
  40 * move [E 3 0 0 1] 2 := by decide
#print axioms getPb

theorem getPp :
  1 * move S40 2 =
  240 * move [E 4 0 0 1] 2 := by decide
#print axioms getPp

theorem getQq :
  (-1) * move T03 2 +
  1 * move T14 2 +
  (-2) * move R03 2 +
  2 * move R14 2 =
  480 * move [E 9 0 0 1] 2 := by decide
#print axioms getQq

theorem getPQ :
  (-105) * move S12 2 +
  (-140) * move S34 2 +
  35 * move S23 2 +
  12 * move T11 2 +
  (-8) * move T44 2 +
  11 * move T33 2 +
  (-9) * move T22 2 =
  14400 * move [E 1 0 0 1] 2 := by decide
#print axioms getPQ

theorem getPq :
  1 * move T04 2 =
  240 * move [E 5 0 0 1] 2 := by decide
#print axioms getPq

theorem getQa :
  12 * move T11 2 +
  232 * move T44 2 +
  (-139) * move T33 2 +
  81 * move T22 2 +
  (-345) * move S12 2 +
  340 * move S34 2 +
  (-685) * move S23 2 +
  180 * move R22 2 +
  480 * move R44 2 +
  (-300) * move R33 2 +
  240 * move S21 2 +
  240 * move S43 2 +
  48 * move T13 2 +
  (-96) * move T24 2 +
  (-480) * move R13 2 +
  960 * move R24 2 =
  86400 * move [E 7 0 0 1] 2 := by decide
#print axioms getQa

theorem getQb :
  45 * move R22 2 +
  64 * move T44 2 +
  (-43) * move T33 2 +
  120 * move R44 2 +
  (-75) * move R33 2 +
  27 * move T22 2 +
  (-75) * move S12 2 +
  100 * move S34 2 +
  (-175) * move S23 2 +
  60 * move S21 2 +
  60 * move S43 2 +
  (-6) * move T11 2 +
  12 * move T13 2 +
  (-24) * move T24 2 +
  (-120) * move R13 2 +
  240 * move R24 2 =
  21600 * move [E 8 0 0 1] 2 := by decide
#print axioms getQb

theorem getdiff :
  (-6) * move R12 2 +
  (-8) * move R34 2 +
  2 * move R23 2 +
  (-3) * move T12 2 +
  (-4) * move T34 2 +
  1 * move T23 2 =
  1920 * move [E 0 0 0 1, E 6 0 0 (-1)] 2 := by decide
#print axioms getdiff

theorem getdiff2 :
  3 * move T12 2 +
  4 * move T34 2 +
  (-1) * move T23 2 =
  1920 * move [E 10 0 0 6, E 6 0 0 (-1)] 2 := by decide
#print axioms getdiff2

theorem getder :
  5600 * move R33 1 +
  (-26820) * move T34 2 +
  31600 * move T14 2 +
  (-216600) * move S40 2 +
  619140 * move S13 2 +
  (-1247280) * move S24 2 +
  (-682630) * move R14 2 +
  (-60310) * move T03 2 +
  (-27530) * move R03 2 +
  (-1335) * move S23 1 +
  5340 * move S34 1 +
  (-42920) * move T03 0 +
  (-4840) * move R03 0 +
  19640 * move T14 0 +
  (-399560) * move R14 0 +
  (-217680) * move S30 1 +
  (-473440) * move T04 1 +
  4005 * move S12 1 +
  (-70140) * move S20 2 +
  129540 * move S42 2 +
  15930 * move T23 2 +
  (-16913) * move T33 1 +
  2310 * move T12 2 +
  (-2700) * move R24 1 +
  (-53280) * move S20 0 +
  (-714600) * move S24 0 +
  47880 * move S42 0 +
  360000 * move S13 0 +
  (-2700) * move T42 1 +
  (-14000) * move R44 1 +
  27464 * move T44 1 +
  216600 * move R41 2 +
  189960 * move T04 3 +
  (-14772) * move T11 3 +
  9848 * move T44 3 +
  (-13541) * move T33 3 +
  (-13200) * move R34 2 +
  78950 * move T43 2 +
  (-12000) * move R43 2 +
  (-18960) * move S20 4 +
  18960 * move S42 4 +
  (-30040) * move T14 4 +
  130380 * move T42 3 +
  (-216660) * move R14 4 +
  (-55140) * move T31 3 +
  (-43620) * move R03 4 +
  268320 * move S13 4 +
  (-536640) * move S24 4 +
  (-23300) * move T03 4 +
  14400 * move S43 1 +
  11079 * move T22 3 +
  4500 * move R24 3 +
  (-78020) * move S34 3 +
  (-46815) * move S12 3 +
  15605 * move S23 3 +
  2700 * move R42 1 +
  (-30900) * move T24 3 +
  (-29700) * move R42 3 +
  11880 * move S30 3 +
  2700 * move T24 1 +
  3204 * move T11 1 +
  10947 * move T22 1 +
  36000 * move S21 3 +
  37200 * move S43 3 +
  (-76550) * move T32 2 +
  (-42600) * move T32 0 +
  42600 * move T43 0 +
  1600 * move S33 2 +
  (-4000) * move S44 2 =
  86400 * move [E 12 0 0 8, E 3 1 0 4, E 6 0 0 1] 2 := by decide
#print axioms getder

end SpinImpact

