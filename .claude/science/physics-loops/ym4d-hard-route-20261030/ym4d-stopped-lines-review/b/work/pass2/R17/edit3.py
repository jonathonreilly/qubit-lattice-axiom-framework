"""Edits to R17.md after the second completeness pass (sections 1, 2, 3, 12)."""
import io, os

P = "(SSD)/Mac Storage/Work/Codex/ym4d/review-b/work/pass2/R17.md"
s = io.open(P, encoding="utf-8").read()


def rep(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:90])
    s = s.replace(old, new)


# ---- section 1 ----
rep(
    "Later: not found (searched `M3-L3`, `one-cell norm`, `proposed coarse`, `coarse law`; only repeats that it is open: "
    "gap-forml3-astra62.md:170, gap-wholecell-astra62.md:168). So the only number of form L that lives at the physical length "
    "was never looked at, not even roughly. Mine: see Near misses N1. It is a criterion and not a proof step.",
    "Later: never evaluated (searched `M3-L3`, `one-cell norm`, `proposed coarse`, `coarse law` in the library and the large run files). "
    "It is only named as open: gap-onevertex-astra62.md:198, gap-wholecell-astra62.md:168 and 180, gap-forml3-astra62.md:170 and 180. "
    "cmteh-windowtool-opus.md:307: \"the ball (1) is already unattainable, so M3-L3 (where the massless photon should show) is never reached\". "
    "gap-next-carbon.md:33 sets form L aside because M3-L3 \"faces the same order-one non-abelian barrier\". "
    "So the only number of form L that lives at the physical length was never looked at, not even roughly. "
    "Mine: see Near misses N1. It is a criterion and not a proof step.",
)
rep(
    "Kept (CS:436–437). So a failed form-L test would not count against the gap.\n",
    "Kept (CS:436–437). So a failed form-L test would not count against the gap.\n"
    "- 1.k *Quotients of the group through a flat plaquette field with values in the centre* — AS:196–209. Kept (CS:526–527); "
    "holds with correction (CK:24, 75–77). Existence side, no use for the seed of SU(2).\n"
    "- 1.l *A box coupling defined by a constant Abelian field on the boundary, equation (10)* — AS:219–227 (part of U1). Kept only as a name, "
    "\"A's U1 and test 2\" (CS:409). Later: the calibration of the release is used instead, and row 2061 treats a measured coupling "
    "(FINISH.md:2146). Ultraviolet.\n"
    "- 1.m *No link between form L and (PUR-io)* — AS:299: \"There is no deduction here between the existential one-cell criterion and (PUR-io) "
    "for the actual SU(2) trajectory.\" The merged skeleton says the opposite: \"Agreement (all five): the forms state one fact in different "
    "variables.\" (CS:413). AS does not say this, and check 2059 corrects it (section 12, 12.b).\n",
)

# ---- section 2 ----
rep(
    "(row 720, FINISH.md:807) and \"a sign alone gives no rate\" (gap-mini-neutral2-fable.md:188).\n",
    "(row 720, FINISH.md:807) and \"a sign alone gives no rate\" (gap-mini-neutral2-fable.md:188).\n"
    "- 2.l *A roughness weight on the block links, with the tail bound for rough plaquettes (Theorem GD) as Lyapunov function*, for LEAF-5 — "
    "CB:320, CB:445: \"a translation- and gauge-invariant link-local roughness metric $g_*$\". **Not kept** for the slab contraction; CS:851 keeps "
    "\"a roughness weight read on block-averaged data\" for another method. Later: not found (`roughness metric`, `roughness-weight`, `roughness weight`). "
    "Mine: no metric is written down, so there is nothing to start. For a free photon the response of the middle slice is a linear map with spectral "
    "radius 1/2 for every slab length, and a contraction constant is never below the spectral radius, whatever the metric. So a metric cannot replace the "
    "missing mass. No loss.\n"
    "- 2.m *Mechanism for LEAF-4* — CB:442: \"second-order Casimir/Ricci Schwinger-Dyson drift only in the regime $\\Sigma_v(m) \\ge x_{\\mathrm{cross}} \\gg 1$\". "
    "**Not kept.** Later: not found as a drift of a stiffness (`Ricci`, `Casimir`, `Schwinger-Dyson`; the later uses are single-scale curvature and marked loops, "
    "cmteg-signedpressure-opus.md:11–18). Mine: by its own words it works only at weak coupling, so it would return the one-loop flow.\n"
    "- 2.n *No consumer for a bare coupling floor* — CB:41. Kept as D9 (CS:994–997); agrees with the brief.\n",
)

