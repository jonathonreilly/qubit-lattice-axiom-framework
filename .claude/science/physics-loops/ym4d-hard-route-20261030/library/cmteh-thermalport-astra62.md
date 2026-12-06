# Full cubic pressure and the October continuum limit

FINISH row 2245 · Source revision `0e63beb26a45394b56d221b3812a529ebf883a93`.

**PROVED, conditional.** On the specified good meshes the full target transfer has a simple top, a physical gap of at least $m=\log(10/7)/(2r)$ and exponentially small total excited weight around the time circle. These estimates give a centered bound on every padded, separated Wilson word, with the mesh limit taken first. For the concrete October construction the source also provides the point-word reflection-positive Hilbert spaces and the maps to the real-time field spaces. With those declarations the same gap holds for the selected theory on this extraction. The pressure entrance at its actual couplings is the physical assumption. It is the first unproved physical input in the pinned sources.

**CITED (hypotheses and provenance).** Use the stated homogeneous untwisted SU(2) Wilson law in the defining two-dimensional representation and one $r>0$. Fix the family and increasing refined order first. On a cofinal subset of that order, each period $P$ has an unbounded set of jointly good $N$ with $a=a_N$, $3\le D=D(N,P)\le X=P/a$, $aD\le r$ and $\Phi_2(D)\le1/100$. Throughout a finite comparison the coupling is the single number $\beta_{N,P}$, also on the auxiliary rectangles. The probability law, half-open coordinate convention via `valMinAbs`, row limits and extraction quantifiers are in [PublicWilson.lean, lines 20–57 and 73–90][PW] and [ChallengeSpec.lean, lines 177–188][CS]. For the concrete family see [WilsonBridge.lean, lines 19–55][WB], [Construction.lean, lines 13–39][CON] and [AcceptanceSpec.lean, lines 32–59 and 158–176][AS]. The conversion to the working group's action divides the submission coupling by the representation dimension. No identification of different $P$'s bare couplings is needed. The public running slope is positive uniformly in the period. Since $a_N\downarrow0$, the couplings are positive on the good fine tail. [ChallengeSpec.lean, lines 11–22][REG]

