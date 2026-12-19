# SF97a. Short time translates and the vacuum in two Wilson limits

19 December 2026 UTC. OpenAI GPT-6.3 Astra at max. Same-family author argument, no independent check, framework premise or empirical input. Based on the target branch at 2b4985f. I use [PH70 §1](phase70.md), [MF70 §§3–4](field70.md), [GX71](gibbs71.md) and [MA63](match63.md) as working inputs, including their reflection and infinite-plane assumptions. The calculation below does not verify them.

## 1. Scope and result

Use ordinary isotropic four-dimensional pure Wilson SU(2), probability Haar, exponent β times the sum of plaquette half traces. At each cutoff first use a jointly translation-ergodic stationary Gibbs phase as in those inputs. Let β and the inverse spacing $m$ tend to infinity with $m\le C\beta^{17/36}/\log^A(2\sqrt\beta)$ for sufficiently large fixed $A$, the **already gapless** range of GX71. Write $R$ for the positive norm-one row transfer, $H_m=-m\log R$ and $[F]$ for the reflected vector. Physical delays are rounded to integer steps. No transfer to a prescribed finite spatial cube is assumed.

Use the single bounded centered magnetic reading $B_m$ on a time slice in MF70 §4, with the bump specified below. Fix a buffer $u>0$ and duration $D>0$. For deterministic coefficients take

$$
 F_m=\sum_{0\le j\le mD} a_j\,\tau_{\lceil mu\rceil+j} B_m,
 \qquad \|[F_m]\|=1,\quad b_m=\|F_m\|_{L^2(\mathrm{raw})}.
$$

With constants depending only on the fixed reading and box, for every fixed $B\ge1$ and $0<h\le1$,

$$
 \limsup_m\sup_{b_m\le B}\|1_{[0,h]}(H_m)[F_m]\|^2
 \le C\min\{1,[h\log(2+B)]^8\}.                                      \tag{1}
$$

An empty supremum here means zero. Conversely for every sufficiently small fixed $h$ there are such readings at every sufficiently fine cutoff with **at least half** their squared norm in this band and $\|F_m\|_\infty\le\exp(C/h)$. Thus a fixed fraction in this band costs $\exp(\Theta(1/h))$ in raw norm for this class in the stated order of limits. This is a bound for the whole time-translate span of the chosen row, with arbitrary signed coefficients and no bound on their count beyond support. It is not a uniform rate for a prescribed $h=h_m\downarrow0$.

For **any** prescribed $A_m\to\infty$, even arbitrarily slowly, the same fixed box admits countably many families with $\|F_m\|_\infty\le A_m$ eventually, centered and of unit reflected norm. Their limiting translated reflected Gram matrix is the identity at **all** finite physical forward delays and spatial translations. Every one tends weakly to zero against the full raw-bounded buffered completion of MA63. Adjoining them to a matched system by these Gram limits gives an extra $\ell^2$ of translation-invariant vectors. The original system remains a reducing subspace with its original simple vacuum. Its identified Maxwell states have acquired no new vectors. This disproves transferring simplicity to all local cutoff vectors of bounded reflected norm even with the specified growth restriction. It provides neither a new physical phase nor a field algebra for the enlargement.

## 2. The input measure and a choice of bump

For $B_m$ take the centered $\sin |M|/|M|$ of the transported tangential $12$ magnetic row, the value at zero set to one, with the paths, normalization and shifts of MF70. Denote by $\nu_m$ its time-zero row spectral measure for $H_m$. By the row identification PH70, reflected and raw norms agree on a time-zero row. MF70 and GX71 give, with $v=\int\rho$,

$$
 \nu_m\Rightarrow\nu=e^{-v}\sum_{k\ge1}\frac{\rho^{*2k}}{(2k+1)!},
 \quad
 \rho=(p\mapsto |p|)_*\left[
 \frac{(p_1^2+p_2^2)|\widehat b_0(p)|^2}{2|p|}\frac{d^3p}{(2\pi)^3}
 \right].
$$

Indeed the two-row laws give every positive-time Laplace value, also at delays tending to a fixed value by rounding or monotonicity. The single-row second moment supplies the total mass. Polynomial approximation in $e^{-E}$ on $[0,1]$ thus gives weak convergence on the compactified energy half-line, without loss at infinity.

