# Repo search

The lead's repository search covered `main` and the open YM4D PR branches `pr/10114`, `pr/10133`, `pr/10134`, and `pr/10141`. The available digest, `library/prior/repo-search-2026-11-08.md`, is a retrospective for an unrelated task and contains no source paths or findings for this target. The FINISH row 1740 also gives no paths under “Repo prior work.” I checked that row, the digest, and the lane notes below; no task-specific branch file was named to fetch.

Closest repository hits:

- `library/gap-largen-lv2-fable.md` treats the large-\(N\) critical-size estimate as unverified and gives a rough, unreferenced size estimate. It is not a literature check. This note supplies primary numerical data over part of the requested coupling range.
- `library/gap-largen-ps-tool-fable-check-astra62.md` gives the one-plaquette Gross–Witten–Wadia formulas, but it does not verify the original paper's convention or distinguish that model from four-dimensional Wilson theory. This note checks that distinction against the original source.
- `library/prior/gap-tests-lit.md` discusses finite-\(N\) bulk and mixed-action literature. It does not give the large-\(N\) normalization, the Kiskis–Narayanan–Neuberger critical-size data, or the requested evidence classification.
- The other large-\(N\) literature note, `library/prior/gap-largen-lit-luna.md`, gives context on reduction but not these transition thresholds or source locators. No matching owner appeared in `library/open-registry.md`.

I searched the Sussman–Alpoge outline index, its cited source ranges, and the CA-I index for the named authors and transition topics. They did not supply these primary-literature facts. I use no scientific claim from those texts here. The outline and complete account are by Ethan Sussman and Levent Alpoge, with Claude and Codex as authors of their text.

# Convention

Use the lane's convention throughout:

\[
\lambda=g_0^2N,\qquad b_{\rm lane}=\beta_{\rm tr}=2/\lambda,
\]

so the plaquette term has coefficient \(N b_{\rm lane}\,\mathrm{ReTr}\,U_p\). The Kiskis–Narayanan–Neuberger (KNN) and Lucini–Teper–Wenger (LTW) papers quote \(b_{\rm paper}=1/\lambda\). Thus \(b_{\rm lane}=2b_{\rm paper}\). In the conventional Wilson notation \(\beta_W=2N/g_0^2\), this is also \(b_{\rm lane}=\beta_W/N^2\).

# 1. Centre breaking on small periodic four-tori

KNN study the symmetric periodic \(L^4\) Wilson lattice and its \(Z_N^4\) centre symmetry. At fixed \(L\), they find a sequence of large-\(N\) phases. The transition from `0c` to `1c` breaks one centre factor as the coupling increases. Their reported critical couplings are Monte Carlo estimates at finite \(N\), interpreted as large-\(N\) transition values. They are not rigorous results.

Table I reports the `0c` to `1c` transition brackets below. I doubled the paper's \(b=1/\lambda\) values to give the lane convention. The separate entries at the same \(L\) are different simulated \(N\).

| Period \(L\) | KNN paper bracket(s), \(b=1/\lambda\) | Lane bracket(s), \(b_{\rm lane}=2/\lambda\) |
|---:|---:|---:|
| 5 | 0.3470–0.3480 (N=31); 0.3473–0.3485 (N=41) | 0.6940–0.6960; 0.6946–0.6970 |
| 6 | 0.3510–0.3520 (N=31) | 0.7020–0.7040 |
| 7 | 0.3560–0.3568 (N=31) | 0.7120–0.7136 |
| 8 | 0.3590–0.3610 (N=23); 0.3595–0.3605 (N=31) | 0.7180–0.7220; 0.7190–0.7210 |
| 9 | 0.3630–0.3655 (N=23); 0.3635–0.3650 (N=27); 0.3630–0.3660 (N=31) | 0.7260–0.7310; 0.7270–0.7300; 0.7260–0.7320 |
| 10 | 0.3662–0.3678 (N=23) | 0.7324–0.7356 |

