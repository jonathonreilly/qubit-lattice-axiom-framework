"""Replay row 2028 with exact fractions and the installed Lean 4.36.0 kernel."""

import argparse
import os
from fractions import Fraction as Q
from pathlib import Path
import shutil
import subprocess


def check_fractions() -> None:
    s, t = Q(3, 8), Q(5, 16)
    d = s - t
    radius = Q(1, 2**14)
    beta = 2**23

    def lower_sine(x: Q) -> Q:
        return x - x**3 / 6

    largest_pin_sine = max(2 * s * t**2, 2 * t * s**2)
    flux = 2 * s * t
    stiffness = 1 - largest_pin_sine**2 - 3 * flux - flux**2 / 2
    separation = 2 * lower_sine((s + t) / 2)
    fourier_gap = separation**2 * (1 - Q(5, 7)) / 4
    kinetic_cost = (3 + 4 / (1 - d**2 / 2)) * d**2

    entropy_cost = 150 * radius**2 + 4 * 47 * Q(7, 10) / beta
    rms_budget = Q(1, 120)
    pin_length = d - 2 * lower_sine(s) * lower_sine(t) * lower_sine(d)
    middle_length = 2 * lower_sine(d / 2)
    response = (middle_length - 2 * rms_budget / Q(7, 5)) / (2 * pin_length)

    checks = {
        "global quadratic bound": stiffness > Q(1, 4) and 9 + 3 * flux < 10,
        "all Fourier phases": fourier_gap > kinetic_cost,
        "thermal error per site": entropy_cost / stiffness < rms_budget**2,
        "positive pin length bound": pin_length > 0,
        "one-end response": response > Q(51, 100),
    }
    for name, passed in checks.items():
        if not passed:
            raise ValueError(f"Failed exact comparison for {name}")
        print(f"PASS {name}", flush=True)


def lean_executable(override: str | None) -> str:
    if override:
        return override
    elan_home = Path(os.environ.get("ELAN_HOME", Path.home() / ".elan"))
    installed = elan_home / "toolchains/leanprover--lean4---v4.36.0/bin/lean"
    if installed.is_file():
        return str(installed)
    on_path = shutil.which("lean")
    if on_path:
        return on_path
    raise SystemExit("Pass --lean with the path to the installed Lean 4.36.0 binary.")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lean", help="Path to the Lean 4.36.0 binary")
    lean = lean_executable(parser.parse_args().lean)
    env = os.environ.copy()
    for name in (
        "OPENBLAS_NUM_THREADS",
        "OMP_NUM_THREADS",
        "VECLIB_MAXIMUM_THREADS",
        "MKL_NUM_THREADS",
    ):
        env[name] = "1"
    version = subprocess.check_output([lean, "--version"], text=True, env=env).strip()
    if not version.startswith("Lean (version 4.36.0,"):
        raise SystemExit(f"Expected Lean 4.36.0, found {version}")
    print(version, flush=True)
    check_fractions()
    source = Path(__file__).with_name("BridgeBounds.lean")
    subprocess.run([lean, str(source)], check=True, env=env)


if __name__ == "__main__":
    main()