**CITED (finite inputs).** Rectangular positive transfer in every coordinate and $\Phi_2(2t)\le70\Phi_2(t)^2$ for $\Phi_2(t)\le1/100$ are inputs here. The rectangular spectrum counts multiplicities. The reference implementation and the checked contraction are `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Assembly.lean` lines 21–38 and `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-contraction-opus.md` lines 25–38, 64–79. The trace estimate in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteg-thermal-opus.md` lines 87–204 and its controls at lines 238–275 motivate the centered variant below. The order, coupling, full-trace and density qualifications in `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteg-checkwide-astra62.md` lines 17–43, 60–81 and 83–108 apply. The assigned record is `.claude/science/physics-loops/ym4d-hard-route-20261030/FINISH.md` line 2328.

## 1. From a cubic defect to every target slice

**PROVED.** Write $F(L)=\log Z(L)$ and $p(L)=F(L)/\prod_i L_i$ on four-dimensional integer rectangles of sides at least three. Holding three sides fixed, $p$ is a positive constant times $\log\|\lambda\|_u$, where $u$ is the side being varied and $\lambda$ is the spectrum of the transfer on the other three sides. For $v\ge u$, the normalized numbers $b_j=\lambda_j^u/\sum_k\lambda_k^u$ have $\sum b_j^{v/u}\le1$. Thus $p$ decreases in each side, even between nonmultiples. Write $p_y=p(y^4)$ and $\Phi_2(y)=16\log Z(y^4)-\log Z((2y)^4)$. Put $s_k=\Phi_2(2^kD)$ and $q=7/10$. Pressure monotonicity gives $s_k\ge0$. Since $70s_0\le q<1$, iterating the contraction inside its invariant sublevel gives

$$
   70s_k\le q^{\,2^k}.
$$

At $Y=2^kD\le X<2Y$, the two successive differences in pressure give

$$
 Y^4(p_Y-p_{2X})\le Y^4(p_Y-p_{4Y})
   =s_k/16+s_{k+1}/256\le s_k/15 .
$$

Here $s_{k+1}\le q s_k\le s_k$ and $1/16+1/256=17/256\le1/15$. Hence $\Phi_2(X)=16X^4(p_X-p_{2X})\le (256/15)s_k$. This comparison uses only finite cubes and stays at the original coupling.

**PROVED.** For a single doubling in direction $i$ put $d_i(L)=2F(L)-F(D_iL)\ge0$. Doubling time first in $X^4$, then the three spatial coordinates, gives $\Phi_2(X)=8d_t+4d_1+2d_2+d_3$, where each defect is evaluated just before its own doubling. In particular, for the *target spatial slice* $X^3$,

$$
 0\le d_t=-\log\sum_j p_j^2\le (32/1050)\,q^{2^k},
 \qquad p_j=\frac{\lambda_j^X}{\sum_\ell\lambda_\ell^X}.
$$

These $p_j$ are probabilities of individual eigenvectors. Write $p_0=\max p_j$. Since $\sum p_j^2\le p_0$, taking just one top vector out gives $S_X=1/p_0-1\le e^{d_t}-1$. For $0\le d\le1/2$, $e^d\le\sum_{\ell\ge0}d^\ell=1/(1-d)$, so $e^d-1\le2d$. As $2^k>X/(2D)$,

$$
 \boxed{\,S_X\le C e^{-cX/D},\qquad
          C=64/1050<1,\quad c=\tfrac12\log(10/7)>0.\,}
$$

This includes $X=D$, odd lengths, zero eigenvalues and a target with no positive excited eigenvalue. A second top eigenvector would contribute one to $S_X$, so the top is simple. No interpolation of eigenvalues between different spatial Hilbert spaces occurred.

**PROVED.** Set $T=T_{\rm raw}/\lambda_0$, $P_\Omega=|\Omega\rangle\langle\Omega|$, $\rho=\|T(1-P_\Omega)\|$, $n=X$ and $Z_*=\operatorname{Tr}T^n=1+S_X$. The spectral maximum on the complement obeys $\rho^n\le S_X$, with $\rho=0$ allowed. Consequently

$$
  \rho\le C^{1/n}e^{-c/D}\le e^{-ma},\qquad
  \theta=\frac{\operatorname{Tr}((1-P_\Omega)T^n)}{Z_*}
     =\frac{S_X}{1+S_X}\le C e^{-mP}.
$$

The first bound gives the physical energy $-a^{-1}\log\rho\ge m$, with value $+\infty$ if $\rho=0$. The second controls the sum over all wrap states with their multiplicities.

**PROVED (sectors and a control).** On an untwisted SU(2) spatial torus, multiplying all links crossing one of the three spatial cuts by the central $-1$ defines commuting unitary involutions. Each spatial plaquette has even mod-two intersection with every cut, and each temporal plaquette contains the matching spatial link in two consecutive slices. Thus simultaneous cut action preserves the transfer kernel. Fourier projection for this finite group decomposes the physical slice into eight electric characters. The full trace sums $\lambda_{e,j}^n$ over *all* $(e,j)$, including all eigenvectors in a repeated eigenspace. The real, strictly positive kernel admits a nonnegative top vector. Indeed, taking the absolute value of a real top eigenfunction can only increase its Rayleigh quotient, which is already maximal. Simplicity and preservation of nonnegativity by the cuts then make this vector neutral. None of the estimates needs a word to preserve a character. In a two-insertion trace the forward and wrap indices may have different characters. For comparison see `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-term/GapChain/CubicSeed.lean` lines 39–61, 105–129.

**PROVED (scope control).** In a direct sum of two one-dimensional sectors with $T=1\oplus1$, the neutral partition function alone is one at every extent, and its cubic defect is zero. The full excited sum relative to one top vector is one and the full thermal fraction is $1/2$. The obstruction persists with a simple neutral top and a strictly positive kernel. On two configurations interchanged by the cut, take $T_s=\tfrac12\bigl(\begin{smallmatrix}1+s&1-s\\1-s&1+s\end{smallmatrix}\bigr)$, $0<s<1$. The sum and difference vectors have eigenvalues $1$ and $s$. Every neutral projected trace is still one, while the full $S_X=s^X$ tends to one as $s\uparrow1$ at fixed $X$. These are controls on the projected-trace inference. Neither example represents a claim about a second Wilson family. Under a change of transfer direction an electric projection also changes boundary data. The positive full rectangular trace used in the pressure comparison has no projected counterpart supplied here. See `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmte-contraction-opus.md` lines 48–52.

## 2. A scalar–stress word on the actual stencil

**CITED (observable).** Fix the extracted table $S$ and its final object $F$. Write $\Theta_c$ for `TraceExtension.center F` and $J$ for `F.sector.energy`. Take the mixed word with tags $\Theta_c$ and $J_{00}-J_{11}$, where 0 and 1 are two **spatial** indices and time is `Fin.last 3`. Choose once and for all the degree-four tokens $v=(4,S.\mathrm{representative}(4,\Theta_c))$ and $z=(4,S.\mathrm{representative}(4,J_{00}-J_{11}))$. The public hierarchy reads their quotient classes. At finite mesh use exactly `C.seen`. In formulas, for a token $(d,u)$ its cylinder is

$$
 O_{N,p}(u,x)=a^{-d}\,\mathrm{places}_{C.\mathrm{localSection}(d)}
 \bigl(\mathrm{scaled}_{d}(\mathrm{threshold}_N^{-1},
          \mathrm{terminal}_{d,N,p}^{-1}u),x\bigr).
$$

Here `places` evaluates a polynomial in entries and conjugate entries of oriented links with **both** endpoints in $x+\operatorname{wrap}(\mathrm{stencil}_d)$. The coefficient map and its normalization belong to this family. [Concrete hierarchy and representatives, lines 27–46 and 89–95][HB] · [Wilson insertion, lines 19–30][WB] · [Token reading, lines 20–30][SEEN] · [Initial cylinder, lines 71–87][CYL] · [Stencil and evaluation, lines 91–130][ST] · [Field and time indices, lines 48–57][PT] · [Same centered trace, lines 63–80][AOS]

**PROVED (geometry).** Take complex $f,h\in C_c^\infty(\mathbb R^4)$ with disjoint compact supports in the time window $[\delta,b]$, $0<\delta<b$. Set $O(v,f)=a^4\sum_x f(\mathrm{place}\,x)O_{N,p}(v,x)$, and for example $W=(O(v,f)-c_1)(O(z,h)-c_2)$ with fixed $c_1,c_2$ (zero is allowed). Let $R$ bound the absolute time offsets of every vertex in the two actual stencils and their reflected versions. It is fixed independently of $N,p$. For example take the maximum of $|z_{\rm time}|$ over the degree-four stencil and its signed mirror, adjoining zero to handle an empty stencil. The two ends of every used time link therefore fit in the closed slab $[l,u]$ in lattice units, where

$$
 l=\lfloor\delta/a\rfloor-R,\qquad u=\lceil b/a\rceil+R,\qquad w=u-l .
$$

Use $N$ beyond the degrees' reference cutoffs and large enough for $l\ge1$. Choose the period with positive spatial and temporal margins around the supports, including each stencil's physical extent. Only the time width enters the transfer powers. [Support and covariance, lines 44–51, 70–98 and 104–115][LOC] · [Stable stencil, lines 139–145][SS]

**PROVED (which mirror).** Use the site plane $x_{\rm time}=0$ and $\vartheta(\mathbf x,k)=(\mathbf x,-k)$. The link pullback sends a spatial link at $x$ to that at $\vartheta x$ and a forward time link to the inverse of the link based at $\vartheta x-e_{\rm time}$. Thus it reflects both endpoints, including those of temporal links. Define $\Theta W(U)=\overline{W(\vartheta^*U)}$. Reality and signed covariance give the raw reflected token `reflectedToken timeAxis`, namely the signed time mirror acting on the conjugate token. Reflection sends the smeared coefficient to $\bar f\circ\vartheta$, reverses the word, transforms each token and conjugates its constants. The scalar and the chosen difference of diagonal stresses are even under this adjoint **as classes** (reality, tensor transformation, and two equal index signs). Keep the transformed raw representatives at finite mesh. The representative map need not fix an even representative literally. The site plane fixes the anchor hyperplane exactly. The exceptional representative at $P/2$ causes no change in the smeared identity because suitability is strict on both faces. [The extraction's site plane and finite word, lines 17–31][BANKS] · [Signed pullback, lines 145–157][PULL] · [Site versus link mirror, lines 21–33 and 55–72][CUT] · [Exact reflected token and coordinate tie, lines 17–19 and 37–98][PAIR] · [Stress, lines 57–70][STRESS] · [Witness's conservation and tensor laws, lines 33–47][FIN] · [Scalar adjoint, lines 63–78][CENTER] · [Word reflection, lines 56–68][WORDS]

**PROVED (gluing with insertions).** On a slice let $U,V$ be consecutive spatial configurations and $s_x$ the time bonds between them. With $A(U)$ the product of the spatial plaquette Boltzmann factors, $w_\beta(q)=\exp[-\beta(1-\operatorname{ReTr}(q)/2)]$, use the layer weight

$$
 k(U,V;s)=A(U)^{1/2} A(V)^{1/2}
       \prod_{e=(x,y)} w_\beta\bigl(U_e s_y V_e^{-1}s_x^{-1}\bigr).
$$

Each spatial plaquette receives two halves around the cycle and each temporal plaquette occurs once. Replacing the oriented product by its inverse or a cyclic permutation leaves the weight invariant. Integrating the $s$ variables against product probability Haar gives the symmetric one-step kernel $K$. This is the positive transfer used in §1, after permuting coordinates to put October time last. For the source kernel and the exact partition integral see `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Transfer.lean` lines 523–555, 665–681, 753–762 and `.claude/science/physics-loops/ym4d-hard-route-20261030/lean/gapchain/GapChain/Periodic.lean` lines 87–98, 155–177, 191–215. The cubic coupling and plaquette convention are fixed by [PublicWilson.lean, lines 20–33][LAW].

**PROVED.** Define $B_W(U_l,U_u)$ by integrating $W$ times the product of all $w$ layer weights, including their time bonds and all interior spatial slices, and dividing by $\lambda_0^w$. At fixed mesh $W$ is bounded by continuity on a finite product of compact groups. The kernel is bounded, dominated by $\|W\|_\infty K^w/\lambda_0^w$, and defines a bounded operator. The endpoint time-bond integrations respect independent vertex gauges at the two boundaries by Haar invariance and gauge invariance of $W$. One may equivalently use the full slice with its null complement. Gluing adjacent kernels integrates the shared spatial slice exactly once. In the mirror slab reverse the order of the slices and invert the temporal bonds. Haar invariance and $k(V,U;s^{-1})=k(U,V;s)$ give the conjugate transposed kernel $B_W^*$. An empty slab gives $T^w$, so adding a constant $d$ adds $d T^w$ to $B_W$. These identities follow from finite-product Fubini before integrating out any time bond used by $W$. Choose positive gaps in these traces. On the compact slice the bounded continuous slab kernels are Hilbert–Schmidt. Composing two such kernels identifies the cyclic kernel integral with the operator trace. No uniform sup norm of a family of insertions is used.

**PROVED (two and four copies).** Put $j\ge0$ for a time translation in mesh steps, $g_0=2l$, $g=g_0+j$. In chronological order the first two slabs are $[-u,-l]$ and $[l+j,u+j]$. The wrap gap is $g'=n-2w-g$. Add a second pair at displacement $d=2u+j+h_0=2w+g+h_0$ with $h_0$ a positive integer. The two outside gaps for the four-copy trace are $h_0$ and $h'=n-4w-2g-h_0=n-4u-2j-h_0$. Require $h'>0$. In particular $g'>0$. If $\eta>0$ and $a h_0\to\eta$, the limiting strict fit is $P>4b+2t+\eta$ at $aj\to t$. To use the unshifted published coordinate box choose $P$ still larger so every copy lies strictly inside it, for example $P/2>3b+2t+\eta$ with a fixed margin and adequate spatial margins. A common lattice translation of the whole train can also center it. Fit around the circle and suitability of a particular chart are separate checks.

**PROVED (centering).** With $\mathbb E=\mathbb E_{N,p}$ the **periodic** expectation, set

$$
 M=\mathbb E W=\frac{\operatorname{Tr}(B_W T^{n-w})}{Z_*},\qquad
 U=W-M,\qquad B=B_U=B_W-MT^w.
$$

Thus $\operatorname{Tr}(BT^{n-w})=0$. The constant subtracted here is the whole word's expectation on this cube at this coupling. The selected one-point subtraction already in $\Theta_c$ and any fixed $c_1,c_2$ play different roles. Translation and mirror invariance identify all the following readings on the same periodic cube.

$$
 \begin{split}
 F(g)&=\mathbb E[\Theta U\,\tau_{aj}U]
     =\mathbb E[\Theta W\,\tau_{aj}W]-|M|^2
     = Z_*^{-1}\operatorname{Tr}(B^*T^g B T^{g'}),\\
 R_0&=F(g_0)=\mathbb E[\Theta U\,U],\\
 Q&=B^*T^g B,\qquad V_j=\Theta U\,\tau_{aj}U,\\
 F_4&=\mathbb E[V_j\,\tau_{ad}V_j]
      =Z_*^{-1}\operatorname{Tr}(Q T^{h_0} Q T^{h'}).
 \end{split}
$$

In $R_0$ the wrap exponent is $n-2w-g_0$. Both $F(g)$ and $F_4$ are real and nonnegative because their traces are squared Hilbert–Schmidt norms divided by $Z_*$. For example, $Z_* F_4=\|T^{h_0/2}Q T^{h'/2}\|_{\rm HS}^2$. At top arity the first pair has labels $(z^\dagger,v^\dagger,v,z)$, where $\dagger$ denotes the raw reflected token. If $x,y,x',y'$ are the four original lattice anchors, their sites are $(\vartheta y,\vartheta x,x'+j e_t,y'+j e_t)$. Their weight is $a^{16}\overline{h(y)f(x)}f(x')h(y')$ with the tests evaluated at the placed anchors. The eight-token term in $F_4$ uses the same tuple twice with independently summed anchors, the second tuple displaced by $d e_t$, and the product weight has prefactor $a^{32}$. Constants $c_1,c_2,M$ delete their respective slots or copies. The independent gap $h_0$ separates the two **translated pairs**, even at $j=0$. [Definition of the sampled moment, lines 73–81][PWL]

## 3. A centered trace estimate with all characters present

**PROVED.** Write $Te_i=r_i e_i$ for a complete eigenbasis, $e_0=\Omega$, $r_0=1$, and $S_X=\sum_{i>0}r_i^n$. Use the **identity** for the sector projection in the word bound. The only rank-one projection used is $P_\Omega$. For $x=B_{00}$, $q_i=\langle e_i,Qe_i\rangle=\sum_k r_k^g |B_{ki}|^2$, put

$$
 A(g)=\sum_{k>0}r_k^g|B_{k0}|^2,\qquad L=\sum_{i>0}r_i^{g'}q_i .
$$

Then $Z_* F(g)=|x|^2+A(g)+L$. The term $L$ contains both $k=0$ (backward propagation through the vacuum) and $k>0$ (excited on both arcs), summed over **all** wrap indices $i>0$. Since $g-g_0=j$, $A(g)/Z_*\le\rho^j R_0$. For $j=0$ this factor means one, including when $\rho=0$.

**PROVED.** The diagonal entry of $QT^{h_0}Q$ at $i$ dominates $r_i^{h_0}q_i^2$. Since $2g'-n=h_0+h'$, Cauchy–Schwarz gives

$$
 L^2\le S_X\sum_{i>0}r_i^{h_0+h'}q_i^2
        \le S_X Z_* F_4.
$$

For the mean, $x=-\sum_{i>0}r_i^{n-w}B_{ii}$ and $r_i^g |B_{ii}|^2\le q_i$. Using $2(n-w)-g=n+g'$ gives $|x|^2\le S_X L$ by a second Cauchy–Schwarz. Zero eigenvalues contribute zero, as the exterior powers are positive. The estimates follow for the infinite discrete spectrum by trace summability or monotone limits of the nonnegative sums. Combining the bounds gives

$$
 \boxed{\quad 0\le F(g)\le e^{-maj}R_0+
             (1+S_X)\sqrt{\theta}\sqrt{F_4}.\quad} \tag{1}
$$

This finite-mean version absorbs the two extra mean-error terms in the fixed-centering estimate of `.claude/science/physics-loops/ym4d-hard-route-20261030/library/cmteg-thermal-opus.md` lines 129–173. It holds for arbitrary off-diagonal matrix entries $B_{(e',k),(e,i)}$. Sector preservation by a stress stencil would add an unused restriction.

**PROVED (fixed centering in the earlier word estimate).** For a fixed scalar $c_*$ use $B_{W-c_*}$ and write $\widehat F,\widehat F_4$ for its raw two- and four-copy readings. Denote its periodic mean by $\widehat M$, its vacuum matrix element by $x$, and put $y=\sum_{i>0}r_i^{n-w}B_{ii}$, so $Z_*\widehat M=x+y$. The same diagonal estimates give $L/Z_*\le\sqrt{\theta\widehat F_4}$, $|y|^2\le S_X L$ and $|x|^2/Z_*\le\widehat F(g_0)$. Subtracting $|x+y|^2/Z_*^2$ from $(|x|^2+A+L)/Z_*$ yields

$$
 \widehat F(g)-|\widehat M|^2\le
 \rho^j\widehat F(g_0)+\sqrt{\theta\widehat F_4}
 +\theta\widehat F(g_0)
 +2\theta^{3/4}\widehat F(g_0)^{1/2}\widehat F_4^{1/4}.
$$

Indeed the remaining cross term is at most $2|x||y|/Z_*^2$, and $Z_*\ge1$. This is the earlier word bound with the identity sector projection. The left side equals $F(g)$ for every $c_*$.

**PROVED (large fourth moment).** Take the two-state positive transfer $T=\mathrm{diag}(1,q)$, $q=e^{-Ea}$, $E>0$, and a slab operator $B_W=\mathrm{diag}(0,q^{w-n/2})$. Set $u_*=q^n=e^{-EP}$ and $Z_*=1+u_*$. For every fitting $g$, the raw two-copy expectation is $1/Z_*$, the mean is $\sqrt{u_*}/Z_*$, and the connected expectation is $1/Z_*^2$. The raw four-copy expectation is $u_*^{-1}/Z_*$. Indeed the two-copy numerator is $q^{2w-n}q^{n-2w}=1$, and for four copies it is $q^{4w-2n}q^{n-4w}=q^{-n}$. The centered slab has entries $-\sqrt{u_*}/Z_*$ and $q^{w-n/2}/Z_*$, giving $F_4=(u_*^2+u_*^{-1})/Z_*^5$. Thus $\theta\to0$ and bounded two-copy readings coexist with an order-one wrap contribution. This positive-matrix control tests (1) without imposing Wilson's all-word convergence. It exhibits the precise failure of deleting the four-copy control from this reasoning.

## 4. The mesh limit at a fixed period

**CITED (the needed convergence).** For **each** arity, fixed token list and smooth compact test supported in the open separated configuration space, there is a row value at **every** suitable period, the limit along the **full** mesh sequence there. The row along the prescribed refined periods then converges to the test integral of the **unselected** kernel. Suitability means the entire closed support lies in the open coordinate box for every slot. The concrete extraction retains the full UV sequence even when the requested order is refined. These are stronger statements than convergence of a scalar two-point function. [PublicWilson.lean, lines 59–90][PWL] · [ChallengeSpec.lean, lines 177–188][CS] · [AcceptanceSpec.lean, lines 38–50 and 169–176][AS] · [Proof for the same witness, lines 22–38 and 109–118][COMB]

**PROVED (moving tests).** Fix $p$, a token list and a compact $K$ contained in separated configurations strictly inside the period box. On the Fréchet space $\mathcal D_K$ of complex smooth functions supported on $K$, denote the finite smear by $L_{N,p}$. It is linear, and the finite sum of evaluations in `smear` bounds its absolute value by a finite $N,p$-dependent constant times the uniform norm. For every $f\in\mathcal D_K$, the full row limit exists, so $\sup_N|L_{N,p}f|<\infty$. The closed sets $\{f:\sup_N|L_{N,p}f|\le k\}$ cover the complete metrizable space $\mathcal D_K$. By Baire one has interior, and subtracting two points of that set bounds every $L_{N,p}$ on a neighborhood of zero. A neighborhood contains a ball for a finite maximum of derivative seminorms. By homogeneity there are $s<\infty$ and $A<\infty$ with

$$
 \sup_N |L_{N,p} f|\le A\max_{|\gamma|\le s}\|\partial^\gamma f\|_\infty
 \quad(f\in\mathcal D_K).
$$

In particular $f_N\to f$ there implies $L_{N,p}f_N\to L_p f$. The constants can depend on $K,p$ and the list. The Baire argument uses pointwise boundedness on the entire test space.

**PROVED (lattice times and copies).** For fixed real $t\ge0$ take $j=\lfloor t/a\rfloor$ and $h_0=\lceil\eta/a\rceil$, and use $d=2u+j+h_0$ from the gluing. Then $aj\to t$, $a h_0\to\eta$ and $ad\to d_*=2b+t+\eta$. On a sufficiently large fixed $P$, the tests for each term of $M,R_0,F(g),F_4$ have supports in a common compact separated $K$ for that list, with margin to the coordinate faces and all diagonals. Within each copy this follows from disjoint supports, and between copies from $\delta,\eta$ and the strict fit. A translation of a smooth test by a vector tending to zero converges in every derivative seminorm, by uniform continuity of all its derivatives on a common compact. Products, conjugation and permuting slots preserve this convergence. The lattice translate is exactly sampling the translated test on its support, by the source translation law and the margin to the seam. Deleting a whole copy in the centering expansion also deletes its slots. Thus all the coefficients $M,\bar M$ in that expansion converge at this same $p$ and all the finitely many test readings converge, including $F_4$. For a two-token word these are arities at most eight. Equicontinuity is applied separately at fixed $p$. There is no UV bound on a torus having a different time period here.

**PROVED (exact dense set as a second check).** The bare `WilsonFamily` signature assumes strictly increasing denominators. Strict increase alone allows nonnested meshes. The *concrete* schedule satisfies $d_0=1$, $d_{k+1}=d_k b_k$, $b_k\ge3$, and $X=P d_N$, with $d_k$ the source denominator. Every time in $\bigcup_k d_k^{-1}\mathbb Z_{\ge0}$ is attained on every sufficiently fine mesh, hence cofinally on each good set, and this union is dense. One can choose rational-grid padding times and offsets in this same union. For arbitrary fixed $t$ the moving-test proof already works, including schedules with no dense common set of exactly attained times. The two arguments explain precisely where exact divisibility is available. [PublicWilson.lean, lines 35–52][LAW] · [Schedule recurrence and divisibility, lines 28–67 and 99–108][SCALE]

**PROVED (limits, in order).** Let $M_p,R_p,F_p(t),F_{4,p}(t)$ denote the row limits just obtained, with the centering constants in those rows. On the arbitrarily fine good meshes at this fixed $p$, (1) and Section 1 imply, with $\epsilon_P=C e^{-mP}$,

$$
 0\le F_p(t)\le e^{-mt}R_p+(1+\epsilon_P)\sqrt{\epsilon_P}\sqrt{F_{4,p}(t)} .
$$

The existence of the full row limits identifies the limits along this subset. A limit of the individual $\theta_{N,p}$ is unnecessary. Next let $p$ go out along the good cofinal part of the *same* refinement. For this fixed $t$, all limiting test shapes, including the second pair's displacement $d_*$, are independent of $p$. The volume clause gives finite limits of every term, so $F_{4,p}(t)$ stays bounded there. The error tends to zero. If $\omega$ denotes the unselected reading and $m_W=\omega(W)$, then for every $t\ge0$

$$
 0\le D_\omega(W,t):=\omega(\Theta W\,\tau_tW)-|m_W|^2
       \le e^{-mt}\bigl(\omega(\Theta W\,W)-|m_W|^2\bigr). \tag{2}
$$

The exponent is common to all words. Only a pointwise-in-$t$ fourth moment after the two ordered limits was needed. At fixed $t$ the norm on the right is finite and independent of $t$, so (2) can subsequently be used at unbounded times. For example, the array $\mathbf 1_{\{N>p\}}$ vanishes along $N=p$ and has row limit one at every fixed $p$. A diagonal estimate alone misses that row limit.

**PROVED (all separated words).** The slab construction only uses a bounded cylinder in a common padded window. A finite complex linear combination of arbitrary registered token words with joint compact separated tests has this property at every sufficiently fine mesh. Take the maximum stencil radius, reference cutoff and window over its finitely many summands. Distinctness is required within each monomial. Different summands can use the same points. Each two- or four-copy expansion still uses only one monomial per window, and different windows are separated. Products of joint tests on those windows are joint separated tests after reordering. Thus (1) and (2) apply to the entire polynomial with its cross terms and its own centering. In particular they hold for all factorized tests supported in disjoint small balls around the slots of one point word. The spectral conclusion for the full theory will use all token lists.

## 5. From a mixture bound to selected point correlations

**CITED (phase data and adjoints).** The public `Reconstructed` fields give normalization, full support, permutation symmetry, smoothness on separated configurations in each state, continuity *in the character at each such configuration*, and the pointwise mixture formula. Its imaginary-time root and boundary refer to the selected character. The group's `phase_average` is for distinct whole words. Its scalar OS clauses refer to the selected centered trace. Neither `mixture` nor the scalar nonnegativity lemma by itself is all-field phasewise positivity. [ChallengeSpec.lean, lines 117–143][REC] · [AcceptanceSpec.lean, lines 61–80][AOS] · [TwoPointPhysicalObservable.lean, lines 35–98][TP]

**CITED (the concrete laws that fill this gap).** For the same $F$, `F.room.kernel` gives the mixed table's `Hierarchy` and `F.phase.phase.states i` gives `(F.α.ensemble i).Hierarchy` for **every** character. It contains `Basic` (including normalization), `RealSpin`, `Homogeneous`, `RP`, `RPSmear`, `Smooth` and `Capped`. `RP` is positivity of the entire complex Gram form for any finite family of heterogeneous distinct point words in the strict positive half-space, including the empty word. Reflection reverses and transforms the labels. `Homogeneous` translates the entire distinct configuration by an arbitrary real four-vector. This is a different declaration from the differentiated shell identity `TranslationWard.translation`. Equality of the phase and mixed null subspaces, and `at_project`, give these point readings for the same token representatives as in the Wilson limit. [Final and its seed, lines 19–26 and 64–73][FIN] · [Selection certificate, lines 127–148][PH] · [Point positivity and hierarchy, lines 119–148][RP] · [Table laws, lines 71–99][TL] · [Quotient readings, lines 62–73][LIFT] · [Public implementation, lines 79–112][HBR]

**PROVED (take the bumps on the mixture side).** Take $A=\sum_\alpha c_\alpha w_\alpha$, a finite linear combination of distinct, strictly positive-time **point** words. Replace each slot within a word by a nonnegative smooth bump of integral one on a shrinking ball around that point. The balls within each monomial are disjoint and stay a positive distance from the mirror. For each fixed $t\ge0$, all terms of the reflected Gram sums, and of the one-word means, now approximate their point values. Indeed the appropriate mixed kernel is continuous on a compact neighborhood of the limiting separated configuration. The difference from its value at the center is bounded by its oscillation there times the $L^1$ norm of the product bump, which is one. Reflection, translation, and finite sums commute with this limit. Apply (2) first for each such smeared $A$ and then shrink the balls. This proves (2) for the point polynomial, for every fixed $t$, including $t=0$. This order never asks for a bound on the lattice value of an unsmeared field or on $F_4$ uniform as the balls shrink.

**PROVED (variance).** Write $m_i=\omega_i(A)$ and $m_A=\omega(A)$. All the following integrals over characters are of finite sums of fixed-position evaluations, or continuous products thereof, on the compact character space. Apply phasewise RP to $\tau_{t/2}A-m_i\,1$. Translation invariance and the mirror/conjugation law identify the resulting nonnegative number with $D_i(t)=\omega_i(\Theta A\,\tau_t A)-|m_i|^2$. Explicitly, the reflected half translates by $-t/2$ and moving the whole configuration forward by $t/2$ gives the mixed-time Gram reading. The two cross terms against the empty word use $\omega_i(\Theta A)=\overline{m_i}$. The point mixture identities now give

$$
 D_\omega(A,t)=\int D_i(t)\,d\mu(i)+\int |m_i-m_A|^2\,d\mu(i).
$$

The variance is bounded above by $e^{-mt}D_\omega(A,0)$ for every $t$, and hence is zero. If $m_i\ne m_A$ at a character, continuity gives a positive lower bound for the squared difference on a nonempty open set of positive measure by full support. Thus $\omega_i(A)=\omega(A)$ for **every** character, including a selected character of zero singleton measure. This argument is applied to each fixed word without intersecting an uncountable family of almost-everywhere sets. [Reflection and translation of word means, lines 45–66 and 89–125][SCT] · [Full support and point mixture, lines 123–134][REC]

**PROVED (identify before smearing).** A finite separated configuration of arbitrary times can be shifted as a whole into the strict positive half-space. Both tables have the stated real translation law. Apply the preceding equality to the shifted single word and shift it back. This proves

$$
     \omega_i(w)=\omega(w)\qquad
     \text{for every distinct registered word }w\text{ and every }i .
$$

It applies to a reflected pair regarded as **one larger word**, to equal-time spatially distinct insertions, and to every class label by surjectivity of the token projection. Thus all the separated smeared correlations and the full centered Gram inequality agree in each phase. This inference needs neither a phase-uniform bound on shrinking smears nor an exchange of phase and position integrals. Mere averaging of a nonnegative correlation would give no such pointwise upper bound. [Shift of a distinct word into a slab, lines 88–117][MIX] · [Public phase readings, lines 89–112][HBR]

**PROVED (unequal means control).** Give two deterministic, translation-invariant scalar phases probabilities $\pi$ and $1-\pi$, with $0<\pi<1$ and real constant fields $a_1\ne a_2$. They are reflection positive since a reflected polynomial square is the ordinary squared modulus in either phase. For a unit-integral one-field reading each phase has zero connected correlation, whereas the mixture has $\pi(1-\pi)|a_1-a_2|^2$ for every $t$. Continuity and full support both hold on the two-point character space. This fails (2) at large $t$. Centering within the phases before averaging would discard precisely this contribution.

## 6. A dense domain and the October time generator

**CITED and PROVED (density in the space where (2) acts).** For the mixed table, or any phase table $T_i$, the concrete time chamber has a Hilbert space from the Gram kernel indexed by `Future`, the list of all token words with internally distinct positions at strictly positive times. Its defining fields give

$$
 \langle [w],[v]\rangle=\omega_i(\Theta w\,v),\qquad
 \overline{\operatorname{span}}\{[w]:w\in\mathrm{Future}\}=\mathcal H_{\mathrm{OS},i}.
$$

The empty word gives the unit vacuum $\Omega_i$. The field `atBirth` gives $E_i(t)[w]=[\tau_t w]$ for its strongly continuous self-adjoint contraction semigroup. These identifications hold for the actual chosen chambers, including `F.α.room` and `F.α.leaps`. Consequently (2) is the quadratic-form estimate on $v_A=[A]-\omega_i(A)\Omega_i$. The set of these $v_A$ is dense in $\Omega_i^\perp$, since the orthogonal projection away from the vacuum is continuous and onto that complement. At fixed $t$ the form is bounded, so the inequality extends to the whole complement. The smooth smears also generate a dense subspace. Within a small separated neighborhood the point-vector map is norm-continuous, as one sees by expanding $\|[w(x)]-[w(y)]\|^2$ into four continuous Gram readings. Its average against a unit-mass product bump converges in norm to $[w(x)]$. This includes words with equal times at distinct spatial positions. [Positive-word space and Gram, lines 26–28 and 68–93][SCH] · [Dense span and inner products, lines 31–38][GRAM] · [Chamber and time evolution, lines 57–106][DYN] · [Chambers of the actual witness, lines 127–141][PH]

**PROVED (OS spectrum).** Let $H_i$ be the nonnegative generator, $E_i(t)=e^{-tH_i}$. Equivalently use the pushforward by $p\mapsto p_{\rm time}$ of the chamber momentum measure in the cited heat identity. On $v\perp\Omega_i$, for $0\le b'<m$ the spectral theorem gives

$$
 e^{-b't}\|\mathbf1_{[0,b']}(H_i)v\|^2
       \le \langle v,E_i(t)v\rangle
       \le e^{-mt}\|v\|^2 .
$$

Let $t\to\infty$ and then $b'\uparrow m$. The vacuum is fixed at every time. Thus $\mathbf1_{[0,m)}(H_i)=P_{\Omega_i}$, including for the mixed chamber. As an independent check of phase identification within this construction, the mixed fixed subspace is now a complex line. The closed unital star algebra generated by slab compressions to that line consists of scalar operators, and contains every scalar multiple of the identity. It has one unital complex-algebra character because such a character fixes all scalars. `Resolution.Out.onto` is bijectivity of the parametrization by these characters. The concrete character space for this extraction therefore has one point. The direct variance argument above did not require that parametrization to be minimal. [Heat and momentum, lines 30–50 and 77–86][PROJ] · [Fixed subspace, lines 13–25][GROUND] · [Compression algebra and characters, lines 24–86][ALG]

**CITED (the real-time identification).** `OperatorContent.dense_words` concerns the Wightman vectors `F.action.operators.vector`. Density of those vectors by itself gives no relation between $H$ on that domain and (2). The concrete source supplies the relation. `Construction.constructed` gives the very same `F` and an `EveryPhase.Almanac F`. For each character its `J i` maps the Wightman space into that phase's time chamber, `links i` is an `Attachment`, and `cores i` supplies its `FieldCore`. The attachment preserves norms, maps the vacuum to the empty word, and intertwines real translations. `reaches` also proves it is onto. At the selected point `baseC` and `baseR` identify the chamber and actor with `F.α.leaps` and `F.action`. The public `view` uses that actor's actual translation operators, momentum PVM, field domain and vacuum. [AcceptanceSpec.lean, lines 110–127 and 138–149][AS] · [Construction.lean, lines 15–28][CON] · [Almanac fields, lines 108–132][ALM] · [Attachment, lines 154–165][ATT] · [Translation and vacuum intertwining, lines 98–106][INTER] · [Surjectivity, lines 20–25][REACH] · [PublicView.lean, lines 14–49][VIEW]

**PROVED (selected Hamiltonian).** For any boundary vector $x$, `bHeat_pair` identifies the actual quadratic form, with the physical time normalization, as

$$
 \langle J_i x,E_i(t)J_i x\rangle
   =\int_{\mathbb R^4} e^{-t p_{\rm time}}\,d\mu^{\,i}_x(p).
$$

Here $\mu^{\,i}_x$ is the diagonal **Wightman** momentum measure on the actor's Hilbert space. Its support is in the forward cone. The character-function identity for the real translations is in radians, so $p_{\rm time}$ is their Stone generator in these units. If $x$ is orthogonal to the Wightman vacuum, its image is orthogonal to $\Omega_i$ and has norm $\|x\|$. Apply the same $[0,b']$ estimate to the positive integral above. This gives $P^i(\{p:0\le p_{\rm time}<m\})=P_{\Omega_{\mathrm W,i}}$. In particular the time generator of the selected October theory has a simple vacuum and spectrum in $\{0\}\cup[m,\infty)$. An isometry with the stated heat identity already suffices in this direction. The onto property also identifies the full spaces. This step does not infer a generator identity from an OPE or an equality of formal analytic boundary values. [Boundary heat and actual PVM, lines 88–109 and 124–126][BHEAT] · [Frequency convention, lines 63–68][FREQ] · [Phase axioms, lines 50–81][HEAD]

**PROVED (the source's boundary distributions).** On the singleton character space the normalized phase measure is the selected point mass. For any list of registered field labels and any joint boundary test, the source's `Headline.Reconstruction.average` integrates the actual phase boundary distribution to the unselected one. Its integral now equals its selected value, and `baseB` identifies that contour with $F.A$. Thus these *specified real-time distributions* also agree. This uses the source's full boundary average. Section 7 describes the separate freedom in Euclidean extensions of the separated readings. [All-character boundary average, lines 73–81][HEAD] · [Selected contour, lines 127–132][ALM]

**PROVED using CITED nontriviality.** The source's selected centered trace has a strictly positive reflected two-point reading at some positive separation, by the positive short-distance coefficient. The one-point mean vanishes in the selected state. The one-token point vector at half that separation therefore has positive norm in the vacuum complement, by the same adjoint and Gram identity. Transport by the onto attachment gives a nonzero excited space. Some finite energy interval on that complement has positive spectral weight, since an increasing union of bounded intervals exhausts the time spectrum. Thus the bottom of the excited spectrum is finite and at least $m$. Its exact value remains undetermined. The working group's positive `MassLimit` is a different observable. [ChallengeSpec.lean, lines 145–149 and 168–175][TRACE] · [Actual selected centering, lines 44–59][WTRACE] · [Selected positivity, lines 100–112, and the definition of MassLimit, lines 129–137][TP2]

## 7. Which premises come from which source

| Premise or conclusion | Status at the two public pins and the lane pin |
|---|---|
| Same-coupling full pressure entrance with one $r$, cofinal refined periods, arbitrarily fine *jointly good* meshes at each | **CITED as the problem's assumption.** First unproved physical input. The common reference coupling, running slope and public Wilson limit do not assert this inequality on auxiliary tori. |
| Full positive rectangular transfer and quadratic contraction on the sublevel | **CITED**, given finite inputs. The period comparison, target purity, all-sector ratio and full thermal fraction are **PROVED** in Section 1. |
| Literal stencils, finite signed reflection, time translations, insertion adjoints, simultaneous two- and four-copy cyclic readings | **CITED** for the concrete cylinders and signed covariance. **PROVED** for their slab kernels and centered estimate in Sections 2–3. In the abstract `WilsonRegularity` record the insertion clauses give continuity, gauge invariance and finite support. The raw signed and translation laws used here require the concrete family or explicit additional hypotheses. |
| Fixed-$p$ UV and refined-volume IR convergence for all compact separated token tests | **CITED**, including arities four and eight for the example. **PROVED** for mesh-rounded tests and the finite centering expansions in Section 4. |
| Phasewise point-word positivity, whole-configuration translations, phase probability, continuity and full support | **CITED** from the concrete phase certificate and the public mixture fields. **PROVED** that variance vanishes and every phase has the same separated readings in Section 5. |
| Positive-time Euclidean density and a common physical time generator | **CITED** from the actual Gram spaces, chamber translation, attachment and boundary heat identity. **PROVED** that the estimate reaches the entire selected Hilbert space in Section 6. |
| A new end-to-end kernel theorem at these inputs | **CHECKED by the author for scope.** The new pressure-to-word-to-spectrum implication here is a written proof. The local Lean transcript below covers integer arithmetic only. |

**PROVED (collision boundary).** Tests supported compactly inside the separated set cannot determine a distribution supported on a partial diagonal. For example, adding a nonzero multiple of integration against $\delta(x_1-x_2)$ changes a two-point functional on tests nonzero on that diagonal and gives zero change on every test used above. Point evaluation on the diagonal is continuous in the unrestricted Schwartz topology, so tests vanishing near it cannot be dense there. The norm-density statement in Section 6 uses the Hilbert norm defined by the source's point-word Gram matrix. The concrete witness separately supplies `Hierarchy.Contacts`. For every phase option, arity and list it gives *an* extension to continuous linear functionals on all smooth compact tests, fixed on the separated ones. After Section 5 a common extension can be chosen for all the identical separated kernels. The clause leaves its diagonal terms undetermined by those kernels, and fixed-period convergence of finite Wilson smears on overlapping supports is a further assertion. Identifying particular contact terms from a lattice limit would require that extra agreement. [October contact specification, lines 9–14][CONTACT] · [Construction of the witness, lines 13–25][CON]

**CITED and PROVED (growth boundary).** `Table.Capped` controls derivatives away from coincidence with constants depending on arity, labels and derivative order. For zeroth order, `Work.B11.phase_cap` gives $K^n(n/s)^{Bn}$ at separation $0<s\le1$, uniformly in the character and arity at bounded raw-token degrees and norms. It applies with `F.phase.phase.lengths.cap` and `chosen`. In particular on a fixed compact separated set this is a uniform majorant if a phase integral of smooth smears is desired. Joint measurability there also follows by approximating the position by a measurable choice from successively finer finite nets. Each approximation is jointly measurable and continuity in position gives pointwise convergence. The point argument needs neither of these steps. The group's arity-linear OS growth, integrability and pairing predicates in `PhaseAndOS` are for the repeated selected centered scalar on `ZeroDiagonalSchwartz`, which vanishes to all orders at coincidence. An independent all-field distributional reconstruction would need its own mixed-label estimates, density in its own topology and identification with physical time. The pressure proof supplies compact separated estimates one polynomial at a time. For the concrete spectral claim the chamber and attachment declarations carry those Hilbert-space obligations, without a new extension through collision sets. [Capped, lines 94–99][TL] · [Whole-word phase bound, lines 58–73][B11] · [Separation bound and AllCopy, lines 101–115][SLAB] · [Scalar OS and growth, lines 63–80][AOS] · [Scalar arity estimate, lines 19–27 and 91–97][ARITY] · [Diagonal-flat definition, lines 139–142 and 167–169][ZERO]

**PROVED (scope of the theorem).** For the fixed concrete SU(2) family, extraction and phase data at the pins, the hypothesized full seed suffices for (1), (2), equality of all separated phase readings, and the selected full registered-field gap $m$. At the level of `PublicWilson` and `ChallengeSpec` alone, the first missing bridge after the finite spectrum estimate is the concrete raw insertion's translation and signed mirror covariance. Subsequent bridges require all-word phase positivity, a dense Euclidean domain and its identification with the chosen time evolution. `Accepted` binds the concrete `C.Makes`, `Final` and `SourceConclusions` through which the cited declarations supply them. The finite pressure comparison varies extents at a single lattice spacing and coupling. The mesh limit then holds at each fixed suitable $P$. The conclusion concerns the specified refinement and gauge group.

## Verification record

**CHECKED by the author, Lean 4.36.0.** The four arithmetic statements in `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmteh-thermalport/R2245.lean` clear positive denominators, check the constants and count the characters, word slots and mesh powers. Each uses plain `decide` followed by `#print axioms`. The final source was replayed directly in the assigned Mini replay folder with `lean -j1 -M 4000 R2245.lean`. The SSH alias failed to resolve from this checkout on the assigned Mini. The memory check immediately before replay showed 67 percent free. Lean exited with code zero and printed the following complete output.