**Locator:** J. Kiskis, R. Narayanan, and H. Neuberger, “Does the crossover from perturbative to nonperturbative physics in QCD become a phase transition at infinite N?”, *Physics Letters B* 574 (2003), 65–74, [arXiv:hep-lat/0308033](https://arxiv.org/abs/hep-lat/0308033). See Eq. (1) for the action and paper coupling; Table I for the transition brackets; Fig. 5 for the plotted \(L_c(b)\); and Eqs. (14), (16) for the two-loop scaling form. Their scaling discussion says the asymptotic regime is not reached for the available sizes (around \(L=10\)). The scaling curve is therefore not a table of measured critical sizes.

This gives reported data inside the requested lane interval \([0.5,1]\), over approximately \(b_{\rm lane}=0.694\) to \(0.736\). The paper does not report critical sizes across the rest of that interval. Do not infer them from the asymptotic scaling curve as controlled values. KNN report that finite-\(N\) shifts are small compared with their transition brackets, but their runs do not settle the transition order in every case.

The original Eguchi–Kawai reduction argument is conditional on unbroken centre symmetry (and translation symmetry in the reduced formulation); it does not prove that the periodic one-site or small-torus theory keeps that symmetry. See T. Eguchi and H. Kawai, “Reduction of dynamical degrees of freedom in the large N gauge theory,” *Physical Review Letters* 48 (1982), 1063–1066, [doi:10.1103/PhysRevLett.48.1063](https://doi.org/10.1103/PhysRevLett.48.1063). The later numerical failure of the original reduction at weak coupling and the centre-breaking phases are simulation evidence, not a rigorous theorem. Twisted reduction changes the boundary/twist setup; it is not evidence that the untwisted small periodic torus remains centre symmetric.

# 2. Four-dimensional Wilson bulk transition

For the four-dimensional Wilson plaquette action, the strong-to-weak coupling bulk transition changes from a rapid crossover at SU(2–3), to a more pronounced crossover at SU(4), a weak first-order transition at SU(5), and a robust first-order transition for SU(\(N\ge6\)) in the simulations of LTW. The large-\(N\) transition is not a deconfinement transition and does not break the centre symmetry. The evidence that it survives to \(N=\infty\) is numerical: LTW use twisted Eguchi–Kawai data and an \(O(1/N^2)\) extrapolation. This is not a rigorous proof of the transition or of its order at infinite \(N\).

LTW give

\[
 b_{\rm paper,b}(N=\infty)=\lambda_b^{-1}=0.3596(2),
 \qquad b_{\rm lane,b}=0.7192(4).
\]

**Locator:** B. Lucini, M. Teper, and U. Wenger, “Properties of the deconfining phase transition in SU(N) gauge theories,” *JHEP* 0502 (2005) 033, [arXiv:hep-lat/0502003](https://arxiv.org/abs/hep-lat/0502003). Section 10 gives the SU(2–6) order evidence and Eq. (58) the twisted-reduction large-\(N\) extrapolation. Table 16 reports finite-volume hysteresis endpoints for \(5\le N\le12\). For \(N\ge6\), the authors say the interface tension is large and their runs see hysteresis rather than a direct determination of the transition; the inferred \(\beta_b\) then has a large uncertainty. For example, converting Table 16's SU(6), \(44\) endpoints \(24.100(25)\) and \(24.475(25)\) with \(b_{\rm lane}=\beta_W/N^2\) gives nominal endpoints \(0.6694\) and \(0.6799\); the quoted \(0.025\) errors in \(\beta_W\) are about \(0.0007\) each after conversion. This finite-run interval is a metastability bracket at that volume, not an infinite-volume critical point. Other rows have volume- and run-dependent brackets. No single universal “metastability window” is established by that table.

A second numerical large-\(N\) determination is M. Campostrini, “The large-N phase transition of lattice SU(N) gauge theories,” *Nuclear Physics B Proceedings Supplements* 73 (1999), 724–726, [arXiv:hep-lat/9809072](https://arxiv.org/abs/hep-lat/9809072), [doi:10.1016/S0920-5632(99)85185-8](https://doi.org/10.1016/S0920-5632(99)85185-8). Its Table 1 and Fig. 3 give finite-\(N\) twisted-Eguchi–Kawai transition estimates and a linear fit in \(1/N^2\) to \(b_{\rm paper}=0.3596(2)\). This is corroborating simulation evidence, not an independent rigorous result.

Modified actions change this lattice artifact. The mixed fundamental–adjoint action is a phase-diagram deformation, not a theorem that every choice removes every bulk transition. Bhanot and Creutz use Monte Carlo on a four-dimensional SU(2) fundamental–adjoint action and find first-order lines meeting at a triple point and ending at a critical endpoint; this is not a large-\(N\) proof of removal. See G. Bhanot and M. Creutz, “Variant actions and phase structure in lattice gauge theory,” *Physical Review D* 24 (1981), 3212, [doi:10.1103/PhysRevD.24.3212](https://doi.org/10.1103/PhysRevD.24.3212), abstract and phase diagram.

For SU(3), a negative adjoint plaquette coefficient has been used to avoid the bulk phase in particular simulations. In a convention that writes this coefficient as \(\gamma\), this is the \(\gamma<0\) direction; the numerical boundary depends on the action normalization and is not a universal critical value. Rindlisbacher, Rummukainen, and Salami state this prior result and test a different one-parameter family of actions; their simulations find the latter action removes the bulk transition for pure-gauge SU(2), pure-gauge SU(5), and their fermionic SU(3) case. These are action- and setup-specific numerical results, not a general theorem for all \(N\) or all negative adjoint couplings. See T. Rindlisbacher, K. Rummukainen, and A. Salami, “Bulk-preventing actions for SU(N) gauge theories,” [arXiv:2306.14319](https://arxiv.org/abs/2306.14319), Introduction (negative-adjoint statement) and Sec. III / Eq. (15) (their distinct bulk-preventing action and simulation results).

Do not use the metastability window reported for the quenched Eguchi–Kawai model as the Wilson-theory window. Bringoltz and Sharpe study that reduced QEK model. They explicitly distinguish its transition coupling from the pure-theory bulk transition. See M. Bringoltz and S. R. Sharpe, “Breakdown of large-N quenched reduction in SU(N) lattice gauge theories,” [arXiv:0805.2146](https://arxiv.org/abs/0805.2146), Sec. V.5 and Fig. 16 / Tables VII–VIII. Their numbers concern QEK, not the ordinary four-dimensional periodic Wilson lattice.

# 3. Gross–Witten–Wadia one-plaquette transition

For the one-plaquette unitary matrix model, the large-\(N\) transition is analytic and occurs at \(\lambda=g^2N=2\) in the Gross–Witten normalization. Thus the lane value is \(b_{\rm lane}=2/\lambda=1\). This is an exact solution of the matrix integral in the large-\(N\) limit. It is not a transition value for the four-dimensional Wilson lattice.

**Locator:** D. J. Gross and E. Witten, “Possible third-order phase transition in the large N lattice gauge theory,” *Physical Review D* 21 (1980), 446–453, [doi:10.1103/PhysRevD.21.446](https://doi.org/10.1103/PhysRevD.21.446). The one-plaquette solution gives the critical 't Hooft coupling \(\lambda=2\) and a third-order free-energy singularity. E. Wadia's independent unitary-matrix treatment is “N = infinity phase transition in a class of exactly soluble model lattice gauge theories,” *Physics Letters B* 93 (1980), 403–410, [doi:10.1016/0370-2693(80)90353-6](https://doi.org/10.1016/0370-2693(80)90353-6); its quoted parameter is normalized differently, so its numerical coupling should not be copied into the lane convention without translating the action.

# Evidence boundary

The KNN centre-breaking thresholds and LTW bulk-transition data are numerical. Twisted reduction and large-\(N\) extrapolations support the quoted limits, but they do not make those four-dimensional lattice claims rigorous. The one-plaquette Gross–Witten integral is analytically solved at large \(N\). The Eguchi–Kawai equivalence is a conditional large-\(N\) argument, not a proof of centre stability. No proof or computation is offered here. This note records literature evidence only and grants no scientific or audit status.

Downloaded papers remain in the task's scratch directory under `/tmp`; no paper was copied into the repository.
