import BandStrongEdges
import StripBounds

/-! FINISH 1957. The imports are the unchanged finite certificates in carbon5
and ym4d-irx. This file checks the new numerical comparisons with natural
integers, including the exact larger endpoint read from the packed Carbon
table. Geometry, Haar integration, series convergence and pressure comparison
are the hand arguments in the research note. -/
namespace YM4D.CoreField

open Carbon5.BandStrongEdges
open YM4D.IRX (frac below)

set_option maxRecDepth 8192
set_option maxHeartbeats 0

theorem orbitArithmetic :
    128 * 15 < 16 * 127 ∧
    7^4 * 27000 = 49^2 * 15^3 * 8 ∧
    4 * 49 * 128 < 27000 ∧
    17 * 49 = 833 ∧ 16 * 27000 = 432000 ∧
    833 * 512 < 432000 ∧
    32 * 27000 = 864000 ∧ 49 * 16384 < 864000 ∧
    49 * 2048 + 864000 < 2 * 864000 ∧
    36 + 16 < 64 ∧ 64 < 5 * 15 := by
  decide +kernel

theorem seriesBudgets :
    4 * 6 = 24 ∧
    2^46 < 2^47 - 1 ∧
    64 * (2^21 + 1) < 2^67 ∧
    64 * (2^28 + 1) < 2^74 := by
  decide +kernel

theorem localPlaquette :
    3 * 64 * 6^4 = 248832 ∧ 250 * 248832 = 62208000 ∧
    2 * 21 < 64 ∧ 16 * 128 * 243 = 2 * 248832 ∧
    3 * 17 * 2^2 * 157464 = 17 * 32 * 243^2 ∧
    17 * 8192 < 157464 ∧ 3 * 5 * 2 * 1296 = 5 * 32 * 243 ∧
    5 * 256 < 1296 ∧ 9 * 5 * 2 * 432 = 5 * 32 * 243 ∧
    8 * 2 < 243 ∧ 8192 < 2^27 ∧ 2 * 64 < 8192 := by
  decide +kernel

/-- Numerator and denominator of the one-face Haar mean through degree eight.
Each omitted positive tail is bounded by the exponential tail from degree nine. -/
private def headEnclosure (n d lo hi : Nat) : Bool :=
  let den := frac 1 1 + frac (n^2) (8 * d^2) + frac (n^4) (192 * d^4) +
    frac (n^6) (9216 * d^6) + frac (n^8) (737280 * d^8)
  let num := frac n (4 * d) + frac (n^3) (48 * d^3) +
    frac (n^5) (1536 * d^5) + frac (n^7) (92160 * d^7)
  let tail := frac (10 * n^9) (362880 * d^8 * (10 * d - n))
  below (frac (248832 * lo) (10^12) * (den + tail)) num &&
    below (num + tail) (frac (248832 * hi) (10^12) * den)

theorem targetHeads :
    headEnclosure 11 25 438541 438542 = true ∧
    headEnclosure 13201 30000 438574 438575 = true ∧
    2048 * 438575 * 10000 < 9 * 10^12 ∧
    3 * 17 * 9^2 * 750000 < 32 * 10000^2 ∧
    4 + 20 * 6 = 31 * 4 ∧
    (below (frac 31 (6 * 10^18) + frac (3 * 65 * 9^4) (32^2 * 10000^4))
      (frac 1 (10^12)) = true) ∧
    (below (frac 1 750000 + frac 480 (10^12) + frac 1 (2^27))
      (frac 1 64) = true) := by
  decide +kernel

private def smallTau := frac (20001 * 441) (20000 * 440)

/-- Denominator positivity and the strict 199/200 ratio for (17).
Move the term in tau to the left before cross-multiplying. -/
theorem smallSquare :
    (below (frac 31 5 * smallTau) (frac 36 5) &&
     below ((frac 83 85 + frac 199 200 * frac 31 5) * smallTau)
       (frac 199 200 * frac 36 5) &&
     below (frac 11 25 + frac 1 30720) (frac 13201 30000) &&
     below (frac 13201 30000) (frac 441 1000) &&
     below (frac (20001^11) (20000^11)) (frac 2 1)) = true := by
  decide +kernel

theorem smallScale :
    8 * 2400 * 3 * 200 * 20001 < 2^38 ∧
    8 * 209 * 20000 ≤ 2^25 ∧
    4 + 4 * 25 + 38 + 67 = 209 ∧
    2400 * 2 * 2 * 12 * 2 * 104 * 200 < 4 * 2^31 := by
  decide +kernel

