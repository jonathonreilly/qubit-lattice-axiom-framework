# Two positive boundaries and one signed approximation

27 December 2026 UTC. Working arguments on the ordinary isotropic four-dimensional Wilson SU(2) transfer of [PG217](gram217.md), with probability Haar, face cost $\beta(1-\operatorname{Tr}U_p/2)$, both spatial half weights and the physical gauge projection. The coefficient in the linear term of (3) below is the problem. No calibration or gap is assumed. Logs are natural.

## 1. A test with no lower bound on the mass of a slow state

Use the finite positive symmetric table $M$ in PG217 (3) with precision exponent one. Put $D=\dim M$, $A=(M/\|M\|)^u$, $u\ge1$, and write $\lambda$ for the second eigenvalue of $A$ (zero if absent). PG217 (5)–(6) give the following comparisons with the genuine gauge-invariant positive transfer $K$ divided by its Perron root, $V=s^3$,
$$
  |\lambda-\|K^u|_{\Omega^\perp}\||\le e^{-V},\qquad
  |\operatorname{Tr} A^j-\operatorname{Tr} K^{uj}|\le e^{-V}
                  \quad(j=1,2,\ldots).
$$
Use these as working inputs. The following matrix inequalities work on $K^u$ itself if all nonnegative unit vectors of the real row Haar space are allowed.

Take two columns $F=(f_0,f_1)$ from the nonnegative unit sphere. In dimension $D$ it suffices to use all nonzero nonnegative integer vectors of length at most $64\sqrt D$, normalized separately. Rounding $64\sqrt D f$ down in each coordinate and normalizing gives a $1/32$ net. Every integer list has coordinate sum at most $64D$, so a unary description with separators takes at most $65D$ bits. Form
$$
 Q=F^* A F,\qquad t=\sum_{ij}Q_{ij},\qquad
 C=\tfrac14\begin{pmatrix}3&1\\1&3\end{pmatrix},\qquad
 J_F=CQC/t .
$$
Keep $t\ge1/2$. These are positive endpoint weights on an **open** Wilson interval. The table uses the spectral normalization, without the unknown vacuum vector in the choice of tests. The two binary labels are independently flipped with probability $1/4$ after sampling the pair. The floor prevents conditioning on a pair of small high-energy amplitudes alone.

For $n$ independent copies ask for **one** real rank-$R$ operator $B$ on the $n$-fold space such that for each retained pair a scalar multiple of
$$
       ((FC)^{\otimes n})^* B (FC)^{\otimes n}
$$
approximates $J_F^{\otimes n}$ with entrywise first-norm error at most $\epsilon<1$. The scalar is allowed to depend on the test. Thus the total mass of the fitted table can be normalized separately. A bound for the open kernel at a fixed absolute tolerance before this normalization would not generally suffice.

For every such fit,
$$
        c n \lambda^2\le \log\frac{R(1+\epsilon)}{(1-\epsilon)^2}.       \tag{1}
$$
Conversely if $n\lambda^2\le c_0$ with $c_0>0$ a sufficiently small absolute constant, the same rank-one fit works for all the tests at error $1/4$.

**Lower.** Write $v$ for the unit positive top vector. Choose the sign of a real unit second eigenvector $w$ so $\|w_+\|^2\ge1/2$. At $F=(v,w_+/\|w_+\|)$ one has $t\ge1$ and
$$
  \det Q=\langle f_1,(A-vv^*) f_1\rangle\ge\lambda/2 .
$$
The case $\lambda=0$ needs no lower. The second exterior power acts by $x\wedge y\mapsto Ax\wedge Ay$ with norm $\lambda$, by the orthonormal basis of eigenvector pairs. Its quadratic form at $f_0\wedge f_1$ equals $\det Q$. The net perturbation changes this exterior vector of norm at most one by at most $1/16$, hence the determinant by at most $\lambda/8$, **relative to the second level**. The sum $t$ changes by at most $1/4$ by the quadratic form at $f_0+f_1$. Thus a retained pair has $\det J_F=\det Q/(4t^2)\ge3\lambda/512$, since $t\le4$.

