"""Replay row 1920 on one Mac worker, with the shared numeric lease.

The default runs the complete integer rule. --second also runs the separate
42-point rule. All replay files are written beneath the supplied work area.
After a guard stop, rerun with the same directory to continue completed rows.
Use --saved to check the archived weighted sums and their integration price.
"""
import argparse
from hashlib import sha256
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import time

PIN='4b54718ad6391706c07e2c2b7ec867e2fa6fa632'
SRC=Path(__file__).resolve().parent
LANE=SRC.parent


def command(args,cwd=None,**kw):
    return subprocess.run([str(s) for s in args],cwd=cwd,check=True,**kw)


def git(args,where):
    return command(['git',*args],cwd=where,capture_output=True,text=True).stdout.strip()


def lease_checkout(repo,work):
    if (repo/'scripts'/'lab_ops.py').is_file():
        return repo
    # The sparse research pin supplies both lock scripts in the lane.
    # Make an actual sparse checkout at the identical pin, with shared
    # read-only Git objects. The machine-wide lock location is unchanged.
    here=work/'lease-checkout'
    here.mkdir(exist_ok=True)
    if not (here/'.git').is_dir():
        command(['git','init','-q'],here)
        objects=git(['rev-parse','--path-format=absolute','--git-path','objects'],repo)
        (here/'.git/objects/info/alternates').write_text(objects+'\n',encoding='utf-8')
        source=(LANE/'ym4d-strong-planar/lock-source').relative_to(repo)
        command(['git','sparse-checkout','init','--no-cone'],here)
        command(['git','sparse-checkout','set','--no-cone','/'+str(source)+'/'],here)
        command(['git','update-ref','--no-deref','HEAD',PIN],here)
        command(['git','read-tree','-m','-u',PIN],here)
    if git(['rev-parse','HEAD'],here)!=PIN: raise ValueError('wrong lease checkout')
    (here/'scripts').mkdir(exist_ok=True)
    for name in ('lab_ops.py','automation_lock.py'):
        source=LANE/'ym4d-strong-planar/lock-source'/name
        if source.read_bytes()!=(here/source.relative_to(repo)).read_bytes():
            raise ValueError('the two pinned lock sources differ')
        target=here/'scripts'/name
        if target.exists() and target.read_bytes()!=source.read_bytes():
            raise ValueError('lease helper changed in the replay directory')
        if not target.exists(): shutil.copyfile(source,target)
    return here


def compile_lib(work,stem,strict=False):
    c=SRC/(stem+'.c');output=work/(stem+'.dylib')
    stamp=output.with_suffix('.source-sha256')
    flags=['-std=c11','-O3','-Wall','-Wextra','-Werror']
    if strict: flags+=['-ffp-model=strict','-ffp-contract=off']
    text=command(['clang','--version'],capture_output=True).stdout
    extra=(SRC/'row1920_fine.c').read_bytes() if stem=='row1920_contour' else b''
    key=sha256(text+' '.join(flags).encode()+c.read_bytes()+extra).hexdigest()
    if stamp.is_file() and output.is_file() and stamp.read_text().strip()==key: return output
    command(['clang',*flags,'-dynamiclib',c,'-o',output])
    stamp.write_text(key+'\n')
    return output


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--work',type=Path)
    parser.add_argument('--second',action='store_true')
    parser.add_argument('--saved',action='store_true',
                        help='check the saved tables and their interval assembly')
    parser.add_argument('--leaf-receipts',action='store_true',
                        help='record and verify every subdivision and its two norm prices')
    args=parser.parse_args()
    repo=Path(git(['rev-parse','--show-toplevel'],SRC))
    if git(['rev-parse','HEAD'],repo)!=PIN: raise ValueError('use the pinned checkout')
    work=args.work.resolve() if args.work else Path(tempfile.mkdtemp(prefix='ym4d-1920-',dir='/tmp'))
    work.mkdir(parents=True,exist_ok=True)
    print('Replay directory',work,flush=True)
    lease=lease_checkout(repo,work)
    holder='row1920-replay-'+str(os.getpid())
    lock=['python3','-B','scripts/lab_ops.py','numeric-lock']
    guard=LANE/'ym4d-weak-charged/guard.py'
    env=os.environ.copy()
    deadline=int(time.time())+4*3600-60
    inherited=int(env.get('ROW1906_STOP_EPOCH',0))
    env['ROW1906_STOP_EPOCH']=str(min(inherited,deadline) if inherited>0 else deadline)
    def run(name,*parts):
        command(['python3','-B',guard,'python3','-B',SRC/(name+'.py'),*parts],repo,env=env)
    command(lock+['acquire','--holder',holder,'--ttl-hours','4',
                  '--purpose','row 1920 charged determinant replay'],lease)
    try:
        if args.saved:
            tables=[(36,'row1920-integer36.tsv.gz')]
            if args.second:
                tables.append((42,'row1920-average42.tsv.gz'))
            for size,name in tables:
                run('row1920_tally','--size',size,'--grid',SRC/name,'--require-pass',
                    '--cover3',SRC/'row1920-cover3.tsv.gz','--cover9',SRC/'row1920-cover9.tsv.gz')
            if args.leaf_receipts:
                contour=compile_lib(work,'row1920_contour',True)
                for n in (3,9):
                    run('row1920_leaves','--n',n,'--receipt',SRC/f'row1920-leaves{n}.tsv.gz',
                        '--check-bounds',contour)
            return
        transform=compile_lib(work,'row1920_transform')
        contour=compile_lib(work,'row1920_contour',True)
        dyadic=compile_lib(work,'row1920_dyadic')
        run('row1920_cell_exact','--library',transform)
        run('row1920_roots','--sizes',*([36,42] if args.second else [36]))
        for n,v,g in [(3,50000,10000),(9,70000,30000)]:
            run('row1920_contour','--n',n,'--grid-bits',10,'--vcap',v,'--gcap',g,
                '--library',contour,'--receipt',work/f'cover{n}.tsv')
        from row1920_tally import cover
        v3,g3=cover(work/'cover3.tsv',3)
        v9,g9=cover(work/'cover9.tsv',9)
        run('row1920_price','--size',36,'--v3',v3,'--g3',g3,
            '--v9',v9,'--g9',g9,'--library',transform)
        run('row1920_dyadic',36,'--transform',transform,'--arithmetic',dyadic,
            '--table',work/'integer36.tsv')
        def tally(size,table):
            run('row1920_tally','--size',size,'--grid',table,'--require-pass',
                '--cover3',work/'cover3.tsv','--cover9',work/'cover9.tsv')
        tally(36,work/'integer36.tsv')
        if args.second:
            run('row1920_regular',42,'--library',transform,'--table',work/'second42.tsv')
            tally(42,work/'second42.tsv')
        if args.leaf_receipts:
            for n in (3,9):
                receipt=work/f'leaves{n}.tsv'
                switches=[] if receipt.is_file() else ['--library',contour]
                run('row1920_leaves','--n',n,'--receipt',receipt,*switches)
    finally:
        command(lock+['release','--holder',holder],lease)


if __name__=='__main__': main()
