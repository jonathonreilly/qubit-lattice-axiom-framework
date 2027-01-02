#!/usr/bin/env python3
"""Lens search counts (step 7.4 and step 8.2). NOT a pre-registered test.
Re-run, as one script, of the term searches that were first done inline during steps 6 and 7
(before the pre-registered coverage test). The patterns were written again for this script, so a
count can differ a little from the first inline count. A count is a number of FINISH.md table rows
or of library/**/*.md files with at least one match; a match is not a reading. Read only.
Usage: python3 lens_search_counts.py <LANE>"""
import re, sys, os, glob
lane = sys.argv[1]
terms = [
 ("Durhuus", r"Durhuus"),
 ("Karabali / KKN", r"Karabali|\bKKN\b"),
 ("Singer", r"\bSinger\b"),
 ("deformed YM / adiabatic continuity / double trace", r"[ÜU]nsal|deformed Yang|adiabatic continuity|double[- ]trace"),
 ("femto / small volume", r"femto|small[- ]volume"),
 ("heteroclinic / unstable manifold", r"heteroclinic|unstable manifold"),
 ("Fradkin-Shenker / Osterwalder-Seiler / complementarity", r"Fradkin[-– ]Shenker|Osterwalder[-– ]Seiler|complementarity"),
 ("Higgs", r"\bHiggs\b"),
 ("positive plaquette", r"positive[- ]plaquette"),
 ("heat-kernel / Manton action", r"heat[- ]kernel action|\bManton\b"),
 ("perfect / fixed-point action", r"perfect action|fixed[- ]point action"),
 ("stochastic localisation", r"stochastic locali[sz]ation"),
 ("Polchinski", r"Polchinski"),
 ("a-theorem / Komargodski", r"\ba-theorem|Komargodski"),
 ("3D SU(2) / 3D gauge", r"3D SU\(2\)|three-dimensional SU\(2\)|3D gauge"),
 ("Lanford / Feigenbaum", r"Lanford|Feigenbaum"),
 ("interval arithmetic", r"interval arithmetic"),
 ("Gopfert", r"G[öo]pfert"),
 ("dimensional reduction", r"dimensional reduction"),
 ("paramagnet", r"paramagnet"),
 ("Nielsen / Savvidy", r"\bNielsen\b|Savvidy"),
 ("background field", r"background[- ]field"),
 ("hierarchical", r"hierarchical"),
 ("Koch / Wittwer", r"\bKoch\b|Wittwer"),
 ("Gawedzki", r"Gaw[eę]dzki"),
 ("Dyson-Wilson", r"Dyson[-– ]Wilson"),
 ("Kennedy / Rychkov", r"\bKennedy\b|Rychkov"),
 ("Hogreve", r"Hogreve"),
 ("toron / twist eater / fractional instanton", r"\btorons?\b|twist[- ]eater|fractional instanton"),
 ("helicity modulus / vortex free energy", r"helicity modulus|vortex free energy"),
 ("closed class", r"closed class"),
 ("Lyapunov / c-theorem / monotone quantity", r"Lyapunov|\bc-theorem|monotone quantity"),
 ("gradient flow / Wilson flow", r"gradient flow|Wilson flow"),
 ("Schrodinger functional / step scaling", r"Schr[öo]dinger functional|step[- ]scaling"),
 ("finite-size scaling", r"finite[- ]size scaling"),
 ("(G-SU2) / (FU-B)", r"\(G-SU2\)|\(FU-B\)"),
 ("two-sided", r"two-sided"),
 ("frameless", r"frameless"),
 ("one-form symmetry", r"one-form symmetry|1-form symmetry"),
 ("Polyakov-loop potential / GPY", r"Polyakov[- ]loop potential|\bGPY\b|Gross[-– ]Pisarski"),
 ("NOCRIT", r"NOCRIT"),
 ("Zwanziger", r"Zwanziger"),
 ("Faddeev-Popov", r"Faddeev[-– ]Popov"),
 ("Coulomb gauge", r"Coulomb gauge"),
 ("anti-screening", r"anti-?screen"),
 ("Payne-Weinberger", r"Payne[-– ]Weinberger|Payne and Weinberger"),
 ("fundamental modular", r"fundamental modular"),
 ("ghost", r"\bghost"),
]
finish = [l for l in open(os.path.join(lane, "FINISH.md"), errors="replace").read().split("\n") if l.startswith("|")]
libs = {}
for f in sorted(glob.glob(os.path.join(lane, "library", "**", "*.md"), recursive=True)):
    try: libs[f] = open(f, errors="replace").read()
    except Exception: libs[f] = ""
print(f"FINISH table rows scanned: {len(finish)}; library files scanned: {len(libs)}")
print("term | FINISH rows | library files | first rows")
for name, pat in terms:
    rx = re.compile(pat, re.I)
    rws = [l.split("|")[1].strip() for l in finish if rx.search(l)]
    nl = sum(1 for t in libs.values() if rx.search(t))
    print(f"{name} | {len(rws)} | {nl} | {', '.join(rws[:3])}")
