"""Render the original nine notes from their maintained Markdown sources."""
from pathlib import Path
import re
import subprocess
import tempfile
import shutil

HERE = Path(__file__).resolve().parent
NOTES = HERE.parent / 'parts'
FOLLOWUP = 'https://github.com/jonathonreilly/qubit-lattice-axiom-framework/blob/3956ad2186f842c9cf158fc049cad4f44ed5eb80/research/mass-gap/ym4d-20261215/followup/'
stems=['one-box','seed','strong','scrutiny','cube','detect','slab','outside','bridge']
names=['Three partition sums on one cube','Neutral excitations on the Wilson lattice','Single-link influence and temporal decay','Equal-time cubes and unknown rank','How densely to sample the cubes','A stress measurement at sparse scales','Local probes on two separated patches','Pressure and local energy transfers','From a stress measurement to pressure']
labels=['Matched sections','Finite lattice','Strong coupling','Matched sections','Matched sections','Continuum','Lattice and continuum','Thermal sections','Continuum and thermal sections']
def convert(s):
    tex=subprocess.run(['pandoc','-f','markdown+tex_math_single_backslash+tex_math_dollars-raw_tex-smart','-t','latex','--wrap=none'],input=s,capture_output=True,text=True,check=True).stdout
    tex=re.sub(r'\\href\{\.\./tests/([^}]*)\}\{([^}]*)\}',r'\\texttt{\2}',tex)
    tex=re.sub(r'\\href\{([a-z-]*)\.md\}\{',r'\\hyperlink{\1}{',tex)
    tex=tex.replace('\\subsection{','\\subsection*{').replace('\\subsubsection{','\\subsubsection*{')
    tex=tex.replace('\\emph{et al.}', 'et al.')
    tex=re.sub(r'\\url\{([a-z-]+)\.md\}',r'\\hyperlink{\1}{\\texttt{\1.md}}',tex)
    return tex.replace('../followup/', FOLLOWUP)
out=r'\input{intro}'+'\n'
for i,stem in enumerate(stems):
    doc=(NOTES / (stem+'.md')).read_text(encoding='utf-8').split('\n',1)[1]
    body=convert(doc)
    if stem=='detect':
        body=r'\fontsize{10.8}{13.1}\selectfont '+body
        body=body.replace('For spectral conventions see',r'\small For spectral conventions see')
    if stem=='seed':
        body=body.replace(r'\subsection*{Boundary, provenance and tests}',r'\subsection*{Boundary, provenance and tests}\small')
    body='{'+body+'}'+chr(10)
    out+=r'\chapterstart{0%d}{%s}{%s}{%s}'%(i+1,stem,names[i],labels[i])+'\n'+body+'\n'
with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp)
    for name in ('intro.tex', 'book.tex'):
        shutil.copyfile(HERE / name, path / name)
    (path / 'body.tex').write_text(out, encoding='utf-8')
    for _ in range(2):
        subprocess.run(['xelatex', '-no-shell-escape', '-interaction=nonstopmode',
                        '-halt-on-error', 'book.tex'], cwd=path, check=True)
    pdf = Path.cwd() / 'SU2-first-nine.pdf'
    with pdf.open('xb') as output:
        output.write((path / 'book.pdf').read_bytes())
    print(pdf)
