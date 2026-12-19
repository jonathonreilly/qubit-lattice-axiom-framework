"""GUIDE for row 2006, equation (8). Run through run_guide.sh.

Each independent outer block has one pin and two conditionally independent
Wilson chains. The block, not a sweep or a spatial link, is the error unit.
The heat bath is row 1992's NumPy implementation. No output is a proof step.
"""

import importlib.util
import json
import math
from pathlib import Path
import resource
import sys

import numpy as np


ENGINE_PATH = Path(__file__).resolve().parents[1] / "ym4d-ec" / "bn_guide.py"
engine_spec = importlib.util.spec_from_file_location("row1992_heat_bath", ENGINE_PATH)
engine = importlib.util.module_from_spec(engine_spec)
engine_spec.loader.exec_module(engine)

BETA = 51 / 50
SEED = 20261201
SIZES = (4, 6, 8)
BLOCKS = 24
BURN = 96
READS = 64
SPACING = 2
RSS_LIMIT = 2_000_000_000


def check_memory():
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    rss_bytes = rss if sys.platform == "darwin" else rss * 1024
    if rss_bytes >= RSS_LIMIT:
        raise MemoryError(f"peak RSS reached {rss_bytes} bytes")


def initial_field(size, rng, hot):
    shape = (size, size, size, 3, 4)
    if hot:
        field = rng.normal(size=shape)
        return field / np.linalg.norm(field, axis=-1, keepdims=True)
    field = np.zeros(shape)
    field[..., 0] = 1
    return field


def advance(field, theta, masks, rng, steps):
    check_memory()
    for _ in range(steps):
        engine.sweep(field, BETA, theta, rng, masks)


def mean_dot(left, right):
    return np.mean(np.sum(left * right, axis=-1))


def staples(field, zero):
    return np.stack(
        [engine.local_field(field, axis, 1.0, zero) for axis in range(3)], axis=3
    )


def sample_block(size, block):
    outer_rng, pin_rng, first_rng, second_rng = [
        np.random.default_rng(child)
        for child in np.random.SeedSequence([SEED, size, block]).spawn(4)
    ]
    parity = np.indices((size, size, size)).sum(axis=0) % 2
    masks = (parity == 0, parity == 1)
    zero = np.zeros((3, 4))
    outer = initial_field(size, outer_rng, hot=(block % 2 == 0))
    advance(outer, zero, masks, outer_rng, BURN)
    pin = engine.sample_vmf(-2 * BETA * outer.reshape(-1, 4), pin_rng)
    pin = pin.reshape(outer.shape)
    theta = np.moveaxis(BETA * (pin + outer), 3, 0).copy()

    first = initial_field(size, first_rng, hot=True)
    second = initial_field(size, second_rng, hot=False)
    advance(first, theta, masks, first_rng, BURN)
    advance(second, theta, masks, second_rng, BURN)
    readings = []
    for i in range(READS):
        advance(first, theta, masks, first_rng, SPACING)
        advance(second, theta, masks, second_rng, SPACING)
        first_staples = staples(first, zero)
        second_staples = staples(second, zero)
        mean_plaquette = (
            mean_dot(first, first_staples) + mean_dot(second, second_staples)
        ) / 8
        if i == 0:
            direct = (engine.plaq_mean(first) + engine.plaq_mean(second)) / 2
            if abs(direct - mean_plaquette) > 1e-11:
                raise ArithmeticError("direct plaquettes and four-staple mean disagree")
        overlap = mean_dot(first, second)
        cross_staple = (
            mean_dot(first, second_staples) + mean_dot(second, first_staples)
        ) / 8
        bound = BETA * (1 - overlap + 4 * (mean_plaquette - cross_staple)) / (
            2 * math.sqrt(3)
        )
        readings.append((bound, overlap, mean_plaquette, cross_staple))

    bound, overlap, mean_plaquette, cross_staple = np.mean(readings, axis=0)
    halves = np.mean(np.reshape(readings, (2, READS // 2, 4)), axis=1)
    return {
        "size": size, "block": block, "bound": bound, "H": overlap,
        "p_inner": mean_plaquette, "J": cross_staple, "early": halves[0, 0],
        "late": halves[1, 0], "pin_dot": mean_dot(pin, outer),
        "outer_plaquette": engine.plaq_mean(outer),
    }


def summarize(rows):
    estimates = np.array([row["bound"] for row in rows])
    avg = float(estimates.mean())
    se = float(estimates.std(ddof=1) / math.sqrt(len(rows)))
    split = float(estimates[::2].mean() - estimates[1::2].mean())
    drift = float(np.mean([row["early"] - row["late"] for row in rows]))
    return {
        "size": rows[0]["size"], "blocks": len(rows), "mean": avg, "block_se": se,
        "four_se_lower": avg - 4 * se, "hot_minus_cold": split,
        "early_minus_late": drift, "H": float(np.mean([row["H"] for row in rows])),
        "p_inner": float(np.mean([row["p_inner"] for row in rows])),
        "J": float(np.mean([row["J"] for row in rows])),
        "guide_test_met": bool(avg - 4 * se > 0.5 and abs(split) < .01 and abs(drift) < .01),
    }


def main():
    for size in SIZES:
        rows = []
        for block in range(BLOCKS):
            row = sample_block(size, block)
            rows.append(row)
            print(json.dumps({"block_data": row}), flush=True)
        print(json.dumps({"summary": summarize(rows)}), flush=True)


if __name__ == "__main__":
    main()