Choose a nonnegative smooth compactly supported bump with $|\widehat b_0(p)|\ge c e^{-C|p|}$. To see existence, in one dimension convolve the densities of $2^{-j}X$, $j\ge1$, with $X$ of density proportional to $e^{-x}$ on $[0,1]$, using independent copies. The sum lies in $[0,1]$. The modulus of one unscaled transform is
$|1-e^{-1-i\xi}|/[(1-e^{-1})\sqrt{1+\xi^2}]$.
It is at least $(1+\xi^2)^{-1/2}$ and at most $\min(1,C/|\xi|)$. The first $k$ factors give arbitrary power decay as $k$ varies, hence a smooth density by Fourier inversion. The log of the full product is bounded below by $-C|\xi|$ by summing $\log(1+2^{-2j}\xi^2)\le 2^{1-j}|\xi|$. Take the threefold coordinate product. A translation and fixed dilation allow a smaller support.

The radial density of $\rho$ lies between $c E^3e^{-CE}$ and $CE^3$. The twofold convolution therefore gives a lower $c E^7e^{-CE}$. For each higher power, bound the first pair by $CE^7$ and integrate the remaining factors at cost $v^{2k-2}$. Thus for $\mu=e^{-2uE}\nu$ and some $a>0$,

$$
 c E^7 e^{-aE}\le d\mu/dE\le C E^7 e^{-2uE},\qquad d\nu/dE\le C E^7.   \tag{2}
$$

## 3. The raw cost of the whole translate span

Let $\alpha_m=\sum a_j\delta_{j/m}$ on $[0,D]$, $f_m(E)=\alpha_m(e^{-sE})$ with $s$ the argument, and $u_m=\lceil mu\rceil/m$. The reflected measure is $|f_m|^2 e^{-2u_m E}\nu_m$. The raw norm squared is instead

$$
 b_m^2=\int\sum_{i,j}\overline a_i a_j e^{-E|i-j|/m}\,d\nu_m(E).       \tag{3}
$$

Stationarity and row transfer give the absolute difference. The integrand is nonnegative by the Fourier transform $2E/(E^2+\xi^2)$ of $e^{-E|s|}$, with the constant and diagonal kernels at the endpoints zero and infinity in energy. On $[1,2]$ the transform dominates $c/(1+\xi^2)$ and the band has uniformly positive mass eventually by (2). Consequently

$$
 \int |\widehat\alpha_m(\xi)|^2\frac{d\xi}{1+\xi^2}\le C b_m^2,
 \qquad |\alpha_m(g)|\le C b_m\|g\|_{H^1[0,D]}.                      \tag{4}
$$

For the second bound extend $g$ outside by endpoint values times decaying exponentials, use the one-dimensional trace bound and Fourier Cauchy. This avoids assuming a total variation bound on the coefficients.

Along any bounded-budget sequence take a weakly convergent subsequence in the dual of $H^1[0,D]$, with limit $\alpha$. Then $f_m\to f=\alpha(e^{-sE})$ uniformly on bounded energy sets by compactness of this family of tests there. Also $|f_m(E)|\le CB(1+E)$. The positive buffer bounds the high-energy tail uniformly, so $\int|f|^2d\mu=1$ and band masses converge at every finite $h$, using (2). This compactness step applies to choices approaching the suprema in (1).

In $x=aE$ put $L_n=L_n^{(7)}$, $w=x^7e^{-x}$, $d_n=(n+7)!/n!$. Use
$$
 w L_n=\frac{1}{n!}(d/dx)^n(x^{n+7}e^{-x}),\qquad
 L_n(x)=\sum_{j=0}^n\binom{n+7}{n-j}\frac{(-x)^j}{j!}.
$$
Product differentiation gives the series. Integration by parts $n$ times gives orthogonality against lower degrees and squared norm $d_n$ from the leading coefficient. Polynomials are dense in $L^2(wdx)$ since a perpendicular function times $w$ has a Laplace transform analytic for $\Re z>-1/2$ with every derivative zero at zero, then use Fourier uniqueness. For $P_n=L_n/\sqrt{d_n}$ the coefficients of $f(x/a)$ are

$$
 c_n=\sqrt{d_n}\,\alpha\!\left(\frac{(s/a)^n}{(1+s/a)^{n+8}}\right),
 \quad \sum |c_n|^2\le C,\quad |c_n|\le CB(n+1)^{9/2}r^{\max(n-1,0)},  \tag{5}