The entrywise square root $L$ of that probability matrix has squared Hilbert–Schmidt norm one, and $\det L\ge2\det J_F$ by rationalizing the difference, using $\sqrt{J_{00}J_{11}}+\sqrt{J_{01}J_{10}}\le1/2$. Therefore $1-\|L\|^2\ge4(\det J_F)^2$. Apply [AH216 (3)](adhesion216.md) to the projected signed matrix. Indeed normalized absolute row masses and a maximum determinant basis of normalized rows dominate its absolute entries by $R(1+\epsilon)$ times a product probability. Summing the geometric mean with the target bounds $1-\epsilon$ by $\sqrt{R(1+\epsilon)}\|L\|^n$. This proves (1). Only the lower permits a different approximant for each pair.

**Upper near the vacuum.** For any self-adjoint replacement $A'$ at operator distance $d\le1/128$ from $A$, each entry of $C F^* A' F C$ changes by at most $d$ since the mixed columns have norm at most one. The original entries are at least $t/16\ge1/32$. After dividing by their own sums the resulting two probability matrices differ in first norm by at most $16d$ and the original probabilities are at least $1/16$. Thus the first distance of their $n$th powers is at most
$$
                  \sqrt{\exp(4096 n d^2)-1}.                       \tag{2}
$$
Use Cauchy against the original probability and multiply the second moments of the likelihoods. Take $A'=vv^*$, $B=(vv^*)^{\otimes n}$. The allowed scalar matters here. Even a small single-copy mass discrepancy can grow exponentially.

For $L_s=s/m\to\infty$ at each sufficiently large fixed inverse spacing $m$, take $u\sim C_*m\log L_s$, $n=\lceil L_s^\gamma\rceil$, $\gamma>0$. Polynomial rank and even $1-\epsilon\ge L_s^{-O(1)}$ imply a full finite-torus physical lower edge $\gamma/(2C_*)$ in the iterated lower limit by (1) and PG217. Indeed $\|K|_{\Omega^\perp}\|^u\le L_s^{-\gamma/2+o(1)}$. This controls every normalized centered vector after any earlier wait. Conversely a strictly larger uniform lower edge gives the rank-one fit eventually. No hypothesis on the number of modes is needed. Transmission to an identified continuum uses the separate totality, pairing, vacuum and continuity premises in [NZ218 §5](neutral218.md).

## 2. An actual upper at the same lag

With $p$ as in [SH170i (1)](heat170i.md), $s\ge4$ even, $\beta>0$, and every $u,n\ge1$, a single fit at $\epsilon=1/4$ exists with
$$
    \log R\le C n + C\log(1+\beta)s^{3-p}
                  + C(1+s/u)\log(2n),\qquad 0.2151298712<p<0.2151298713 .
                                                                    \tag{3}
$$
This also holds on the actual continuous $K^u$ for all positive boundary pairs. The power uses the even cube bound at the end of SH170i, including its unverified inputs. The construction charges a spectral dimension only **once** for all replicas, at the cost of a term linear in their number.

Indeed, cut $A$ to eigenvalues $\ge\theta=1/(4096\sqrt n)$ to get $A'$ of rank $d$. By (2) the normalized products change by less than $1/16$. No entrywise order of the truncated kernel is presumed. For $j=2\lceil s/(2u)\rceil$, spectral counting gives
$$
       \log d\le j\log(1/\theta)+\log\operatorname{Tr}A^j .
$$
Use PG217 and the even-period cube estimate $\log\operatorname{Tr}K^{uj}\le C\log(1+\beta)V\min(s,uj)^{-p}$. This step at a later period estimates the dimension needed at the original lag.

To compress the $d^n$ space choose a map $S$ to $r\le C\xi^{-2} n d\log(2n)$ real coordinates such that
$$
         |\langle Sx,Sy\rangle-\langle x,y\rangle|\le\xi
$$
for every pair of pure products with factors of norm at most one. Here $0<\xi<1$. For completeness take independent centered Gaussian entries of variance $1/r$. For a fixed nonzero vector its squared length ratio is $\chi_r^2/r$. Applying Markov to its moment generating function $(1-2t)^{-r/2}$ gives two-sided error probability at most $2e^{-r a^2/8}$ at relative error $0<a<1$. Apply this with $a=\xi/2$ to sums and differences of products from a $1/(8n)$ net on each unit sphere, of size $(1+16n)^d$ by disjoint balls. Polarization and a union bound give absolute error $\xi/2$ on the product net for a suitable $r$. If the supremum over unit factors is $H$, telescoping in the $2n$ factors costs at most $H/4$, proving the assertion. If the proposed dimension exceeds $d^n$ use the identity.

