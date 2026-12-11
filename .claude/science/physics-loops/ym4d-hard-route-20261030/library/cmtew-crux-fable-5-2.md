lead: anthropic/claude-fable-5-2/max mac-mini-worker
lease_until: 2026-12-11T15:20Z

# cmtew-crux-fable (FINISH row 2431): the SU(2) seed E(r) at one physical side

Provenance: claude-fable-5-2, effort max as launched, Mac mini worker, checkout pinned at commit 99205d5e8, started 2026-12-11T03:20Z (date -u). Not an audit. Research-stage working state; no status is granted by this file.

Brief: `ym4d-cmtew-crux-fable/prompt.txt` (Phase W Opus member's order-2 crux run, verbatim). Scripts and data: `ym4d-cmtew-crux-fable/`.

Labels used below: PROVED (complete written proof in this file), CHECKED (by whom), ARGUED, GUESSED, CITED (file and line). A floating-point computation is a guide, never a proof step.

Constraints observed: no subagents; no downloads (lead's footer); committee folders and `library/cmtew-crux-carbon*.md` not read; nothing committed or pushed.

## 0. Log of steps

- Step 0 (03:20Z): read GOAL.md, the head of FINISH.md, queue row 2431 and the brief. Output file created. Memory free 78 percent.

- Step 1 (03:45Z): read the October reading (`library/prior/october-readable-read-2026-12-11.md`, CITED, unchecked): it supplies no finite-volume spectral, two-volume or twist estimate. Read the propagation proof (row 2080, `library/gap-phi-engine-astra62.md` L31-L75). Ran a keyword census of the record before choosing a mechanism (rule 0a): every standard mechanism I listed has rows on file (counts of FINISH rows naming it): Chatterjee's strong-mass-gap mechanism (52), Dobrushin-Shlosman (24), Tomboulis-Yaffe (18), Durhuus-Frohlich (10), lattice bootstrap (16), step scaling (9), pinned-cell stiffness (rows 1007-1016), Hellinger / mutual information / Renyi forms (13 / 5 / 13), half-slab forms (6). So none of these is offered below as new.

## 1. Orientation (kinematics only; nothing in this section is progress)

Notation. F(x) = log Z(x) for a 4-torus with integer periods x = (x_1..x_4) at one coupling; Phi_2(D) = 16 F(D,D,D,D) - F(2D,2D,2D,2D). For a transverse box B and time t, Z(t, B) = Tr T_B^t with T_B positive and trace class (CITED: row 2080 note L41; rows 1930/1932).

(1.1) Fold form, CITED (row 2325 (A)); re-derived here by telescoping: Phi_2 = 8 l_0 + 4 l_1 + 2 l_2 + l_3, l_j = 2 F(D, B_j) - F(2D, B_j) = -log(purity of T_j^D / Tr T_j^D), B_j = (2D)^j D^(3-j).

(1.2) One-box form. With f(D) = F(D^4)/D^4 and f_inf its limit along doublings, P(D) := D^4 (f(D) - f_inf) = sum_{m>=0} 16^-(m+1) Phi_2(2^m D), so Phi_2(D)/16 <= P(D) and Phi_2(D) = 16 P(D) - P(2D) <= 16 P(D). PROVED (telescoping; Phi_2 >= 0 by reflection positivity). The seed is, up to the factor 16, the statement that the finite-size free energy of one cubic torus is at most 1/1600.

(1.3) Coupling-integral form. d/d beta Phi_2(D; beta) = 96 D^4 (E_D(beta) - E_2D(beta)), E_L = mean of Re tr U_p / 2 over the L^4 torus. PROVED (differentiate; 6 L^4 plaquettes). So the seed at (D, beta) is a bound on the finite-size shift of the mean plaquette on the same lattice, integrated over all smaller couplings down to the Kotecky-Preiss range. On file in substance: row 2080's open estimate (9) is of this kind.

(1.4) Antipodal-slice form (D even). Let nu be the law of one time slice of the periodic D x B torus and nu(.|U) the conditional law of the slice at time D/2 given the slice U at time 0. Then purity_D(B) = E_{U,U' iid nu} [ BC(nu(.|U), nu(.|U'))^2 ], BC the Hellinger affinity. PROVED: with f_U(V) = T^(D/2)(U,V) >= 0, T^D(U,U') = <f_U, f_U'> and T^D(U,U) = |f_U|^2, and f_U^2/|f_U|^2 is the density of nu(.|U). Hence l <= E KL(nu(.|U) || nu(.|U')) and 1 - purity <= 4 TV(Law(U_0, U_{D/2}), nu x nu). The record has Hellinger and conditional-law forms (rows 1147-1611, 1843); I claim nothing new here.

Reading of the brief against these forms: every form asks for the same object, the collective low-energy weight at one physical side. I found no kinematic identity that lowers it.

