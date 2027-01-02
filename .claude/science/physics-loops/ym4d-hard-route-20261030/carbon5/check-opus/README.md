# Independent check scripts for Carbon row 1885 (Opus check row 1894)

Written by the Claude Opus 5.5 checker. See library/gap-band-carbon-check-opus.md.

- fsq.py, fsq2.py, run4.py: an exact finite-square certificate on explicit tori, with the root solved once per exterior event. It gives the corrected q_max values 0.994957, 0.992114, 0.996131 and 0.984503. Carbon's generator used an untransposed matrix in `get_root_dual`. Run `python3 -I run4.py <this folder>`.
- bulk.py: independent recheck of the committed bulk tables for the height edges.
- majorant.py: the corrected Section 2 walk majorant. Its event cap is 10.79 < 20. Carbon's own majorant inequalities (also encoded in Lean `section2Majorant_valid`) are wrong in three rows.
- bessel.py: proved rational enclosures of the c_self and c_cross pairs.

Floats appear only as guides; each decisive comparison is an exact Fraction check.
