lead: anthropic/claude-opus-5-5 laptop lead (digest of a Grok 4.7 headless run, reasoning effort high, 2026-11-29 12:15-12:50Z)
written: 2026-11-29T12:50:57Z (date -u)

# Row 1844: literature twin of row 1838 (Grok), digest

The lead ran Grok 4.7 headless on the same question as Luna row 1838 (do the open-cell thresholds of rows 1833/1837 track known transitions, mean-field values or strong-coupling radii?). This file is the lead's digest of Grok's final answer. Grok's raw output stays outside the repository. Every arXiv id below was checked by the lead against the arXiv abstract page (title and authors match). Items Grok marked as abstract-only or not opened are marked so.

## Verified references (arXiv abstract pages checked by script)

| id | title | authors |
|---|---|---|
| hep-lat/0210010 | Compact QED under scrutiny: it's first order | Arnold, Bunk, Lippert, Schilling |
| hep-lat/0011058 | Finite size scaling analysis of compact QED | Arnold, Lippert, Neuhaus, Schilling |
| 1110.4210 | On the phase structure of five-dimensional SU(2) gauge theories with anisotropic couplings | Knechtli, Luz, Rago |
| hep-lat/9607041 | Finite size analysis of the pseudo specific heat in SU(2) gauge theory | Engels, Scheideler |
| hep-lat/9610022 | Stability of the Bulk Phase Diagram of the SU(2) Lattice Gauge Theory with Fundamental - Adjoint Action | Datta, Gavai |

Journal references Grok cites (not checked by the lead): Drouffe and Zuber, Phys. Rep. 102 (1983) 1; Creutz, Phys. Rev. Lett. 43 (1979) 553 (abstract only); Lautrup and Nauenberg, Phys. Lett. B 95 (1980) 63 (abstract only); Bhanot and Creutz, Phys. Rev. D 24 (1981) 3212 (abstract only); DeGrand and Toussaint, Phys. Rev. D 22 (1980) 2478 (abstract only); Falcioni et al. (not opened).

## Numbers (Grok's reading; units b = Wilson beta)

- Measured: 4D compact U(1) first order at beta_T = 1.0111331(21) (hep-lat/0210010); 5D SU(2) bulk first order near 1.64 (1110.4210); 4D SU(2) crossover beta_co = 2.23(2) (hep-lat/9607041); 3D compact U(1) confines (Polyakov; DeGrand-Toussaint); K7 line ends at a critical endpoint (Bhanot-Creutz; coordinates only from secondary sources, about (1.5, 0.9)).
- Mean field (Drouffe-Zuber 1983): lowest order 4D U(1) 1.216, 5D SU(2) 2.120, 4D SU(2) 2.826; with one-loop corrections (their Table 13) 4D U(1) 1.03, 5D SU(2) 1.77, 4D SU(2) no crossing.
- Strong-coupling series: only an Osterwalder-Seiler-type sufficient radius with an unevaluated constant; series singularities: 4D U(1) specific-heat singularity at beta about 0.98-1.01; 4D SU(2) Pade structure at beta about 2.1-2.4, and (Falcioni et al., not opened) a complex singularity at t about 0.47 +- 0.05 i, i.e. beta about 2.2 +- 0.32 i.
- No local, single-cell or Bethe-lattice criterion in the opened sources sits between the strong-coupling radius and the transition and orders 4D U(1) < 5D SU(2) < 4D SU(2). The Bethe tree of cubes is solved only for Z_2.

## Lead's comparison with row 1837 (ARGUED)

Cell thresholds (own share) 4D U(1) 1.56, 5D SU(2) 2.17, 4D SU(2) 2.14, 3D U(1) 1.47. Agreement with Luna row 1838: no systematic tracking of measured transitions. The ORDER 4D U(1) < 5D SU(2) < 4D SU(2) matches lowest-order mean field at the matched share (1.56 < 1.95 < 2.14 vs 1.216 < 2.120 < 2.826), but the values do not scale together (ratios 1.28, 0.92, 0.76). The one numerical near-match is 4D SU(2): cell 2.14, crossover 2.23(2), and a strong-coupling series singularity near Re beta = 2.2 (not opened). Open question this leaves: whether the cell threshold 2.14 is a local shadow of that complex series singularity (both are character-expansion objects).

RESULT: Grok twin of row 1838 agrees: the cell thresholds do not track transitions, mean-field values or series radii in general; 5 arXiv ids verified; the 4D SU(2) near-match (2.14 vs crossover 2.23 and a series singularity near Re beta 2.2, unopened source) is the one coincidence left, and it is between character-expansion objects.
