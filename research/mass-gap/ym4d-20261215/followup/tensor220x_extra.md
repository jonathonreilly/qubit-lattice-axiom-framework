# A dimension obstruction for a common signed approximation

Working addendum to [the two-boundary test, §§1–2](tensor220x.md), 27 December 2026 UTC. Use the true $A=K^u$ or its PG217 table version. Let $d_a$ count centered eigenvalues of $A$ at least $a$, with multiplicities, $0<a\le1$. Require a single bounded operator $B$ of real rank $R$ at first error $1/4$ for **all** retained nonnegative unit column pairs, including in the finite table case. Scalars may vary without any continuity assumption. For an absolute $C_0$,
$$
       n\ge C_0/a^2 \quad\Longrightarrow\quad
       \log(1+d_a)\le \log(2R)+C_0 a^{-1}.                 \tag{9}
$$
In particular at fixed $a>0$ the log dimension in the random projection upper cannot generally be discarded. This concerns simultaneous approximation. The finite grid used for the one-mode lower in (1) does not justify (9).

**Proof.** Write $v$ for the positive unit Perron vector. Take $h$ on the real unit sphere in the $d_a$-dimensional centered spectral space. The empty case is immediate. With $h=h_+-h_-$, use the columns $v+h_+,v+h_-$, normalizing each separately. Their norms are at most two and each normalized Perron overlap is at least $1/2$, so $t\ge1$. The squared projection of their unit-column wedge onto the space $v\wedge\mathbf1_{[a,1]}(A)v^\perp$ is at least $1/16$. Indeed the unnormalized wedge, up to sign, is $(v+h_+)\wedge h$, whose inner product with $v\wedge h$ is $1+\langle v,h_+\rangle$. By positivity of the exterior square, $\det Q\ge a/16$. Therefore for labels encoded as signs,
$$
            E_{J_F} XY=4\det J_F+(E X)^2\ge a/256=:b .
$$
The marginals agree. Replacing $h$ with $-h$ exchanges columns, also after multiplication by $C$.

Use $k=\lceil64/b^2\rceil\le n$ replicas, summing out the others. The score $z=k^{-1}\sum_{i\le k}X_iY_i$ is at least $b/2$ except on an event of probability at most $1/16$ by Chebyshev. There is a real odd polynomial $p$ of degree below $\ell=\lceil 32\pi/b\rceil$, bounded by one on $[-1,1]$ and at least $3/4$ for $z\ge b/2$. Indeed convolve $\operatorname{sgn}(\cos t)$ with the Fejér kernel
$$
    \ell^{-1}\left|\sum_{j=0}^{\ell-1} e^{ijt}\right|^2
$$
against normalized circle measure. The kernel is nonnegative of mass one, and its mass at principal distance $\ge\delta$ from zero is at most $\pi/(\ell\delta)$ by $|\sin(t/2)|\ge |t|/\pi$. For $\cos t\ge b/2$ a sign change requires displacement at least $b/2$. The convolution is even and changes sign after a half turn, hence is an odd polynomial in $\cos t$ by the cosine recurrence. In particular $E p(z)>1/2$.

For each odd subset $S\subset\{1,\ldots,k\}$ with $|S|<\ell$ write $w_S(y)=\prod_{i\in S}y_i$ on the full $n$-bit alphabet. The polynomial $p(z)$ is a linear combination of $w_S(x)w_S(y)$ with coefficient absolute sum $L\le C 3^\ell$. Indeed the cosine coefficients of the bounded convolution have magnitude at most two. The recurrence $T_{j+1}=2zT_j-T_{j-1}$ bounds the absolute coefficient sum of $T_j$ by $3^j$. Substituting the score and using $x_i^2=y_i^2=1$ cannot increase this sum.

One fixed list of $N\le C(k+1)L^2+1$ such characters suffices to approximate the polynomial uniformly on the alphabet within $1/16$. Sample independently with probabilities proportional to the absolute coefficients and average their signed values multiplied by $L$. The error probability for one input is at most $2\exp[-N/(512L^2)]$ by the bounded-variable moment estimate. A union bound over the $2^k$ coordinatewise product words proves existence. Fix that list before choosing $h$. The maps over this list
$$
                  h\longmapsto B(FC)^{\otimes n} w_S
$$
are continuous, odd and valued in the fixed range of $B$. If $RN<d_a$, the Borsuk–Ulam theorem gives a common zero by stacking their real coordinates and padding to dimension $d_a-1$. Use the odd-map form in Michael Taylor, [Borsuk’s Theorem, Corollary 1.3, p. 1](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2021/11/borsuk.pdf#page=1). For a sphere of dimension zero the strict dimension inequality is already impossible. This topological theorem is an imported input.

At that zero every fitted matrix, regardless of scalar, annihilates all the listed column characters. The fitted sum of the uniform approximation vanishes. Its true expectation is above $1/2-1/16$, yet it is bounded by $17/16$ and the first error is at most $1/4$, a contradiction. Thus $d_a\le RN$. Since $\log N=O(\ell+\log k)=O(1/a)$, this proves (9).

A uniform $N$-state refresh at ratio $a$ has $d_a=N-1$. Fitting separately for each pair would always cost rank at most $2^n$, independent of $N$, and fails this conclusion for large $N$. No continuity of a choice of separate fits follows from their individual existence. For actual Wilson, take $a=e^{-Eu/m}$ to read the surviving dimension at physical energy $E$. At growing $u/m$ the additive cost in (9) grows too. This obstruction gives no upper on that dimension or physical gap.