$$

where $r=D/(a+D)<1$. The first formula follows by the same integrations by parts against $e^{-sx/a}$, interchanging the integral and functional in $H^1$ by exponential integrability. The sum uses (2), the last bound (4) and one derivative in $s$.

Take $N=\lceil C_0\log(2+B)\rceil$ for a sufficiently large fixed $C_0$. For $0\le x\le1/N$, the series gives $|P_n(x)|\le C(n+1)^{7/2}e^{nx}$, since the binomial ratio to its constant term is at most $n^j$. Up through $N$, Cauchy bounds the sum by $CN^4$. Above $N$ use (5) and $r e^{1/N}<\sqrt r$ to bound the entire tail by a constant on increasing $C_0$. The expansion agrees with the continuous $f$ there by uniform tail convergence and $L^2$ uniqueness. Integrating against (2) through $h\le1/(aN)$ gives (1). For larger $h$ use unit mass with an enlarged constant.

## 4. Matching cost and hidden states

Set $x=e^{-DE/(6n)}$, $\cos\theta=2x-1$ and take

$$
 k_n(E)=\left[\frac{\sin(n\theta/2)}{n\sin(\theta/2)}\right]^{12}.    \tag{6}
$$

The value at zero is one. The square of the bracket is
$n^{-2}(n+2\sum_{j=1}^{n-1}(n-j)T_j(2x-1))$, by squaring a geometric sum. The cosine polynomials satisfy $T_{j+1}=2(2x-1)T_j-T_{j-1}$ at this argument, so their absolute coefficient sums are at most $7^j$ by induction. Thus (6) is a polynomial of degree at most $6(n-1)$ with absolute coefficient sum $\le C^n$. Each monomial is a forward shift of at most $D$.

For $0<E\le n$,
$0\le k_n(E)\le \min(1,C(nE)^{-6})$
since $\sin^2(\theta/2)=1-x\gtrsim E/n$. For $E>n$ it is at most $Cn^{-12}$. On $0\le E\le c/n$ it is bounded below by a positive constant by taking $c$ small. Write $z_n=\int k_n^2d\mu$. By (2),

$$
 c n^{-8}\le z_n\le C n^{-8},\qquad
 z_n^{-1}\int_{E\notin[\delta/n,L/n]} k_n^2d\nu
 \le C(\delta^8+L^{-4}+n^{-16})                                    \tag{7}
$$

for $0<\delta<1<L\le n^2$. Indeed integrate $E^7$ below $\delta/n$, and $(nE)^{-12}E^7$ above $L/n$ through $n$, then use finiteness of $\nu$. The tail bound uses the **unbuffered** measure. In particular the unbuffered squared norm divided by $z_n$ tends to one, by concentration and continuity of $e^{-2uE}$ at zero.

For each fixed $n$, round the monomial times down to whole steps, combine coincident coefficients, and normalize by the actual reflected norm. This norm before division tends to $\sqrt{z_n}$ by weak convergence and the positive buffer. The unbuffered masses and band integrals also converge since the fixed polynomial has bounded coefficient sum, the nonconstant times stay positive eventually and $\nu$ has no atoms, including at infinity. The supremum cost after division is at most $C n^4 C_1^n$ eventually, using $|B_m|\le2$. First take a large fixed $L$, then $n=\lceil L/h\rceil$ for small fixed $h$ in (7). This proves the converse to (1).

To construct the countable family, at stage $k\ge2$ use $k$ choices $n_{k,j}=k^{4j}$ for $1\le j\le k$. In (7) set $\delta=1/k$, $L=k$. The $k$ intervals are disjoint, have largest endpoint at most $k^{-3}$ and have outside squared mass $O(k^{-4})$ for each filtered row, even without its initial buffer. For fixed stage there are finitely many norm, mass and supremum conditions. Choose successive cutoff thresholds increasing to infinity so that the same bounds with an added $k^{-2}$ error hold and all supremum costs are below the prescribed $A_m$ for the entire corresponding tail. Use the largest available stage, introducing each fixed $j$ when $k\ge j$. The unbuffered squared norms can also be required to differ from their fixed-stage limits by at most $k^{-2}$.

