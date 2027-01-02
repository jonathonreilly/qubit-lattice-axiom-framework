src = File.expand_path("../solution.md",__dir__)
require "json"
l = File.readlines(src)
doc = l.join
anchors=JSON.parse('{"61":"spatial-first","193":"packet","446":"event","461":"fixed-volume","577":"window","770":"gas","950":"gaussian","976":"pins","1382":"infinite","1463":"posterior","1743":"pressure","2010":"thermal","2107":"common","2233":"exchange","2377":"parameters","2686":"different-top","2998":"band","3350":"rank","3684":"polynomial","3806":"dyadic","3944":"integral","4077":"local-box","4355":"sparse","4457":"early","4504":"fixed-aspect","4583":"rate","4693":"volume","4830":"diagonal","5035":"integer","5208":"large-shift","5284":"recover","5310":"interval"}')
anchors.each do |n,id|
   i=n.to_i-1
   raise "unexpected heading #{i}" unless l[i].start_with?("#")
   l[i]="<a id=\"#{id}\"></a>\n\n"+l[i]
end
s=l.join
guide=<<'GUIDE'
## Answer and reading guide

**PROVED for the spatial-limit variant.** For a unit displacement the answer is **no** when the spatial periods go to infinity first and one observes the full slabs. At every sufficiently late fixed level \(m=m_*\), for every scheduled time period \(p\), the TV distance tends to **one**. This uses the represented \(SU(2)\) hypotheses including S. The rectangle uses the top and step parameters of the \(p\)-cube and exactly the same local rules. The source gives the selected history on cubes. The proof needs no representation formula on rectangles. The selected history and S are assumptions. I have no existence proof for them here.

**PROVED scope.** On the **equal-period cube** I obtain the [exponential lower bound (29)](#packet). It is compatible with the requested exponential upper bound. I have neither proved that upper bound nor found a subexponential lower bound there. In particular, sending all spatial lengths to infinity with the time length fixed is essential to the negative answer above. I also leave open whether every arbitrarily early observation level can detect the shift. There is a [generic statement (244)](#early) on such levels with a possible exceptional set.

### How to read the spatial result

**PROVED.** A color-invariant local curvature test gives a nonzero signal on the original finite cube. Time reflection positivity gives a sign. Injectivity of the one-layer Wilson transform prevents the signal from vanishing in any spatial component at fixed cutoff. Averaging over an arbitrarily large number of spatial translates distinguishes the two registrations, including in the presence of phase coexistence.

| What one wants to show | Where the proof is |
|---|---|
| TV tends to one with space first, then the cutoff | [Part I, (38)](#spatial-first) through the [distinguishing event](#event). This proof is self-contained after the conventions and the block read radius. |
| At fixed \(N,p,m\) the overlap \(1-\mathrm{TV}\) is at most \(\exp(-c_{N,p,m}M_1M_2M_3)\) for large spatial volume | [End of Part I, (271)–(274)](#fixed-volume). Even a growing transverse period suffices. |
| The order of the spatial and cutoff limits can be interchanged | [First uniform bound (168)](#band). The later bounds give exponential rates in spatial length. |
| One can observe a cube of spatial side \(L\) in a much larger torus, or first take any local weak limit | [(224)–(239)](#local-box) and [(299)](#recover). The two infinite-space laws are mutually singular. |
| One can recover an unknown relative mesh translation in direction 1 | [(265)](#volume) and [(298)](#recover). Error at most \(2\exp(-c_m e^{-Cp} M_1)\), uniformly over all \(M_1d_m\) translations and \(N>m\). |
| The displacement is itself large, including half of a long spatial period | [(295)](#large-shift). The Hellinger affinity is at most \(\exp(-c_m e^{-Cp} V)\) in observed spatial volume \(V\) for displacements at least \(C_m e^{Cp}\), with the indicated size requirements. |

**CHECKED by the author, dependencies of the uniform bounds.** The longer proof uses [signed activities (17)](#gas), [local comparison (43)–(53)](#pins), [reversal given the observations (74)](#posterior), [pressure (91)](#pressure), [thermal signal (105)](#thermal), [common-part information (111)](#common), and [exchange of random inputs (117)](#exchange). The [parameter comparison (126)](#parameters) and estimates at many sites give (137) with a common top parameter, as for the literal calendar in the question. The [extension (145)–(167)](#different-top) permits the actual top parameter itself to depend on the period. The results are numbered by derivation. Some proofs have been moved next to the statements they support.

### What is missing on the cube

**GUESSED input, unproved.** For example, take the literal common top coupling. On the raw box \((n,2n,n,n)\), \(n=4\lfloor xd_N/4\rfloor\), let \(Z_N(x)\) be the ordinary Wilson partition function and \(Y_N(x)\) the one closing time with the spatial shift \(n\) on the long circle. The first missing step on one route is to show, at some sufficiently large fixed \(x_0\),
\[
        \sup_{R>x_0}\limsup_N\int_{x_0}^R
        \left(1-\frac{Y_N(x)}{Z_N(x)}\right)\frac{dx}{x}<\infty .
\]
**PROVED implication.** The integrand is the squared Hellinger distance for shifting one of two opposite raw slices. The [single-shape argument (218)–(223)](#integral) and [integer constraint (285)–(294)](#integer) show sufficiency under the stated pressure bound. Other routes are available.

* [Wilson window comparison (2)](#window), [thermal criterion (186)–(202)](#rank) and [polynomial aspect ratio (245)–(252)](#polynomial). A bounded number of thermally significant states at sufficiently large spatial aspect suffices. These transfer arguments require no effective action.
* [Three relative-shift measurements (207)–(217)](#dyadic) and [(287)](#integer), [one fixed aspect (257)](#fixed-aspect), [a rate criterion (258)–(264)](#rate) or [several ordinary tests on equal cubes in one interval (300)](#interval). These are sufficient conditions. None has been verified for the actual theory.
* [Consequences in infinite volume (67)](#infinite), [finite-volume consequences (240)–(243)](#sparse), [diagonal cuts (275)–(284)](#diagonal) and [the free Gaussian check](#gaussian). The Gaussian comparison lies outside the permitted class.

GUIDE
a=s.index("## Answer and reading guide")
b=s.index("**CHECKED by the author.** The public Lean files")
raise if !a || !b || a>=b
s[a...b]=guide
File.write(src,s)

