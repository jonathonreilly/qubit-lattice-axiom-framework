# Repo search

FINISH 1739. Codex cross-provider check of Claude Fable 5.2, row 1732, at `ad30119be6d52`. Research text only. The queue assigns gpt-6.2-astra at xhigh and moves this check to the laptop.

- I searched Markdown and TeX on `origin/main@8b11ae2bb`, `pr/10114@f76f6c649`, `pr/10133@89faef229`, `pr/10134@1e70c7211` and `pr/10141@c73ad7b17`. Terms included *Polyakov loop*, *Eguchi–Kawai*, *Gross–Witten*, *Shen/Zhu*, *trace-polynomial tangent*, *block point*, *constant-coefficient matrix weight*, *60 squares per site* and *largen-lv2*. The narrow certificate search returned no lines. All five refs have `plaquette-bootstrap-closure-20260503/LITERATURE_BRIDGES.md:29`, which credits Eguchi and Kawai for large-rank reduction and loop equations. Main's `research/mass-gap/library/gap-skeleton-max.md:332` reports the Shen–Zhu–Zhu sufficient range $|\beta|<1/[16(d-1)]$. In row 1709's convention $\beta=2/\lambda$, this gives $\lambda>96$ in four dimensions. These are **CITED** precedents for the method and the window. Neither passage gives the tangent kernel or the 60 squares.
- In this checkout, `gap-largen-build-astra62.md` (1709) gives the lift and contractions (1)–(3), the precise certificate (5)–(8), a test that uses other links (Lemma 6), the ordered plaquette Hessian (Lemma 7), and the one-link exterior $A=(3/4)I$ in (24). `gap-largen-build-astra62-check-opus.md` (1731), §§1–4, checks the conditional Theorem 4. `gap-largen-ps7-fable.md`, (P) and Theorem U1, already identifies the symmetric stationary Gross–Witten moments, $t_1=1-1/(2g)$ for $g\ge1$. O2 uses that state. It needs no uniqueness result. `gap-largen-lv4-fable.md` (1741), Theorem F, reports a different 41-square bound at $\lambda>256/3$. Its assigned check is row 1745. Here I check only the 60-square identity. `ladders/LANGEVIN.md` assigns the check of row 1732 to row 1739. The registry search found no competing owner. The target-specific prior file was absent. The 8 November repo digest covers earlier RG work.
- Sussman and Alpoge, with Claude and Codex, supplied the outline and account at the specified revision. I searched the outline chunks, obligations and account index for the named Langevin, one-link, centre, Polyakov and saddle terms. Neighbouring rows in chunks 01, 09 and 30 and the obligations at 588–599, 9571–9573 and 32486–32490 locate the relevant distinctions. The outline gives a gapless example with correlation $(1+t)^{-2}$ at 588–599, restricts (FX30) to constrained classical variables at 9568–9573, and writes the Wilson weight at 32534–32538. CA-I 2698–2713 asserts $H\ge0$ and explicitly excludes a mass gap. These passages supply no LV2 tangent certificate. No Balaban estimate enters this check.

## Statement under test

Line numbers below refer to `gap-largen-lv2-fable.md` unless prefixed by 1709. Write $\tau=\operatorname{Tr}/N$. In (6), $q$ is one fixed, finite trace polynomial with two tangent letters, $Q=\sum_x q_x$, and $E=\sum_e\tau(v_e^*v_e)$. The identities for the three bounds use trace squares and differences of translates. Their sum on a periodic box gives $aE\le Q\le bE$ and $\mathcal G_0Q\le-\delta E$. All three constants and the polynomial are independent of rank. The one-link obstruction tests even the weaker conditions $Q\ge0$ and $\mathcal G_0Q\le-\delta E$. In this check $g\ge0$ is the strength of a scalar staple. Row 1709 gives the one-link density proportional to $e^{gN\operatorname{Re}\operatorname{Tr}U}$ when $A=gI$. Each of six identity staples contributes $2/\lambda$, hence $g=12/\lambda$. The paired staples in (24) instead give $g=12\cos\phi/\lambda=3/4$ because $\cos\phi=\lambda/16$.