```text
'R2245.seedConstants' does not depend on any axioms
'R2245.pressureConstants' does not depend on any axioms
'R2245.purityConstants' does not depend on any axioms
'R2245.counts' does not depend on any axioms
```

**CHECKED by the author, failed route and scope.** The initial attempt with library rationals failed because `decide` got stuck reducing rational multiplication and comparison. The archived transcripts are `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmteh-thermalport/R2245-rat-attempt.log` and `.claude/science/physics-loops/ym4d-hard-route-20261030/ym4d-cmteh-thermalport/R2245.log`. I read the pinned public declarations and the lane's copies of all three assigned notes. The alternate lead-clone path was unavailable. The finite analytic and continuum implications above are written proofs. Rebuilding the upstream projects and independent review of this row were outside this verification.

[PW]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/PublicWilson.lean#L20-L90
[CS]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/ChallengeSpec.lean#L177-L188
[WB]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/WilsonBridge.lean#L19-L55
[CON]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/Construction.lean#L13-L39
[AS]: https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/checks/AcceptanceSpec.lean#L32-L176
[REG]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/ChallengeSpec.lean#L11-L22
[HB]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/HierarchyBridge.lean#L24-L95
[SEEN]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Extraction/LatticeFamily.lean#L20-L30
[CYL]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Source/Insertion.lean#L71-L87
[ST]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Source/Local.lean#L91-L130
[PT]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/PublicTheory.lean#L48-L57
[AOS]: https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/checks/AcceptanceSpec.lean#L61-L80
[LOC]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Source/Construction.lean#L44-L115
[SS]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Source/Local.lean#L139-L147
[BANKS]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Extraction/Banks.lean#L17-L31
[PULL]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Lattice/Path.lean#L145-L157
[CUT]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Cells/Cut.lean#L21-L72
[PAIR]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Extraction/Pairs.lean#L17-L98
[STRESS]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Euclid/Stress.lean#L57-L70
[CENTER]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/TraceExtension/Centered.lean#L63-L78
[WORDS]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Euclid/Words.lean#L56-L68
[LAW]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/PublicWilson.lean#L20-L57
[PWL]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/PublicWilson.lean#L59-L90
[COMB]: https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/checks/CombinedAcceptance.lean#L22-L118
[SCALE]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Lattice/Scale.lean#L28-L109
[REC]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/ChallengeSpec.lean#L117-L143
[TP]: https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/checks/TwoPointPhysicalObservable.lean#L35-L98
[FIN]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Spec/Closed.lean#L19-L73
[PH]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Phase/Mixture.lean#L127-L148
[RP]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Euclid/Words.lean#L119-L148
[TL]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Euclid/Table.lean#L71-L99
[LIFT]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Euclid/Lift.lean#L56-L73
[HBR]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/HierarchyBridge.lean#L79-L112
[SCT]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/OS/Schwinger.lean#L45-L125
[MIX]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Phase/Mixture.lean#L88-L117
[SCH]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/OS/Schwinger.lean#L26-L93
[GRAM]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Hilbert/Kolmogorov.lean#L31-L38
[DYN]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/OS/Dynamics.lean#L57-L106
[PROJ]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/EveryPhase/Projection.lean#L30-L86
[GROUND]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/OS/Core.lean#L13-L25
[ALG]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Phase/Mixture.lean#L24-L86
[ALM]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/EveryPhase/Pack.lean#L108-L132
[ATT]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Next/BOUNDARY/Core.lean#L154-L165
[INTER]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Fields/Spectrum.lean#L98-L106
[REACH]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/EveryPhase/Projection.lean#L20-L25
[VIEW]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/PublicView.lean#L14-L49
[BHEAT]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/EveryPhase/Projection.lean#L88-L126
[FREQ]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Spectral/Frequencies.lean#L63-L68
[HEAD]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Nonperturbative/HeadlineSpec.lean#L50-L81
[TRACE]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/ChallengeSpec.lean#L145-L175
[WTRACE]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/TraceExtension/WilsonTrace.lean#L44-L59
[TP2]: https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/checks/TwoPointPhysicalObservable.lean#L100-L137
[B11]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Work/B11.lean#L58-L73
[SLAB]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/OS/Slabs.lean#L101-L115
[ARITY]: https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/checks/ArityGrowth.lean#L19-L97
[ZERO]: https://github.com/yang-mills-group/YM/blob/319ecd5274241200b27bb5b143a59133fd670ea6/submissions/openai-20261028/checks/YangMills/OSRecon/Vendored/ZeroDiagonal.lean#L139-L169
[CONTACT]: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/ContactSpec.lean#L9-L14

RESULT: PROVED conditional on the full seed at the actual target coupling. The proposed constants control every target slice, the full periodic thermal weight and, through the mesh-first word limits and the concrete October reconstruction, the selected physical spectrum with gap at least $\log(10/7)/(2r)$. A neutral seed, a lone diagonal sequence, or a two-copy bound without four-copy control fails to justify the corresponding step. The first unproved physical input is the full pressure entrance on the stated period-by-period good meshes.
