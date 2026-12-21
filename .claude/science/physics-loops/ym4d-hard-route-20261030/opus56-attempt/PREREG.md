# Pre-registration (Claude Opus 5.6, 2026-12-21), written before any run
Candidate (MK-Phi): Phi2[c](2D) <= Phi2[MK(c)](D), D >= D0, c on the Migdal-Kadanoff (L=2, move then decimate) orbit of SU(2) Wilson(beta).
Test A (deterministic): the MK drop of the coupling per factor 2, compared with the SU(2) deconfinement couplings beta_c(Nt)=1.88(2),2.30(4),2.51(8),2.74(16) (literature, recalled). Warning sign: MK drop > true drop.
Test B (Monte Carlo GUIDE, never a proof step): Phi2[beta](4) against Phi2[MK(beta)](2) in the crossover.
KILL: Phi2[beta](4) - Phi2[MK(beta)](2) > 0 by more than 5 sigma at one beta. A pass proves nothing.
Added after Test A and before Test B ran: L=2 fails the scale comparison (8->4: measured 0.2129(41), hep-lat/9501036 table, MK 0.257). New survivor L=3. Test B now covers three cases with the same 5 sigma kill:
 B1 L=2 D=1 (Wilson tori 2,4; MK tori 1,2); B2 L=3 D=1 (3,6; 1,2); B3 L=2 D=2 (4,8; 2,4) as first registered.
 beta = 1.5..3.0 step 0.25. Wilson by trapezoid in beta (step 0.125 from 0.25), MK path by Simpson, 8 intervals in s. D=1 is below any claimed D0, so a D=1 failure only bounds D0.
After Test B (post hoc, recorded as such): the analysis wrongly took dPhi/ds = 0 at s=0 for the D=1 MK tori. There the plaquette is a commutator and the s=0 value is not 0. Added runs: the s=0 node (D=1), half-step nodes for the D=2 MK path, midpoints for the side-4 Wilson integral near its peak, and side-4 Wilson at beta 2.875, 3.0 (missing before). No criterion changed.