## One link

**Lemmas A and B, lines 46–70 — HOLDS (PROVED), with a scope condition on line 54.** The only cross term in the product rule for the lift puts one basis matrix in each trace. Formula (3) gives it a factor $N^{-2}$. Thus $\mathcal G_0$ is a derivation on products of formal traces. If every one-tangent trace vanishes, a product with one tangent in each of two traces and its leading derivative both vanish. A tracial state must be positive to evaluate a square. A translate difference cancels after the periodic sum, or under a translation-invariant state. At a single site with arbitrary data it need not cancel. For B, minimize $Q/E$ on the compact unit tangent sphere bundle. At a contact point the first derivatives of $Q-c_*E$ vanish and its second derivative along each horizontal curve is nonnegative. This gives (B1) for $\mathcal G_N$ when $\delta'>0$.

**Proposition K, lines 99–152 — HOLDS (PROVED).** The generator uses $b=-g\pi(U)$ and $k=-g\pi(Uv)+[v,b]-v/2$, where $\pi$ takes the traceless skew part. Take $U$ diagonal with two distinguished entries $-1$ and $v=is(E_{pp}-E_{p'p'})$, $s\ne0$. Write $E=2s^2/N$. In the formulas below $d\nu$ is the empirical law of **all** $N$ angles, $t_1=\int e^{i\phi}d\nu$, and $f_*=f(\pi)$. Functions of an angle stand for functions of the corresponding unitary. The exact formula, with $g$ reserved for the coupling, is

