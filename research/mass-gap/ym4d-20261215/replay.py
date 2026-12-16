"""Replay the recorded finite diagnostic groups. No continuum inference."""
import argparse
from difflib import unified_diff
from pathlib import Path
import platform
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
EXTRA = ROOT / "followup"

# The two original drivers have their own headings, order and closing lines.
# The other logs were made by running scripts directly in followup/.
DIRECT = {
    "SCALAR33.txt": ("scalar33", ""),
    "DIVERGENCE33.txt": ("divergence33", ""),
    "WINDOWS33.txt": ("windows33", ""),
    "SYMMETRIC33.txt": ("symmetric33", ""),
    "PERIOD33-RECT.txt": ("period33-rect", ""),
    "PERIOD33-EXT.txt": ("period33-ext", ""),
    "TENSORS33.txt": ("tensors33", ""),
    "PAIRS33.txt": ("pairs33", ""),
    "PERIOD33.txt": ("period33", ""),
    "RESPONSE33.txt": ("response33", ""),
    "WARD33.txt": ("ward33", ""),
    "SIMULTANEOUS32.txt": ("simultaneous32", ""),
    "PLANE32.txt": ("plane32", ""),
    "PLANES31.txt": ("planes31", ""),
    "JET31.txt": ("jet31", ""),
    "SHIFT30.txt": ("shift30", ""),
    "EXTERIOR30.txt": ("exterior30", ""),
    "ARRAY30.txt": ("array30", ""),
    "SHELL30.txt": ("shell30", ""),
    "PACKING30.txt": ("packing30", ""),
    "TENSOR30.txt": ("tensor30", ""),
    "FLOW30.txt": ("flow30", ""),
    "LIFT30.txt": ("lift30", ""),
    "THERMO30.txt": ("thermo30", ""),
    "ACTIVATION30.txt": ("activation30", ""),
    "PACKING29.txt": ("packing29", ""),
    "FOLD29-SEAM.txt": ("fold29-seam", ""),
    "LIFT29.txt": ("lift29", ""),
    "CHARGE29.txt": ("charge29", ""),
    "GRAM29.txt": ("gram29", ""),
    "FOLD29.txt": ("fold29", ""),
    "MARKS29.txt": ("marks29", ""),
    "PARITY28.txt": ("parity28", ""),
    "COARSE28-DISCRETE.txt": ("coarse28-discrete", ""),
    "COARSE28.txt": ("coarse28", ""),
    "KINETIC28-DENSITY.txt": ("kinetic28-density", ""),
    "KINETIC28.txt": ("kinetic28", ""),
    "WEDGE28.txt": ("wedge28", ""),
    "ARITHMETIC28-BAND.txt": ("arithmetic28-band", ""),
    "ARITHMETIC28.txt": ("arithmetic28", ""),
    "ALPOGE28.txt": ("alpoge28", ""),
    "TRIANGLE28.txt": ("triangle28", ""),
    "DECODED27-ROTATE.txt": ("decoded27-rotate", ""),
    "BRIDGE27-PARITY.txt": ("bridge27-parity", ""),
    "INDEPENDENT27-CHI.txt": ("independent27-chi", ""),
    "ALPOGE27.txt": ("alpoge27", ""),
    "DECODED27-TILT.txt": ("decoded27-tilt", ""),
    "BRIDGE27.txt": ("bridge27", ""),
    "TENSOR27.txt": ("tensor27", ""),
    "INDEPENDENT27-DENSE.txt": ("independent27-dense", ""),
    "INDEPENDENT27.txt": ("independent27", ""),
    "DECODED27.txt": ("decoded27", ""),
    "HEAT27.txt": ("heat27", ""),
    "KINETIC27.txt": ("kinetic27", ""),
    "ALPOGE26-SPECTRUM.txt": ("alpoge26-spectrum", ""),
    "REVERSE26-BRIDGE.txt": ("reverse26-bridge", ""),
    "ALPOGE26-POLY.txt": ("alpoge26-poly", ""),
    "COLOR26-POLY.txt": ("color26-poly", ""),
    "REVERSE26.txt": ("reverse26", ""),
    "TENSOR26.txt": ("tensor26", ""),
    "HEAT26.txt": ("heat26", ""),
    "ENDPOINT26-NEUTRAL.txt": ("endpoint26-neutral", ""),
    "ALPOGE26.txt": ("alpoge26", ""),
    "COLOR26.txt": ("color26", ""),
    "DECODED26.txt": ("decoded26", ""),
    "ENDPOINT26.txt": ("endpoint26", ""),
    "ALIGNED26.txt": ("aligned26", ""),
    "REPAIR25-THERMAL.txt": ("repair25-thermal", ""),
    "LIFT25-PHASE.txt": ("lift25-phase", ""),
    "TIMELINE25-GOOD.txt": ("timeline25-good", ""),
    "ALT25-LOCAL.txt": ("alt25-local", ""),
    "ETA25-GAUSS.txt": ("eta25-gauss", ""),
    "TENSOR25-SYMMETRY.txt": ("tensor25-symmetry", ""),
    "ALT25.txt": ("alt25", ""),
    "REPAIR25.txt": ("repair25", ""),
    "TENSOR25.txt": ("tensor25", ""),
    "ETA25.txt": ("eta25", ""),
    "NEUTRAL25.txt": ("neutral25", ""),
    "LIFT25.txt": ("lift25", ""),
    "TIMELINE25.txt": ("timeline25", ""),
    "CROSSING24.txt": ("crossing24", ""),
    "ETA24-PATCH.txt": ("eta24-patch", ""),
    "LIFT24-SEAM.txt": ("lift24-seam", ""),
    "PHASE24-WEIGHTED.txt": ("phase24-weighted", ""),
    "COMPONENT24-BAND.txt": ("component24-band", ""),
    "INVERSE24.txt": ("inverse24", ""),
    "TUBE24-PERIOD.txt": ("tube24-period", ""),
    "ETA24.txt": ("eta24", ""),
    "TUBE24-SHELL.txt": ("tube24-shell", ""),
    "BOUNDARY24.txt": ("boundary24", ""),
    "LIFT24-THERMO.txt": ("lift24-thermo", ""),
    "AUDIT24.txt": ("audit24", ""),
    "TENSOR24.txt": ("tensor24", ""),
    "LIFT24.txt": ("lift24", ""),
    "CAP24.txt": ("cap24", ""),
    "TUBE24.txt": ("tube24", ""),
    "TUBE23.txt": ("tube23", ""),
    "TENSOR23-MIXED.txt": ("tensor23-mixed", ""),
    "CURVATURE23-DEGREE.txt": ("curvature23-degree", ""),
    "CURVATURE23-DIRECT.txt": ("curvature23-direct", ""),
    "CURVATURE23-MASK.txt": ("curvature23-mask", ""),
    "BLOCKS23.txt": ("blocks23", ""),
    "CURVATURE23.txt": ("curvature23", ""),
    "ALPOGE23-SLOW.txt": ("alpoge23-slow", ""),
    "VIRTUAL23.txt": ("virtual23", ""),
    "TENSOR23.txt": ("tensor23", ""),
    "ALPOGE23.txt": ("alpoge23", ""),
    "AUDIT23.txt": ("audit23", ""),
    "CLUSTER23.txt": ("cluster23", ""),
    "ALTERNATIVE22-STAPLES.txt": ("alternative22-staples", ""),
    "CONTINUOUS22-GAUGE.txt": ("continuous22-gauge", ""),
    "SECTOR22-VIRTUAL.txt": ("sector22-virtual", ""),
    "MATCHING22-ENDPOINT.txt": ("matching22-endpoint", ""),
    "REPLICA22-FOURAXIS.txt": ("replica22-fouraxis", ""),
    "CONTINUOUS22-ISOTROPIC.txt": ("continuous22-isotropic", ""),
    "ALTERNATIVE22.txt": ("alternative22", ""),
    "AUDIT22-LOCAL.txt": ("audit22-local", ""),
    "MATCHING22.txt": ("matching22", ""),
    "REPLICA22.txt": ("replica22", ""),
    "SECTOR22.txt": ("sector22", ""),
    "CONTINUOUS22.txt": ("continuous22", ""),
    "FACE22.txt": ("face22", ""),
    "AUDIT22.txt": ("audit22", ""),
    "WARD21-JOINT.txt": ("ward21-joint", ""),
    "CONTINUOUS21-INFINITE.txt": ("continuous21-infinite", ""),
    "WARD21-PRODUCTS.txt": ("ward21-products", ""),
    "SECTOR21.txt": ("sector21", ""),
    "REPLICA21-ENERGY.txt": ("replica21-energy", ""),
    "AUDIT21-FOLD.txt": ("audit21-fold", ""),
    "MATCHING21-CHAR.txt": ("matching21-char", ""),
    "REPLICA21-GLOBAL.txt": ("replica21-global", ""),
    "MATCHING21.txt": ("matching21", ""),
    "WARD21-TYPICAL.txt": ("ward21-typical", ""),
    "CONTINUOUS21-HAMILTONIAN.txt": ("continuous21-hamiltonian", ""),
    "REPLICA21.txt": ("replica21", ""),
    "RESIDUAL21.txt": ("residual21", ""),
    "CONTINUOUS21.txt": ("continuous21", ""),
    "WARD21.txt": ("ward21", ""),
    "MAGNETIC21.txt": ("magnetic21", ""),
    "AUDIT21.txt": ("audit21", ""),
    "REPLICA20.txt": ("replica20", ""),
    "SOFT20.txt": ("soft20", ""),
    "HARD20.txt": ("hard20", ""),
    "FLUX20-WILSON.txt": ("flux20-wilson", ""),
    "FLUX20-FUGACITY.txt": ("flux20-fugacity", ""),
    "CONTINUOUS20-ADJOINT.txt": ("continuous20-adjoint", ""),
    "DEFECT20.txt": ("defect20", ""),
    "POLYMER20.txt": ("polymer20", ""),
    "CONTINUOUS20.txt": ("continuous20", ""),
    "WARD20.txt": ("ward20", ""),
    "MATCHING20.txt": ("matching20", ""),
    "FLUX20.txt": ("flux20", ""),
    "CODEFLOOR19.txt": ("codefloor19", ""),
    "OBSTRUCTION19.txt": ("obstruction19", ""),
    "SHARPEN19.txt": ("sharpen19", ""),
    "DEFECT19.txt": ("defect19", ""),
    "WARD19.txt": ("ward19", ""),
    "MATCH19.txt": ("match19", ""),
    "REFINE19.txt": ("refine19", ""),
    "ADJOINT19.txt": ("adjoint19", ""),
    "HEAT19.txt": ("heat19", ""),
    "ROTOR19.txt": ("rotor19", ""),
    "AUDIT19.txt": ("audit19", ""),
    "MAP19.txt": ("map19", ""),
    "PAIR18.txt": ("pair18", ""),
    "SLAB18.txt": ("slab18", ""),
    "AUDIT18.txt": ("audit18", ""),
    "FLOW18.txt": ("flow18", ""),
    "POLYMER18.txt": ("polymer18", ""),
    "HEAT18.txt": ("heat18", ""),
    "COARSE18.txt": ("coarse18", ""),
    "COMPRESS18.txt": ("compress18", ""),
    "NORM17.txt": ("norm17", ""),
    "INFO17.txt": ("info17", ""),
    "MATCH17.txt": ("match17", ""),
    "PHASE17.txt": ("phase17", ""),
    "AUDIT17.txt": ("audit17", ""),
    "ADJOINT17.txt": ("adjoint17", ""),
    "HEAT17.txt": ("heat17", ""),
    "SCALAR17.txt": ("scalar17", ""),
    "ENTROPY16.txt": ("entropy16", ""),
    "EXTERIOR16.txt": ("exterior16", ""),
    "MULTIPLICITY16.txt": ("multiplicity16", ""),
    "EIGHT16.txt": ("eight16", ""),
    "PASSING16.txt": ("passing16", ""),
    "HIGH16.txt": ("high16", ""),
    "REAL16.txt": ("real16", ""),
    "SCALAR16.txt": ("scalar16", ""),
    "PROFILES16.txt": ("profiles16", ""),
    "SIGN16.txt": ("sign16", ""),
    "ONE16.txt": ("one16", ""),
    "GAIN16.txt": ("gain16", ""),
    "Q16.txt": ("q16", ""),
    "PHYSICAL16.txt": ("physical16", ""),
    "PLANE16.txt": ("plane16", ""),
    "LOW16.txt": ("low16", ""),
    "JOINT15.txt": ("joint15", ""),
    "FRAMES15.txt": ("frames15", ""),
    "SINGLET15.txt": ("singlet15", ""),
    "WITNESS15.txt": ("witness15", ""),
    "ODD15.txt": ("odd15", ""),
    "THREE15.txt": ("three15", ""),
    "RESIDUAL15.txt": ("residual15", ""),
    "FIFTH15.txt": ("fifth15", ""),
    "CUBE15.txt": ("cube15", ""),
    "QUARTER14.txt": ("quarter14", ""),
    "ACTION14.txt": ("action14", ""),
    "PLAQUETTE14.txt": ("plaquette14", ""),
    "QPAIR14.txt": ("qpair14", ""),
    "COLOR14.txt": ("color14", ""),
    "SHARP14.txt": ("sharp14", ""),
    "POWER14.txt": ("power14", ""),
    "TAIL14.txt": ("tail14", ""),
    "BAND14.txt": ("band14", ""),
    "PERIMETER14.txt": ("perimeter14", ""),
    "GAIN14.txt": ("gain14", ""),
    "FILL14.txt": ("fill14", ""),
    "SEED14.txt": ("seed14", ""),
    "SMOOTH14.txt": ("smooth14", ""),
    "DER14.txt": ("der14", ""),
    "DOUBLE13.txt": ("double13", ""),
    "PERIMETER13.txt": ("perimeter13", ""),
    "WICK13.txt": ("wick13", ""),
    "SMOOTH13.txt": ("smooth13", ""),
    "STOPPED13.txt": ("stopped13", ""),
    "SIGN13.txt": ("sign13", ""),
    "FILL13.txt": ("fill13", ""),
    "MART13.txt": ("mart13", ""),
    "MIXED12.txt": ("mixed12", ""),
    "REFLECTION12.txt": ("reflection12", ""),
    "ROW12.txt": ("row12", ""),
    "CHAIN12.txt": ("chain12", ""),
    "THIRD12.txt": ("third12", ""),
    "LAST12.txt": ("last12", ""),
    "RARE12.txt": ("rare12", ""),
    "STOKES11.txt": ("stokes11", ""),
    "SIGNED11.txt": ("signed11", ""),
    "CYLINDER11.txt": ("cylinder11", ""),
    "WARD10.txt": ("ward10", ""),
    "ESCAPE10.txt": ("escape10", ""),
    "ENTROPY10.txt": ("entropy10", ""),
    "ENDPOINT10.txt": ("endpoint10", ""),
    "TUBE10.txt": ("tube10", ""),
    "LOCAL9.txt": ("local9", ""),
    "PLATEAU9.txt": ("plateau9", ""),
    "JOINT9.txt": ("joint9", ""),
    "ACTION9.txt": ("action9", ""),
    "CURL9.txt": ("curl9", ""),
    "TRANSPORT8.txt": ("transport8", ""),
    "NEUTRAL8.txt": ("neutral8", ""),
    "DYADIC8.txt": ("dyadic8", ""),
    "CROSSING8.txt": ("crossing8", ""),
    "NOISE8.txt": ("noise8", ""),
    "ALTERNATIVE8.txt": ("alternative8", ""),
    "TWISTED8.txt": ("twisted8", ""),
    "BLOCKS8.txt": ("blocks8", ""),
    "GAUSSIAN8.txt": ("gaussian8", ""),
    "CENTER8.txt": ("center8", ""),
    "TENSOR-CHECKS.txt": (
        "atg-cube atg-outside atg-phase atg-seed atg-shared",
        "Five tensor checks passed. No formal or continuum verification is implied.",
    ),
    "RESPONSE-CHECKS.txt": ("response", ""),
    "READING-CHECKS.txt": (
        "reading-openai reading-alpoge lift-test harmonic rare",
        "Five finite diagnostics completed. No verification of Wilson scaling or of a number-theory proof is implied.",
    ),
    "WILSON7.txt": ("color7 glue7 tilt7", ""),
    "BIN7.txt": ("bin7", ""),
    "PAIR7.txt": ("pair7 aligned7", ""),
    "WINDING7.txt": ("winding7", ""),
}


