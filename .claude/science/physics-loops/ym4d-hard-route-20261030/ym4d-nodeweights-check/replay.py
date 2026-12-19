"""Generate and optionally kernel-check the complete finite certificate.

Run from this folder with a fresh scratch destination, the packet file written
by halves.cpp, and a maximum degree 9, 16, or 17. --emit-only prepares sources.
Actual replay requires the lane's numeric lock and Lean 4.36.0.
"""
import argparse
import itertools
import os
from pathlib import Path
import shutil
import subprocess

REPS = (0, 1, 4, 6, 9, 11, 14, 15)
FIELDS = 9
BITS = 56


def prefixes(n):
    length = (n + 1) // 2
    depth = 0 if length <= 4 else (1 if length <= 6 else 2)
    return itertools.product(range(6), repeat=depth)


def list_expr(values):
    return '[' + ','.join(map(str, values)) + ']'


def packets_from(path, limit):
    packets = {}
    for line in path.read_text().splitlines():
        n, t, first, second, *counts = map(int, line.split())
        if n > limit:
            continue
        key = n, t, tuple(i for i in (first, second) if i >= 0)
        assert key not in packets and t in REPS and 1 <= n
        assert len(counts) == FIELDS and all(0 <= i < 2**BITS for i in counts)
        assert key[2] in set(prefixes(n))
        packets[key] = sum(c << (BITS * j) for j, c in enumerate(counts))
    return packets


def make_sources(path, dest, limit):
    packets = packets_from(path, limit)
    core = Path(__file__).with_name('BridgeKernel.lean')
    shutil.copyfile(core, dest / core.name)
    modules = ['BridgeKernel']
    totals = []
    # Prefix coverage comes from BridgeCheck.prefixes. The explicit expression
    # in 'change' must be definitionally equal to the complete fold in Lean.
    for n in range(1, limit+1):
        totals.append(0)
        for t in REPS:
            mod = f'Block{n}T{t}'
            modules.append(mod)
            lines = ['import BridgeKernel', 'open BridgeCheck',
                     'set_option maxRecDepth 100000', 'set_option maxHeartbeats 0',
                     f'namespace {mod}']
            terms = []
            theorems = []
            total = 0
            for i, pref in enumerate(prefixes(n)):
                count = packets.get((n, t, pref), 0)
                term = f'part {n} {t} {list_expr(pref)}'
                lemma = f'packet{i}'
                lines.append(f'theorem {lemma} : {term} = {count} := by decide')
                terms.append(term)
                theorems.append(lemma)
                total += count
            totals[-1] += total
            lines += [f'theorem sumPackets : subtotal {n} {t} = {total} := by',
                      '  change 0 + '+' + '.join(terms)+f' = {total}',
                      '  rw ['+', '.join(theorems)+'] <;> decide', f'end {mod}']
            (dest / f'{mod}.lean').write_text('\n'.join(lines)+'\n')
    lines = ['import '+m for m in modules[1:]]
    lines += ['open BridgeCheck', 'set_option maxRecDepth 100000',
              'set_option maxHeartbeats 0', 'namespace VerifiedBridge']
    for n, total in enumerate(totals, 1):
        terms = ' + '.join(f'subtotal {n} {t}' for t in REPS)
        proofs = ', '.join(f'Block{n}T{t}.sumPackets' for t in REPS)
        lines += [f'theorem p{n} : packed {n} = {total} := by',
                  f'  change 0 + {terms} = {total}',
                  f'  rw [{proofs}] <;> decide']
    def endpoint(name, upto, num, den, v, direction):
        terms = list_expr(f'packed {n}' for n in range(1, upto+1))
        proofs = ', '.join(f'p{n}' for n in range(1, upto+1))
        lines.extend([f'theorem {name} : strictTest {terms} {upto} {num} {den} {v} {direction} = true := by',
                      f'  rw [{proofs}] <;> decide', f'#print axioms {name}'])
    endpoint('betaOne', 9, 6, 25, '[100,42,62]', 'true')
    if limit >= 16:
        endpoint('reportedRational', 16, 22461, 100000, '[1000000,416612,634502]', 'true')
        endpoint('roundedDecimalFailsAt16', 16, 5000, 22261, '[1000000,416612,634502]', 'false')
    if limit >= 17:
        endpoint('decimalRepairedAt17', 17, 5000, 22261, '[1000000,416612,634502]', 'true')
    lines += ['#print axioms BridgeCheck.shortConnectivity',
              '#print axioms BridgeCheck.positiveCouplingMargins', 'end VerifiedBridge']
    (dest/'Certificate.lean').write_text('\n'.join(lines)+'\n')
    return modules + ['Certificate'], totals


def run():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('packets', type=Path)
    cli.add_argument('dest', type=Path)
    cli.add_argument('--limit', type=int, choices=(9, 16, 17), default=17)
    cli.add_argument('--lean', default='lean')
    cli.add_argument('--emit-only', action='store_true')
    args = cli.parse_args()
    dest = args.dest.resolve()
    dest.mkdir(parents=True, exist_ok=True)
    if any(dest.iterdir()):
        cli.error('use an empty scratch directory')
    modules, _ = make_sources(args.packets, dest, args.limit)
    print(f'Emitted {len(modules)} modules through length {args.limit}.', flush=True)
    if args.emit_only:
        return
    if not shutil.which(args.lean):
        cli.exit(2, 'No Lean executable found. No kernel theorem was checked.\n')
    version = subprocess.run([args.lean, '--version'], check=True,
                             capture_output=True, text=True).stdout
    if 'version 4.36.0,' not in version and 'version 4.36.0 ' not in version:
        cli.error('Lean 4.36.0 is required')
    env = dict(os.environ, LEAN_PATH=str(dest), OPENBLAS_NUM_THREADS='1',
               MKL_NUM_THREADS='1', OMP_NUM_THREADS='1', VECLIB_MAXIMUM_THREADS='1')
    with (dest/'kernel.log').open('w') as log:
        print(version.strip(), file=log)
        for mod in modules:
            print(mod, file=log, flush=True)
            subprocess.run([args.lean, '-j', '1', '-M', '1400', '-o',
                            mod+'.olean', mod+'.lean'], cwd=dest, env=env,
                           stdout=log, stderr=subprocess.STDOUT, check=True)
    print('Kernel replay passed, including all geometric packets and final inequalities.')


if __name__ == '__main__':
    run()