Write $A'=W^* W$ into the retained $d$ coordinates. Set
$$
       B=(W^{\otimes n})^* S^* S W^{\otimes n},\qquad
                        \xi=16^{-n}/16 .
$$
Its projected entries have absolute errors $\le\xi$ before mass normalization, since all $WFC$ columns are contractions in norm. The sum $t'$ of the two-by-two truncated table is at least $1/4$. Using scalar $(t')^{-n}$ costs at most $4^n\xi/(t')^n\le1/16$ in first norm. This proves (3). Signed entries are permitted even though $B$ is positive semidefinite. The embedding by itself does not give efficient construction of $B$, $S$ or all the tests. PG217 gives $\log D=O(V\log(2+\beta))$. Enumeration can cost $\exp(O(D))$ pairs, and a literal Gaussian sketch can take $r d^n$ real coefficients. The existence bound is in exact arithmetic.

For the logarithmic lag and $n\gg s^{3-p}$ polynomial, (3) gives $O(n)$, while (1) needs the logarithm on its right at most $O(\log L_s)$ for the stated rate. A hidden bit forces the linear term in general. The rank upper in (3) concerns the indicated contractions, not a first-norm fit to a full stationary row.

## 3. What the full stationary tensor costs

Let $P$ be the genuine stationary transition, $\mu$ its invariant probability, $J_u(dx,dy)=\mu(dx)P^u(x,dy)$ and $I_u=I(X_0;X_u)$. Here use ordinary first-norm approximation of the density of $J_u^{\otimes n}$ against the product marginals by a sum of $R$ integrable separated terms. At error $1/4$, every signed fit obeys
$$
       I_u\le \frac{2\log(16R)+C(1+\beta V)}{n}.                    \tag{4}
$$
Conversely $J_{2u}^{\otimes n}$ has a nonnegative probability fit at error $1/4$ with
$$
                 \log R\le C[1+n(2I_u-I_{2u})].                    \tag{5}
$$
Both statements use the **full** stationary row before displaying any local marks. The resulting upper survives independent channels at the two ends, including the private signs of [219p §1](sources219p.md). The lower for the full row does not follow from approximating one chosen mark.

**Likelihood lower.** The one-step unnormalized kernel lies between $a=e^{-12\beta V}$ and one. The Perron root is at least $a$, and the positive unit Perron function has pointwise ratio at most $1/a$, hence minimum at least $a$. Thus $P^u(x,y)\le a^{-3}$ against $\mu$, by composition. For $i=\log P^u(X_0,X_u)$, $E e^{-i}=1$ and $E i=I_u$. Consequently $E i^2\le C(1+36\beta V) I_u$, by the scalar inequality $z^2\le C(1+z_+)(z-1+e^{-z})$.

For the $n$-copy density let $E$ be the event of log likelihood at least $b=\log(16R)$. Each second-end section has first marginal probability at most $e^{-b}$. Delete rows of fitted absolute mass greater than two against the unit row mass, losing at most $1/4$ of the true probability. On the rest a determinant-maximizing basis of the fitted row space in its $L^1$ unit ball dominates the fitted rows by twice the sum of the $R$ absolute basis vectors, by replacing one basis vector at a time. Integrating the sections bounds the retained fitted mass on $E$ by $2Re^{-b}$. Thus $\Pr(E)\le5/8$. The likelihood is the sum of $n$ independent copies of $i$. If $nI_u>2b$, Chebyshev on the complement gives $3/8\le C(1+\beta V)/(n I_u)$. This proves (4).

**Midpoint upper.** For $Z$ the middle row and $X,Y$ the two ends, conditional independence and reversibility give $I(Z;X,Y)=2I_u-I_{2u}$. Use $n$ independent triples. Relative to the true law of the output block of pairs, let $l_z$ be its conditional density given the midpoint block $z$. For $N$ independent midpoint blocks average their full conditional probabilities, each of which is a product across the two ends. The expected first error is at most
$$
           2\Pr\{\log l_Z>T\}+\sqrt{e^T/N}.
$$
Split at $l_z=e^T$ in the error analysis only. For the retained part integrate the square root of the sample variance using $E l_z=1$ pointwise. The other part costs its mass twice. Under the joint law $E(\log l_Z)_-\le1/e$ by integrating $-x\log x$ on $x\le1$ against the independent law. Thus $T=32[1+n(2I_u-I_{2u})]$, $N=\lceil256e^T\rceil$ suffice. This proves (5) by averaging, with $nN$ actual midpoint draws in the construction and the exact conditional distributions still required. Compare Paul Cuff, [Soft Covering with High Probability, (8)–(17)](https://arxiv.org/pdf/1605.06396#page=3), on the likelihood split for Wyner's construction.

There is also a direct conversion for **any** $n$. Suppose the shorter signed fit has error $\epsilon<1$. Write $p_z$ for the genuine conditional row density from a midpoint block and $m_z$ for the fitted row. Put
$$
 q_z=\min\{p_z,|m_z|/\max(1,\|m_z\|_1)\}.
$$
Then $E\int q_z\ge1-\epsilon$. Indeed taking absolute values cannot increase the error, and for mass above one normalization costs at most the original first error, after which the missing mass is half the first distance. The same basis argument gives $q_z\le R\nu$ for a fixed probability density $\nu$. The true longer density $E p_z\otimes p_z$ dominates $E q_z\otimes q_z$ of mass at least $(1-\epsilon)^2$. An average of $N$ independent copies of $q_z\otimes q_z$ therefore has expected first error at most
$$
                    2\epsilon-\epsilon^2+ R/\sqrt N .              \tag{6}
$$
For the last term the square of the sampled density is bounded by $R^2(\nu\otimes\nu)(q_z\otimes q_z)$. Integrate the square root of its expectation by Cauchy. This gives one nonnegative Gram fit, possibly of mass below one. At $\epsilon=1/4$ and $N=256R^2$ its error is at most $1/2$ for some realization. The simultaneous clipping of the entire block matters. Replacing the true intermediate row by a list of local outputs would lose the conditional independence.

In particular for $1\le G\le V$, $n\ge V/G$, an $O(nG)$ signed logarithmic rank at error $1/4$ forces $I_u=O_\beta(G)$ and gives the same order even for nonnegative rank at $2u$. The reverse uses just $I_u=O_\beta(G)$ in (5) with that time loss. Under SH170i and [SA219p (7)](skew219p.md), (5) gives an actual upper $C[1+n V\log(1+\beta)\min(s,u)^{-p}]$ for even $s$, $u\ge2$. At the desired logarithmic lag this saves only a power of a logarithm. Conversely [HD210b §2](density210b.md) gives $I_u\ge c(s/r)^3e^{-Cu/r}$ with $r=\lfloor\beta^{1/6}\rfloor$ at large $\beta$, $s\ge10r$. Thus no such $G\le s^{\delta+o(1)}$, $\delta<3$, works uniformly for $u\sim C_*m\log(s/m)$ on the separate fast running $m=o(r)$, taking space first. This lower permits the intended $\beta\asymp\log m$.

## 4. At fixed physical separation the logarithmic rank of one stationary pair is extensive

Take $\beta\ge1$ and **any fixed** integer $b\ge1$. On the true stationary rows at gap $b$, use the elementary spatial square in directions 1 and 2 and the mark of [RT218 §3](tensor218.md)
$$
 f=\prod_{a=1}^3\frac{(I-U_{e_a})^2}{4}\,\frac12\operatorname{Tr}U_{\square}.
$$
Its absolute value is at most one. Draw one private sign at every site at each end with conditional mean the corresponding translate of $f$, independently given the rows. Denote the pair of displays by $X,Y$. At fixed error $0\le\epsilon<1$, **every** signed first-norm fit to $n$ independent pairs has
$$
            \log R\ge c_{\beta,b}\, nV-O_\epsilon(1)
               \qquad(s\text{ sufficiently large},\ n\ge1).          \tag{7}
$$
This holds also before drawing the signs, since those endpoint channels contract first norm and preserve the rank upper. For the displays $R\le 2^{nV}$ exactly.

Indeed by RT218 (5) the unrandomized mean overlap exceeds some $a=a(\beta,b)>0$ with probability tending to one. Given the rows the sign score $V^{-1}\langle X,Y\rangle$ has that conditional mean and variance at most $1/V$. Thus it is at least $a/2$ with probability $1-o(1)$. For the full block, the probability that more than an $a/8$ fraction of replicas fail tends to zero by Markov on the fraction, uniformly in $n$. Else the concatenated score divided by $nV$ is at least $a/4$.

On the first marginal alone [RG219 (1)](gradient219.md) with normal 3 gives $\log E\exp(\sum_i t_i X_i)\le C\sum_i t_i^2$. One factor $I-U_{e_3}$ acts on the tangential square. All remaining differences move to the coefficients by translation and have bounded second-norm operator cost. The independent signs add at most $\sum_i t_i^2/2$ by the conditional second derivative bound. This uses the torus inequality first and then stationary time. For each **fixed** concatenated second display, the probability of that score on the first side alone is at most $\exp(-c a^2 nV)$ by independence across replicas and optimization of the exponential moment.

Delete fitted rows of first norm greater than $8/(1-\epsilon)$ times their true mass. The deleted true probability is at most $(1-\epsilon)/4$, since the total fitted norm is at most two. On the retained score event the fitted signed mass is therefore at least $(1-\epsilon)/2$ eventually. As in (4), expansion in a determinant basis bounds it above by $8 R\exp(-c a^2 nV)/(1-\epsilon)$, proving (7).

This excludes a subextensive stationary log rank per copy even at $b=\lceil mT\rceil$ for every fixed physical $T>0$ in the order $s\to\infty$ first, separately at each sufficiently large $m$. The constant may collapse as $m$ grows. Unlike [AH216 §3](adhesion216.md) the separation need not be a single bond. Neither RT218 (5) nor (7) gives a uniform estimate at $b\sim C_*m\log(s/m)$. The complete stationary display and the normalized two-boundary projections in §1 are different tests.

### Quantitative variant for growing separation

There is a different test with explicit dependence on $b$ and $\beta$. Take $r,s$ and the $M\ge c(s/r)^3$ disjoint boxes of HD210b (2) at sufficiently large $\beta$. At both ends draw private signs with the same list of means $f_i$ from that estimate. For **every** $b\ge1$ and $n\ge C e^{Cb/r}$ a signed approximation of the repeated sign law at error $1/4$ must have
$$
                   \log(16R)\ge c n(s/r)^3 e^{-Cb/r}.             \tag{8}
$$
The constants are absolute on the HD210b inputs. There are only $2nM$ displayed bits. The conditional means below can require full probability tables.

Use the same fixed order on both sides. Put $d_i(x)=x_i-E[X_i\mid X_{<i}=x_{<i}]$, with the predictor chosen in $[-1,1]$ also on null histories. Score a pair by $M^{-1}\sum_i d_i(X)d_i(Y)$. Given the two rows their private signs are independent. Each residual has conditional mean $D_i$ of HD210b §2 on its row, so the mean score is at least $a=c e^{-Cb/r}$ by the spectral projection estimate there. In detail $\|D_i\|^2\le v_i=\langle D_i,f_i\rangle$, $v_i\ge c_0$, and the projection of $f_i$ below $1-K/r$ in the spectrum of $P$ has squared norm at most $C/K$. For large fixed $K$ the projection of $D_i$ **above or at** this threshold therefore has norm at least $v_i/2$, giving the claimed return by positivity.

The score is bounded by four in modulus. With $n\ge 1024/a^2$ independent pairs its average exceeds or equals $a/2$ with probability at least $15/16$ by Chebyshev. For a deterministic second list each first residual is a martingale difference of conditional range at most two, multiplied by a known number of magnitude at most two. The exponential moment of the unnormalized sum is at most $\exp(2nM t^2)$ at parameter $t$ by iterating the conditional bounded-variable estimate. The corresponding section probability is at most $e^{-n M a^2/32}$. Delete rows of fitted first norm above eight times marginal mass as in (7). The retained signed sum exceeds $1/2$ and is at most $8R e^{-n M a^2/32}$. This gives (8). It is an obstruction on a specific compressed display, without assuming the display can recover either full row. Treating $M$ as additional independent field draws would drop the essential condition on $n$. At logarithmic running (8) still permits the desired physical rate.

## 5. What discriminates

* A tensor product of any number of independent two-state sites of physical energy $E>0$ has $\lambda=e^{-Eu/m}$. The common rank-one fit works for $\gamma<2C_*E$ even if the full heat at this time diverges. For instance at $V$ fair sites and $C_*E<3$, its logarithm is $V\log(1+e^{-Eu/m})$. If a separate bit has stationary mass $p_s\downarrow0$ and energy $o(1/\log L_s)$, its eigenvalue at $u$ tends to one. Its full stationary $n$-fold pair can be replaced by the all-common-state atom within first error $4np_s$. Yet (1) costs order $n$ in log rank at any fixed error below one, even for $p_s$ smaller than every inverse power. These are transfer controls. They do not assert arbitrary masses are possible for Wilson at a given cutoff.
* One Gaussian oscillator at frequency $2\pi/L_s$ has first nonconstant ratio $e^{-2\pi u/(mL_s)}$ by the linear coordinate and the Gaussian Hermite decomposition. Even the linear eigenvector suffices for the lower using positive and negative parts. This gives the same obstruction in the massless control. Sharing the same two binary labels across repetitions leaves rank at most two and cannot replace independent products.
* The floor on $t$ cannot simply be removed from the converse. On a uniform $N$-state refresh with second ratio $\rho$ at time $u$, choose two different coordinate vectors as boundaries. The diagonal entries are $\rho+(1-\rho)/N$ and the off-diagonal entries $(1-\rho)/N$. At $\rho\to0$, $N\rho\to\infty$ the normalized labels remain strongly correlated even after the flips. The unnormalized total tends to zero.

**Decision.** For the full edge seek a sublinear improvement of the $Cn$ term in (3) together with control of the surviving dimension. In particular retain the signed determinant on the two selected open intervals before bounding either pairing. A uniform $O(\log L_s)$ right side of (1) at the indicated powers would suffice. For the local limit alone, (4)–(6) leave the early subcubic information and separate late escape in SA219p open. Neither route establishes a matched construction. [Exact controls](tensor220x.py).

## 6. Sources and limits of transfer

Revisited the primary [OpenAI manuscripts at d8a83e95](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints) through the pinned [reading record](reading-openai.md).

* Euclidean build/intro.tex 12–118 charges a shared index by normalized mean width and distinguishes a copy on a segment from a new independent edge. Here the common signed operator survives all the two-column restrictions. The merged display has only two choices when the same label is used on every repetition. Arithmetic build/main.tex 432–520 estimates a surviving minor after restricting a relative squared error to one identity block. Lines 2013–2064 require positive slack for the modular correction prices, and 6991–7084 treat unit subgroup tensors. The second exterior power in §1 prices a real minor **relative to the actual second eigenvalue**. No divisibility hypothesis, disjoint identity blocks or unweighted abelian code is inferred.
* Adelic build/main.tex 368–459, Theorem A.1(3), takes the Euclidean and maximum norms and the common height over all places. Simultaneous build/main.tex 683–780 needs compatible restrictions through a tower and the local degree weights. The uniform real sketch in §2 uses a single map on one net followed by multilinearity. Unrelated per-input sketches would not give this map. No number-field height for the Wilson table or arithmetic conclusion is used.
* Dedekind zeta build/main.tex 124–159 distinguishes the proposed methods, 444–512 keeps a digit free when disclosing one difference, 2170–2220 separates placed restrictions from arithmetic integrality, and 5813–5876 fixes the sensors and subtracts dummy pressures before the common limiting procedure. In §4 the private signs leave the first law available for testing **each fixed** second display. Conditioning on the actual partner before applying the moment bound would instead erase the estimate. In §1 the same noise on every test gives a strictly positive denominator in (2).
* The pure-tensor embedding is an elementary Gaussian version of the Johnson–Lindenstrauss argument. Compare Holger Rauhut, Reinhold Schneider and Željka Stojanac, [the tensor restricted isometry discussion, p. 20](https://www.mathc.rwth-aachen.de/~rauhut/files/tensor-completion.pdf#page=20). Its proof and dimension accounting are given in §2. Searches on main and open PRs for signed rank or mutual information with Wilson and targeted external searches on soft covering, approximate rank and tensor embeddings were partial. The returned material supplied no physical rate used here. The OpenAI readings were from the original repository. No separate mirror comparison, arithmetic verification or independent review was performed.