def run(script):
    print("Running", script.relative_to(ROOT), flush=True)
    return subprocess.run(
        [sys.executable, "-E", script.name], cwd=script.parent,
        check=True, stdout=subprocess.PIPE, encoding="utf-8"
    ).stdout


def replay():
    yield ROOT / "VERIFICATION.txt", run(ROOT / "run_checks.py")
    yield EXTRA / "VERIFICATION.txt", run(EXTRA / "run_followup.py")
    for log, (names, footer) in DIRECT.items():
        scripts = names.split()
        report = ["Python " + platform.python_version() + "\n"] if len(scripts) > 1 else []
        for name in scripts:
            if len(scripts) > 1:
                report.append(name + ".py\n")
            report.append(run(EXTRA / (name + ".py")))
        if footer:
            report.append(footer + "\n")
        yield EXTRA / log, "".join(report)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compare", action="store_true",
                        help="also require matching stdout for each historical log")
    args = parser.parse_args()
    covered = set()
    different = []
    for log, output in replay():
        if log.name == "VERIFICATION.txt":
            folder = ROOT / "tests" if log.parent == ROOT else EXTRA
            covered.update(folder / s for s in output.splitlines() if s.endswith(".py"))
        else:
            covered.update(EXTRA / (s + ".py") for s in DIRECT[log.name][0].split())
        if args.compare:
            saved = log.read_text(encoding="utf-8")
            if output != saved:
                different.append(str(log.relative_to(ROOT)))
                sys.stderr.writelines(unified_diff(
                    saved.splitlines(True), output.splitlines(True),
                    fromfile=str(log.relative_to(ROOT)), tofile="replay"))
        else:
            print(output, end="")
    present = set((ROOT / "tests").glob("*.py")) | set(EXTRA.glob("*.py"))
    present.remove(EXTRA / "run_followup.py")
    if covered != present:
        raise SystemExit("Diagnostic inventory mismatch: " +
                         ", ".join(str(p.relative_to(ROOT)) for p in sorted(present ^ covered)))
    if different:
        raise SystemExit("Output differs from " + ", ".join(different))
    print(f"{len(covered)} finite diagnostics passed. No proof verification is implied.")
    if args.compare:
        print(f"All {len(DIRECT)+2} saved outputs matched.")


if __name__ == "__main__":
    main()