private def stripOK (n d j : Nat) : Bool :=
  let tau := frac n d
  let q := frac (j - 1) j
  below (frac 31 5 * tau) (frac 36 5) &&
    below ((frac 83 85 + q * frac 31 5) * tau) (q * frac 36 5)

theorem shorterSides :
    stripOK (351 * 13201 * 25) (350 * 30000 * 11) 400 = true ∧
    stripOK (1001 * 441 * 25) (1000 * 1000 * 11) 40000 = true ∧
    8 * 2400 * 3 * 400 * 351 < 2^33 ∧
    8 * 2400 * 3 * 40000 * 1001 < 2^42 ∧
    8 * 350 * 23 ≤ 2^16 ∧ 8 * 1000 * 32 ≤ 2^18 ∧
    2 + 4 * 16 + 33 + 6 * 2 + 27 = 6 * 23 ∧
    2 + 4 * 18 + 42 + 6 * 2 + 64 = 6 * 32 := by
  decide +kernel

private def bulkNumerator := bulkNum2L data5041 x5041Num cs5041Num cc5041Num
private def bulkDenominator := bulkDen2L data5041
private def qNumerator := bulkNumerator * 2147483648 + 46135 * bulkDenominator
private def qDenominator := bulkDenominator * 2147483648
private def squareLinks := 6 * (2^40)^2 + 2 * 2^40

theorem carbonMargin :
    0 < qNumerator ∧ qNumerator < qDenominator ∧
    qDenominator < 4096 * (qDenominator - qNumerator) ∧
    qNumerator * 70514118396246650000000000000000000000000000000 =
      qDenominator * 70495498379383436209141728873986437041873072619 := by
  decide +kernel

private def yNumerator :=
  5041 * (qDenominator * 30720 * squareLinks) + 10000 * (qDenominator - qNumerator)
private def yDenominator := 10000 * (qDenominator * 30720 * squareLinks)

theorem certifiedEndpoint :
    0 < yDenominator ∧
    5041 * yDenominator < 10000 * yNumerator ∧
    5 * yNumerator < 3 * yDenominator ∧
    480 * 64 = 30720 ∧
    yNumerator * 2244657869939571371826533643946644127875072000000000000000000000000000000000 =
      yDenominator * 1131532032236537928537755609913505964864232825741551181589430508994018132483 := by
  decide +kernel

theorem largeScales :
    10^47 * 2^74 < 2^234 ∧ squareLinks < 2^83 ∧ 6 * squareLinks < 2^86 ∧
    8 * (2^40 + 3) ≤ 2^44 ∧
    16 + 8 * 2^86 * 4 * 2^235 * 2^279 < 2^606 ∧
    8 * 2^278 * 2048 = 2^292 ∧
    4 + 4 * 292 + 606 + 270 = 2048 ∧
    16 + 8 * 2^86 * 4 * 2^13 * 2^57 < 2^162 ∧
    8 * 2^56 * 512 = 2^68 ∧
    4 + 4 * 68 + 162 + 74 = 512 := by
  decide +kernel

theorem fixedSideObstruction :
    (below (frac 9 5 * frac 11 25 * frac 11 25 + frac 1 16) (frac 1 2) = true) ∧
    120 * 5040 < 5040 + 5 * 5040 + 5^2 * 2520 + 5^3 * 840 +
      5^4 * 210 + 5^5 * 42 + 5^6 * 7 + 5^7 ∧
    8 * 20001 = 160008 ∧ 45 * 160008 = 7200360 ∧
    45 * 32 = 1440 ∧ 45 + 180 * 10 * 2^2 = 7245 := by
  decide +kernel

theorem fineTaylor :
    2 * 8^2 < 3 * 7^2 ∧
    576000 * 5 * 3^13 * 70 * 187128906250 =
      59049 * (2 * 5^13 * 6227020800 * 67) ∧
    59049 * 2^19 < 187128906250 := by
  decide +kernel

#print axioms orbitArithmetic
#print axioms seriesBudgets
#print axioms localPlaquette
#print axioms targetHeads
#print axioms smallSquare
#print axioms smallScale
#print axioms shorterSides
#print axioms carbonMargin
#print axioms certifiedEndpoint
#print axioms largeScales
#print axioms fixedSideObstruction
#print axioms fineTaylor

end YM4D.CoreField