Spatial translations and forward transfer preserve the spectral intervals. For two different indices the translated pairings tend to zero by projecting to the disjoint intervals and using Cauchy on the errors. For each single index the joint cone of [MA53 (2)](match53.md), used in MA63, gives $|p_i|\le2 E/m$ on this band for one-step principal momenta. On it every bounded physical spatial shift and bounded forward delay act within $O(k^{-3})$ of the identity, with constants uniform on compact shift sets. Removing all or part of the initial buffer also has vanishing norm cost, by (7) on the unbuffered row and the same band argument. This covers all shifted filters whose initial row stays in the future, including rounding. The limiting reflected Gram forms are positive as limits of finite positive forms and the new spatial translations and time semigroup are strongly continuous, indeed identities. No convergence of coincident raw products of the growing readings is claimed.

For a centered MA63 generator $G_m$ with raw norm bounded by $b$ and physical support width at most $W$, MA63 (2) bounds its norm in this entire low band by $C b W k^{-3}$, enlarging $W$ slightly for rounding. The new vectors are exactly centered, so the constant pairing is zero. The mixed pairings therefore vanish by splitting at $k^{-3}$, also with translations. Density extends this to every vector in the original matched completion. On any common countable matched system, or in the MA63 ultralimit, adjoining these families and completing the linear span gives the orthogonal direct sum stated above. In particular their raw norms must diverge. This last necessity also follows directly from MA63 (2).

Even at a cutoff-dependent finite forward wait $w_m$ in steps the unit vector obtained after renormalizing a single family remains concentrated below $k^{-3}$. Its measure is tilted by $e^{-2w_m E/m}$, a decreasing function, so the lower-interval probability can only increase. Its ratio of norms over any fixed subsequent physical duration thus tends to one, with no lower bound on the norm **before** renormalization. Orthogonality between distinct renormalized families after such unrestricted waits is not asserted.

## 5. Decision and verification targets

The failure is a change in which sequences are taken before completion. Each short-translate polynomial at fixed degree lies in the original span. The diagonal normalized sequence is weakly null there and has no strong limit there. At the same couplings [GA30](activation30.md) would need its own finite-volume heat upper and matching order, and its uniform clipping premise cannot cover these sequences. At a calibration with an actual uniform centered gap no such concentration is possible, since the row spectral projection would already vanish. This argument does not estimate the heat or calibrated dynamics on longer scales.

For a proposed extension by unbounded cutoff fields, test approximability in reflected norm by bounded-raw local families **before** adjoining those fields. For a single proposed family a sufficient test is that the distance to a uniformly raw-bounded family in the chosen matched system (or the full MA63 ultracompletion), with fixed physical box and positive buffer can be made arbitrarily small in cutoff limsup, with bounds allowed to depend on the error. This makes its vector belong to the original completion. The examples above have limiting distance at least one to every such family. Independently, the physical problem requires a nonzero calibrated witness, total field identification and a positive edge on the *same* law beyond the excluded range.

Falsifiers for the derivation include failure of the stationary Gibbs row representation, lack of the time-zero mass convergence, a coefficient estimate substituting a sum of times for the absolute difference in (3), or a diagonal choice interchanging a shrinking energy window with weak convergence. A test against a single bounded witness cannot detect the new directions. The script [filters97a.py](filters97a.py) checks the finite polynomial and kernel identities by separate exact expansions.

**Search and attribution.** Searched the branch part and record for raw normalization, Reeh–Schlieder, spectral filters, hidden levels and short time translates. Compare [MA57](match57.md) and [CR62](critic62.md) on excluded scope. Default-branch GitHub searches “Wilson Reeh Schlieder” and “Wilson raw norm” returned no hits. The open PR query “Wilson spectral gap local” returned a chirality consolidation. No priority claim. Ran Ber, Oded Kenneth and Benni Reznik, [pp. 3–4, (7)–(8)](https://arxiv.org/pdf/1405.0063#page=4), use a finite real-time oscillatory source with amplification outside the target frequency range. Its success-probability estimate is not used here. The actual filter (6) uses a positive-energy Laplace transform and its price is the raw Wilson second norm. Compare [NIST DLMF §18.3, Table 18.3.1](https://dlmf.nist.gov/18.3) and [§18.5](https://dlmf.nist.gov/18.5) for the classical polynomial conventions. The identities used above were derived directly.