$$
\begin{split}
A f&=\int\left[\frac{f(\phi)-f_*+f'_*\sin\phi}{1+\cos\phi}
                       -\tfrac12 f(\phi)\right]d\nu(\phi)
                  +g\,\operatorname{Im}t_1\,f'_*,\\
\frac{\mathcal G_0\tau(v^* f(U)v h(U))}{E}
 &= (A f)h_*+f_*(A h)+2g f_* h_* .
\end{split}
$$

At $\phi=\pi$ the quotient takes the value $f''_*$. This follows by Taylor expansion. It applies to any further copies of $-1$ in the bulk too.

Here is a separate derivation. Conjugate the whole horizontal trace by $e^{tX/2}$. It now has fixed $v$ and unitary $W(t)=e^{tX/2}Ue^{tX/2}$. On a single trace we can sum over the full $\mathfrak u(N)$ basis for the horizontal part of $\mathcal G_0$. The added central direction cancels exactly the $N^{-2}$ correction in the first contraction of (3). In particular $\sum_X X_{pi}X_{ip}=-1/N$ for every $i$. Keep the traceless projection in the Wilson drift.

Put $u=-1$, $z_i=e^{i\phi_i}$, $R_i=(\zeta-z_i)^{-1}$, $r=(\zeta-u)^{-1}$. For $R=(\zeta-W)^{-1}$ use $R'=RW'R$ and $R''=RW''R+2RW'RW'R$ (here primes denote path derivatives). One has $W'_{pi}=(u+z_i)X_{pi}/2$ and $W''_{pp}=\sum_i(u+z_i)X_{pi}X_{ip}/2$. Thus the horizontal second derivative on this resolvent gives

$$
\sum_X R''_{pp}=-\frac{r^2}{2N}\sum_i (u+z_i)(\zeta+u)R_i .
$$

The term differentiating both resolvents once only sees pairs of indices in the two distinguished coordinates. Its factors there are constant except for $v_{ll}v_{mm}$ and the basis entries. Contraction leaves a multiple of $(v_{pp}+v_{p'p'})^2=0$. Include one half of the vertical damping on each leg. For each $z=z_i$ the resulting summand equals

$$
 -\tfrac12r^2(z-1)(\zeta-1)(\zeta-z)^{-1}-r/2
 =r^2(\zeta+z)(\zeta-z)^{-1}-\tfrac12(\zeta-z)^{-1}.
$$

The first term on the right is the compensated quotient in $A$ for $f(z)=(\zeta-z)^{-1}$, by substitution of $f'_*=-ir^2$. The angle at the distinguished block moves with speed $g\operatorname{Im}t_1$. On that block $-g\pi(Uv)=gv$ and $[v,b]=0$. These give the last drift terms in K1. Expansions at $|\zeta|>1$ and $|\zeta|<1$ cover all integer powers, on each leg separately. This proves the identity for Laurent polynomials. For symmetric bulks off $-1$, odd terms integrate to zero. The coefficient of the mixed evaluations is $1/(1+\cos\phi)-1/2=\tfrac12\tan^2(\phi/2)\ge0$. The two plane entries give $(2/N)(\Delta K-K)$, where $\Delta=\partial_1^2+\partial_2^2$. This recovers K2. Both obstructions below use determinant-one block matrices at every rank in their sequences.

**Exact check, lines 146 and 318–327 — HOLDS.** I recomputed all 243 cases with Gaussian rationals. At $g=7/3$ I took all ordered $(j,k)\in[-4,4]^2$. With $z_0=(3+4i)/5$ and $z_1=(5+12i)/13$, the three bulks were three copies of $(z_0,\bar z_0)$, four copies of $z_0$ with three of $z_1$, and six copies of $1$. Each gave **0 mismatches out of 81**. The second bulk tests a unitary matrix whose determinant differs from one. I added the determinant-one bulk $(z_0,z_0,z_0^{-2},1,1,1,1)$ with nonzero mean sine. It gave **0 out of 81**.

The independent code differentiates actual one- and two-dimensional matrix blocks. It uses the diagonal directions $iE_{ll}$ with divisor $N$ and both real skew directions $E_{lm}-E_{ml},\ i(E_{lm}+E_{ml})$ with divisor $2N$. It multiplies Taylor polynomials through order two for $Ue^{tX}$, its adjoint and $e^{-tX/2}(-iv)e^{tX/2}$. It adds the first derivative from $(b,k)$ before comparing with K1. It evaluates the lift by matrix multiplication. The runnable file and log are `/tmp/ym4d-lv2-1739.XNEzs2/kernel.rb` and `kernel.log` in that directory. Ruby's Integer, Rational, Complex and Matrix arithmetic supplied this check. The hand proof above supplies the general identity.

**Theorem O1, lines 154–166 — HOLDS (PROVED). The finite-rank equality in line 164 FAILS.** In every rank the rotations preserve $E$ and

$$
-\mathcal G_N E-(1-2g)E=g\,\tau\big(((I+U)v)^*((I+U)v)\big).
$$

Thus $Q=E$ even has a square certificate for $0\le g<1/2$. For a signed coupling the corresponding range is $|g|<1/2$. At $U=I$ the drift of $E$ already fails strict decrease if $g\le-1/2$.

For the obstruction let the bulk equal $I$. Two separate one-tangent traces contribute zero. Take the real part of the remaining Laurent kernel, absorbing imaginary-part coefficients into it. At the distinguished tangent, $Q/E=K(\pi,\pi)\ge0$. K1 gives exactly

$$
\mathcal G_0 Q/E=(2g-1)K(\pi,\pi)+(2/N)\Delta K(\pi,\pi).
$$

For $j=1,k=0,N=8$ the ratio of the derivative of the monomial to its value differs from $2g-1$ by $-1/4$. Line 164 drops this term. Divide by $E$ **before** the limit, since $E$ can vanish with rank. The derivatives of a fixed kernel are bounded. The limit cannot be $\le-\delta$ for any $g\ge1/2$, including equality. This proves O1 as stated and covers the exterior of (24) at $g=3/4$. The assertion concerns the one-link generator with its staple held fixed.

**Theorem O2, lines 168–188 — HOLDS (PROVED) for every form admitted in (6).** This includes any fixed polynomial in spectral moments as a coefficient and all ways of distributing the two tangent letters across traces. “No form of any kind” needs this quantifier. O2 makes no assertion for degrees growing with $N$, arbitrary functions of individual eigenvalues, or the exact dynamics at one fixed rank.

1. **Stationary bulk (CITED and checked against O0).** In row 1722, (P), take $\beta=g$, $u=g/2$ and $s=\operatorname{Im}t_1=0$. This is (O0), including the $m=1$ term $-gt_0/2$, $t_0=1$. One can also read the coefficients directly from (3). There are $m$ same-letter second derivatives of $U^m$. For an ordered pair at cyclic distance $a$ there are $m$ choices and the contraction splits into $-t_at_{m-a}$. The drift gives $-mg(t_{m+1}-t_{m-1}-(t_1-t_{-1})t_m)/2$. These are all terms. The stationary solution has $t_1=1-1/(2g)$ and density $\rho_g=(g/\pi)\cos(\theta/2)\sqrt{g^{-1}-\sin^2(\theta/2)}$ on the arc of reality in $[-\pi,\pi]$, zero elsewhere. In line 174, completing the square of the generating quadratic gives the discriminant $g^2(z+1)^2(z^2-2(1-2/g)z+1)/(4z^2)$. The branch with the square root equal to one at zero cancels the pole. The real boundary value of $1+2T$ is $2\pi\rho_g$. The root extends continuously to the circle, so there is no missing singular part. The negative moments follow by conjugation. Only stationarity of this particular symmetric state is used.
2. **Sign.** Write $a^2=1/g$ and $s=\sin(\theta/2)$. The law becomes $(2g/\pi)\sqrt{a^2-s^2}\,ds$. In $I=\int\tan^2(\theta/2)d\rho_g$, write $s^2/(1-s^2)=1/(1-s^2)-1$. The first integral without the prefactor is $\pi(1-\sqrt{1-a^2})$ by $s=a\sin t$ and then $y=\tan t$. The second is $\pi a^2/2$. Thus $2g-1-I=2\sqrt{g(g-1)}>0$ for $g>1$.
3. **Contradiction.** Take an even number of conjugate bulk quantiles. Their angles stay a fixed distance from $\pi$ for $g>1$. Their moments and their mean of $\tan^2(\theta/2)$ converge. The full spectrum, including the two marked coordinates, has the same limiting moments. Write $Q$ as a sum of one-trace tangent words with moment coefficients, plus the split terms. By Lemma A, differentiating a coefficient costs $o(1)E$ altogether. Its derivative is a fixed polynomial in finitely many moments, zero at the stationary limit. Split terms give zero. In K2 the tangent on the marked plane tests $K(\pi,\pi)\ge0$. The skew off-diagonal tangent $E_{ip}-E_{pi}$ tests $[K(\phi_i,\pi)+K(\pi,\phi_i)]/2\ge0$ at the **same** moments. Its one-tangent traces also vanish. The integral in K2 is therefore nonnegative. The diagonal coefficient tends to the positive number in step 2. The $2/N$ term vanishes since the kernel and its angular derivatives are bounded uniformly for this fixed polynomial. Hence $\liminf \mathcal G_0Q/E\ge0$. This contradicts the required uniform negative margin, even if the limiting diagonal value is zero.

**Endpoint in lines 188 and 211 — HOLDS AFTER CORRECTION (PROVED).** The same exclusion reaches $g=1$. This needs no convergence test for singular bulk quantiles. Suppose a fixed $Q$ works at 1 with margin $\delta>0$. The lift is affine in $g$. The $g$-derivative of $b$ has operator norm at most 2. The $g$-derivative of $k$ has normalized Hilbert–Schmidt norm at most $5|v|$, since the projection is contractive in this norm and the commutator costs at most $4|v|$. The product rule and trace Cauchy–Schwarz therefore give $|\partial_g\mathcal G_0 Q|\le C_Q E$ at every rank and unitary. For monomials of lengths $d_w$, one can use $C_Q=\sum_w |c_w|[2(d_w-2)+10]$. Positivity of the same $Q$ persists and the margin is at least $\delta/2$ at $1+\delta/[2(1+C_Q)]$. This violates O2, even for its weaker pointwise test. For moment-dependent forms, the part left undecided by these arguments is $1/2\le g<1$.

**Probability claim in line 186 — FAILS.** A specified block point, even its conjugacy class with two eigenvalues exactly $-1$, has Haar and Wilson probability zero. Equation (18) of row 1709 bounds the probability of a curvature *event* for a prescribed exterior-measurable pair of planes by $(1+e^{2\alpha Nk})^{-1}$. It gives no matching lower bound and assigns no probability to the test state. Also K2 is an instantaneous generator inequality at a sequence of test points. It supplies no pathwise exponential growth law for an isolated eigenvalue. The pointwise contradiction uses no probability estimate.

## The fixed-rank twins

**SU(2), lines 190–200 — HOLDS (PROVED) for the exact $\mathcal G_2$.** The metric $-2\operatorname{Tr}$ makes the unit quaternions a round sphere of radius 2. For $x=\operatorname{Re}\tau U$, $|\nabla x|^2=(1-x^2)/4$, $\Delta x=-3x/4$ and $\mathrm{Hess}\,x=-(x/4)\,\mathrm{metric}$. The action exponent is $\Phi=4gx$. Thus $2\,\mathrm{Hess}\,\Phi$ contributes $-2gxE$ to the lift and the remaining damping contributes $-E$. Horizontal rotations preserve $E$, so there is no cross variation between $w$ and $E$. Substitution gives

$$
\frac{\mathcal G_2(wE)}{E}=
 \tfrac14(1-x^2)w''+[g(1-x^2)-3x/4]w'-(1+2gx)w .
$$

For $w=e^{-8gx/3}$ the term linear in $x$ cancels and the exact result is $-[1+(8g^2/9)(1-x^2)]wE\le-wE$. The weight ranges between $e^{-8g/3}$ and $e^{8g/3}$. This is a smooth finite-rank weight. The polynomial and large-rank quantifiers in O2 differ.

**U(1), line 202 — HOLDS (PROVED).** Here $\Phi=g\cos\theta$ and the differential operator on the weight is $Aw=w''+\Phi'w'+2\Phi''w$. There is a direct periodic integral test. For any positive $C^2$ weight put $s=\log w$. Integrating twice by parts on the circle gives

$$
 \int e^{-\Phi}\frac{Aw}{w}\,d\theta
 =\int e^{-\Phi}\big[(s'+\Phi')^2+(\Phi')^2\big]d\theta>0
 \qquad(g>0).
$$

Thus $Aw$ cannot even be nonpositive everywhere. This also checks the sign of the author's Rayleigh test. At $g=0$, periodicity still rules out strict uniform decrease. The U(1) assertion in line 93 about a large-$N$ limit **FAILS** as an application of C1. U(1) has no rank parameter, and $|P|=1$ identically.

## The Polyakov loop and the radius

**Theorem C and Corollary C2, lines 72–91 — HOLDS (PROVED conditional on the certificate and the gradient estimate of 1709).** Here $R$ bounds all offsets in the certificate, including its square and translate identities. Take an integer certificate radius $R$, an integer side $M\ge2R+6$ and $N\ge N_0$ from (7). Equations (2) and (8) of 1709 give $\|\nabla P_tF\|_\infty\le\sqrt{b/a}\,e^{-\kappa t}\|\nabla F\|_\infty$, $\kappa=\delta/(4b)$. Differentiate the stationary second moment of $P_tF$ and integrate in time. At fixed $M,N$ the gradient bound and compactness give convergence to the mean. Thus

$$
 \operatorname{Var}_\mu F
 =2\int_0^\infty\mu|\nabla P_tF|^2\,dt
 \le\frac{b}{a\kappa}\|\nabla F\|_\infty^2 .
$$

Let $P$ wind once on a straight line. Its $M$ links are distinct. A derivative on one link is the real or imaginary part of $\tau(XV)$ for a unitary $V$. Trace Cauchy–Schwarz gives $|\tau(XV)|\le\sqrt{\tau(X^*X)}=1/N$ for a metric-unit $X$. Thus the squared gradient of each component is at most $M/N^2$. Multiplication of all links crossing one transverse slice by $e^{2\pi i/N}I$ preserves the action and Haar law. Each crossing plaquette contains opposite centre factors. The trace of $P$ acquires one factor, so its mean is exactly zero. Summing the two variance bounds gives

$$
 \mathbb E|\tau(P)|^2\le\frac{8b^2}{a\delta}\frac{M}{N^2}.
$$

It is the **second moment at fixed side** that goes to zero with rank. The root-mean-square loop is bounded by the square root of this expression. Finite-rank loops need not vanish. Specialization to $N=2$ requires $N_0\le2$.

Every integer side with a positive limiting upper second moment must be at most $2R+5$. Taking its supremum gives $R\ge(L_c-5)/2$, including the empty-set convention. An unbounded set of such sides would exclude every finite $R$. A value of $L_c$ on $[1,2]$, its proposed growth, and the quoted bulk transition as used here remain **GUESSED**. C2 alone gives no lower bound on polynomial degree. Row 1709 permits independently specified link offsets, so a long displacement need not use a long word.

## The strong-coupling certificate

**S1 and the 60-square certificate, lines 245–257 — HOLDS (PROVED). The claim about $D(q)$ in line 255 HOLDS AFTER CORRECTION.** Use 1709, Lemma 7, to write one deformed plaquette as $h\prod_{i=1}^4e^{tA_i}$ in path order. The $A_i$ are signed unitary conjugates of the four edge tangents. Write $T_p=D_v^2\operatorname{Re}\tau(h_p)$ and $|B|^2=\tau(B^*B)$. For $B_i=A_i^*h^*$, expansion of a single square gives

$$
 |B_i-A_j|^2=|A_i|^2+|A_j|^2-2\operatorname{Re}\tau(hA_iA_j).
$$

Sum with weight $1/2$ for $j=i$ and weight one for $i<j$. Each edge receives its norm once from the diagonal and three times from the six off-diagonal pairs. The cross terms are the negative of $T_p$, with coefficient one for $hA_i^2$ and two for $hA_iA_j$ in the correct order. Hence

$$
 S_p:=\tfrac12\sum_i|B_i-A_i|^2+\sum_{i<j}|B_i-A_j|^2
       =4\sum_i|A_i|^2-T_p .
$$

There are six plaquettes through each positive link and $\binom42=6$ positively based plaquettes at each site. The lift gives $\mathcal G_NE=-E+(4/\lambda)\sum_pT_p$ exactly. Consequently

$$
 -\mathcal G_0 E-(1-96/\lambda)E=(4/\lambda)\sum_p S_p.
$$

For the local identity take $q=e_0$. To group by plaquette, assign each contribution from $D_{e,v_e}D_v\operatorname{Re}\tau h_p$ to its plaquette base. For a positive link out of the origin the incident positive plaquette bases are either zero or one transverse step back. Moving each summand to that base introduces precisely a difference of one translate. Regroup $|A_i|^2=|v_{e_i}|^2$ by link base the same way. All offsets lie in $[-1,1]^4$. The two ellipticity differences are identically zero. Thus $a=b=1$, $\delta=1-96/\lambda>0$ for $\lambda>96$, form radius zero and certificate radius one. There are $4+6=10$ weighted squares per plaquette, or 60 per site.

As defined in 1709 (5), $D(e_0)=2(4\cdot 2^2)=32$. That expression bounds the absolute coefficient mass before cancellations. The actual remainder is $\mathcal R e_0=0$ because the horizontal rotations preserve each link norm and the fibre and Wilson terms have no explicit $N^{-2}$. One may use the sharper remainder bound zero and take $N_0=2$. Literal substitution of $D(e_0)$ in (7) gives $\max(2,\lceil\sqrt{64/\delta}\rceil)$.

I also expanded S1 in an independent exact word calculation. It reversed words under the star operation, used $A_i^*=-A_i$, cancelled adjacent $h,h^*$ including across the trace cut, and compared rational coefficients of cyclic words after taking real parts. The number of nonzero residual coefficients was **zero**. The script and log are `/tmp/ym4d-lv2-1739.XNEzs2/plaquette.py` and `plaquette.log` there. The square expansion above proves the identity for every unitary $h$ without an arithmetic oracle.

## Scope of the remaining claims

- **Lines 214–224 — HOLDS for the separation of the two dynamics (PROVED). The unrestricted design rule FAILS.** Row 1709, Lemma 6, supplies a lattice form that decreases at its two test fields using other links. O1 restricts a fixed single-trace kernel at the identity bulk. Moment weights can themselves supply a negative derivative there. For instance take $g=3/4$, $x=\operatorname{Re}t_1$ and $Q=(2+x)^2 E$. At the identity bulk with the marked plane, $U^2=I$, $b=0$, $x=1-4/N$ and $\mathcal L_0x=-x$. Thus $\mathcal G_0Q/Q=1/2-2x/(2+x)\to-1/6$. This uses only the tangent link and tests just that point. The lattice outlier construction proposed in lines 220–224 remains **GUESSED**.
- **Lines 226–243 — HOLDS AFTER CORRECTION (ARGUED design).** An $N$-dependent prefactor drops out of an $n$th root when rank is fixed first. To use (7) for a rank-uniform decay rate one must also control $\delta/b$ uniformly and make the side condition on the certificate radius fit the volumes in the conclusion. $D(q)/N^2<\delta/2$ alone gives neither. Rational Gram data, translation differences and exact comparison of cyclic words describe a finite certificate. They give no bound on the search degree. The proposed rounding still needs a correct rational witness. The reported search sizes and estimates of feasibility are design estimates.
- **Lines 259–362.** The abelian plaquette square identity survives, while the abelian lift loses the $-E$ term. Any inference from (C1) uses its rank cutoff. The printed sections on code record the author's diagnostics, including their five intertwining tests, moment checks and 135 SU(2) tests. The independent runs here target K1 and S1. The SU(2) verdict rests on its differential identity. The stationary bulk and its integral have analytic checks. No float or unchecked computation discharges a step. No Lean certificate was produced. The ladder changes are proposals. Row 1741 owns the improved strong-coupling certificate. The four-dimensional existence of a form on $[1,2]$ remains open.

## Reproducible exact checks

The checks ran serially under the machine numeric lock. The sandbox refused the requested lower scheduling priority. The scripts use exact arithmetic and small matrices.

<details>
<summary>Kernel at four spectra</summary>

```ruby
require 'matrix'
I = Complex(0,1)
G = 7/3r
POWERS = (-4..4).to_a

# Each triple stores the constant, linear and quadratic Taylor coefficients.
def mul(a,b)
  [a[0]*b[0], a[1]*b[0]+a[0]*b[1], a[2]*b[0]+a[1]*b[1]+a[0]*b[2]]
end

def contribution(zs, hs, x)
  u = Matrix.diagonal(*zs)
  v = Matrix.diagonal(*hs)  # -i times the skew tangent
  unit = Matrix.identity(zs.size)
  zero = 0*unit
  comm = v*x-x*v
  h = [v, comm/2r, (comm*x-x*comm)/8r]
  powers = {0 => [unit, zero, zero]}
  forward = [u, u*x, u*x*x/2r]
  back = forward.map { |m| m.transpose.map(&:conj) }
  1.upto(4) do |j|
    powers[j] = mul(powers[j-1],forward)
    powers[-j] = mul(powers[1-j],back)
  end
  factors = powers.transform_values { |p| mul(h,p) }
  POWERS.product(POWERS).to_h do |j,k|
    a,b = factors.values_at(j,k)
    # 2! / Tr(v^2) = 1 for the full tangent with entries +1,-1.
    [[j,k], (a[0]*b[2]+a[1]*b[1]+a[2]*b[0]).trace]
  end
end

def direct(z)
  n = z.size
  h = [0]*(n-2)+[1,-1]
  result = Hash.new(0)
  accumulate = lambda do |indices, x, norm|
    contribution(z.values_at(*indices),h.values_at(*indices),x).each do |jk,c|
      result[jk] += c/norm.to_r
    end
  end
  (n-2...n).each { |p| accumulate.call([p], Matrix[[I]], n) }
  (0...n).to_a.combination(2) do |p,q|
    next if h[p]==0 && h[q]==0
    accumulate.call([p,q], Matrix[[0,1],[-1,0]], 2*n)
    accumulate.call([p,q], Matrix[[0,I],[I,0]], 2*n)
  end
  # Direct first-order fields b=-g*pi(U), D_v b=-g*pi(Uv).
  angles = z.map(&:imag)
  meansin = angles.sum/n.to_r
  tangent_derivative = z.zip(h).map { |u,w| (u*I*w).imag }
  mean_derivative = tangent_derivative.sum/n.to_r
  result.keys.each do |j,k|
    result[[j,k]] += z.each_index.sum do |p|
      b = -G*I*(angles[p]-meansin)
      dh = -G*(tangent_derivative[p]-mean_derivative)-h[p]/2r
      z[p]**(j+k)*(2*h[p]*dh+h[p]**2*(j+k)*b)/2r
    end
  end
  result
end

def kernel(z,m)
  f = (-1r)**m
  df = I*m*f
  sum = z.sum do |u|
    jump = if u == -1
      -m*m*f
    else
      (u**m-f+df*u.imag)/(1+u.real)
    end
    jump-u**m/2r
  end
  (sum + G*z.sum(&:imag)*df)/z.size.to_r
end

a,b = Complex(3,4)/5r, Complex(5,12)/13r
[[a,a.conj]*3, [a]*4+[b]*3, [1r]*6, [a,a,a**(-2)]+[1r]*4].each do |bulk|
  z = bulk+[-1r,-1r]
  actual = direct(z)
  errors = POWERS.product(POWERS).count do |j,k|
    expected = kernel(z,j)*(-1r)**k+(-1r)**j*kernel(z,k)+2*G*(-1r)**(j+k)
    actual.fetch([j,k]) != expected
  end
  puts "N=#{z.size} cases=#{actual.size} failures=#{errors}"
  raise 'K1 mismatch' unless errors.zero?
end
```

</details>

<details>
<summary>Ordered plaquette identity</summary>

```python
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
from resource import RUSAGE_SELF, getrusage

h = 5
edges = range(1, 5)

def star(w):
    return (-1)**sum(abs(x) != h for x in w), tuple(-x if abs(x)==h else x for x in reversed(w))

def cyclic(w):
    # Only h and h* are inverse letters. Try all cyclic cuts after each cancellation.
    for k in range(len(w)):
        v = w[k:]+w[:k]
        if len(v)>=2 and abs(v[0])==h and v[0]==-v[1]:
            return cyclic(v[2:])
    return min((w[k:]+w[:k] for k in range(len(w))), default=())

def put(table,w,c):
    sign,adjoint = star(w)
    for key, weight in [(w,c), (adjoint,sign*c)]:
        table[cyclic(key)] += F(weight,2)

lhs, rhs = Counter(), Counter()
for i in edges:
    put(lhs, (h,i,i), 1)
    put(rhs, (i,i), -4)
for i,j in combinations(edges,2):
    put(lhs, (h,i,j), 2)

for i,j in combinations_with_replacement(edges,2):
    p = [(-1, (i,-h)), (-1, (j,))]
    weight = F(1,2) if i==j else F(1)
    for a,u in p:
        s,u_star = star(u)
        for b,v in p:
            put(rhs, u_star+v, -weight*a*s*b)
diff = {k: lhs[k]-rhs[k] for k in lhs.keys()|rhs.keys() if lhs[k]!=rhs[k]}
assert getrusage(RUSAGE_SELF).ru_maxrss < 1024**3
assert not diff, diff
print('S1: nonzero residual coefficients =', len(diff))
print('unordered axes per site =', len(list(combinations(edges,2))),
      'squares per plaquette =', len(list(combinations_with_replacement(edges,2))))
```

</details>

RESULT: O1, K1, O2 in the fixed trace-polynomial class, and both one-link twins HOLD. The obstructions include g=1/2 for constant coefficients and g=1 for all admitted forms. C/C2 HOLD conditionally. The 60-square certificate HOLDS with the corrected remainder bound. All 243 requested kernel cases and 81 additional SU cases matched exactly. The finite-rank equality in line 164, the probability claim in line 186 and the unrestricted design rule fail. Lattice LV2 remains open.