# ---- section 3 ----
rep(
    "In CS only the words \"a variational trial measure for an upper bound\" (CS:875). The specific trial measure "
    "(filled lowest Landau mode, \"magnetic vortex-liquid state\", NE:263) was **not kept**.",
    "In CS only the words \"a variational trial measure for an upper bound\" (CS:875). The specific trial measure "
    "(filled lowest Landau mode, \"magnetic vortex-liquid state\", NE:263) was **not kept**. Before: the unstable mode was idea 11 of row 859, "
    "marked \"no step from saddle to free energy\" (gap-brainstorm-max.md:290, 533), and row 1528 proved on the lattice that the constant twisted flux is a "
    "saddle (gap-mech-attack-neon-check-opus.md:76–82). NE's trial measure would be the missing step from saddle to free energy.",
)
rep(
    "The Landau-mode trial measure itself: not found (searched `Nielsen`, `Ambj`, `Landau`, `trial measure`, `Savvidy`).",
    "The Landau-mode trial measure itself: not found (searched `Nielsen`, `Ambj`, `Landau`, `trial measure`, `Savvidy`; in the large run files `Landau` "
    "is the gauge only). Row 2453 uses Gaussian trial laws for whole-torus pressures at weak coupling "
    "(ym4d-fresh-attack-astra63/build.md:36264, 42007), not this state.",
)
rep(
    "- 3.l *RECON-L1 to L3, UV-L1 to L3*. Existence side; kept (CS:308–328, 636–658, 717–739).\n",
    "- 3.l *RECON-L1 to L3, UV-L1 to L3*. Existence side; kept (CS:308–328, 636–658, 717–739).\n"
    "- 3.m *Lattice version of the negative mode* — NE:231: \"lattice Cartan-background counterpart routine\". Already on file for the twisted box "
    "(row 1528, see 3.d). A quadratic statement; no step to the free energy.\n",
)
# ---- section 12 ----
rep(
    "- *\"Use an extraction theorem before substituting this quantifier into CUB or Stage 2.\"* (CK:105): not found later (searched `extraction theorem`). Consumer side.\n",
    "- *\"Use an extraction theorem before substituting this quantifier into CUB or Stage 2.\"* (CK:105) and *\"Matching those cutoffs with the continuum "
    "witnesses remains necessary.\"* (CK:71): **closed later** for the scalar SU(2) sector. The fixed-observable export holds along a subsequence of every "
    "infinite set of cutoffs (record/lean/gapchain/GapChain/PurIo.lean:389–394), and row 2344 proves in the kernel that the cubic seed on an infinite set of "
    "cutoffs gives the gap on witnesses inside that set (FINISH.md:2435). CS:115–116 still lists it as needed.\n",
)
rep(
    "- *Matching of the good cutoffs with the continuum witnesses, M0-G, wide fields* (CK:71, 126–128): existence side; later replaced by the release (FINISH.md:2147).\n",
    "- *M0-G and wide fields* (CK:71, 126–128): existence side; later replaced by the release (FINISH.md:2147).\n",
)
rep(
    "- *The tensor and limit arguments of form L* \"remain author-only\" (CK:133). Later checked: see the line on row 2290 below.\n",
    "- *The tensor and limit arguments of form L* \"remain author-only\" (CK:133). Later: no check of the criterion itself (AS:46–110) by another provider was found. "
    "The point is moot: rows 2256, 2266, 2273 and 2290 show that references which are products over registers and shells cannot meet the ball 1/[100(D+1)] at weak "
    "coupling (FINISH.md:2342, 2352, 2359, 2376; cmteh-windowtool-opus.md:307).\n",
)

io.open(P, "w", encoding="utf-8").write(s)
print("ok", len(s))
