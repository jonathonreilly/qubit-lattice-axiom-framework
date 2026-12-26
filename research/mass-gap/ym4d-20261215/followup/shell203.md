# SF203. A sharper path count by smooth frequency blocks

26 December 2026 UTC. Use [PH203 §§1–2](paths203.md) throughout, including the ordinary Wilson and limit conventions. References to §§1–2 and (1)–(4) below are to PH203. Under §1 and logarithmic running, (3) also holds for
$$
                        r=o(\log m).
$$
This improvement uses first norms of convolution kernels in place of counting all matrix entries. The supports are still disjoint in geometric links. We give the estimates since applying a sharp spectral projection with a uniform first-norm bound would leave a gap.

**One compact frequency interval.** Index the $SU(2)$ representations by $n=\ell+1$. Fix a real smooth even function $\chi$ equal to one on $[-1,1]$ and zero outside $(-2,2)$. Use a low multiplier $\chi(n/K)$ and high multipliers
$$
             \psi(n/K)=\chi(n/(2K))-\chi(n/K)
$$
at successive doubling values of $K\ge1$. The low multiplier at the initial $K$ plus all the high ones sum to one. The high multiplier requires $K<n<4K$.

For an even smooth $b$ supported in $[-4,4]$ the central convolution kernel of the multiplier $b(n/K)$ has first norm at most $C\|b\|_{C^3}$ uniformly for $K\ge1$. Indeed in the class angle $0\le\theta\le\pi$ this kernel is
$$
                 \frac{\sum_{n\ge1} n b(n/K)\sin(n\theta)}{\sin\theta}
$$
by the symmetric-power character formula (sum the diagonal weights). Haar has angle density $2\sin^2\theta/\pi$ by the unit three-sphere. Extend the sequence $n b(n/K)$ oddly through zero. Its sum of absolute values is $O(K^2\|b\|_{C^3})$ and that of its third differences is $O(K^{-1}\|b\|_{C^3})$ by integrating the third derivative over unit increments. Multiplying the exponential sum by $(1-e^{i\theta})^3$ therefore bounds the numerator by
$C\|b\|_{C^3}K^2(1+K\theta)^{-3}$. Integrate against $\sin\theta\,d\theta$ to obtain the assertion.

For $\tau\ge0$ set $M_n(\tau)=\sinh(n\tau)/(n\sinh\tau)$, with value one at zero. For dyadic $K=1,2,4,\ldots$, the convolution kernel of the high multiplier $\psi(n/K)/M_n(\tau)$ has first norm at most
$$
                         C e^{-c K\tau}.                            \tag{6}
$$
For $K=1$ only $n=2,3$ occur and the claim is immediate. Otherwise write $u=K\tau$ and on $1\le x\le4$ use the multiplier
$\psi(x)(\sinh\tau/\tau)\,ux/\sinh(ux)$, extended evenly and by zero near the origin. For $u\le1$ its first three derivatives and value are bounded uniformly by smoothness. For $u\ge1$ they are bounded by $C(1+u)^4 e^{-u+\tau}$ by differentiating $2ux e^{-ux}/(1-e^{-2ux})$. Since $\tau\le u/2$ this proves (6), reducing $c$.

**Conditional first-norm estimate.** At fixed exterior make precisely the triangular substitution of §1 at the imaginary parameter. Keep the original products $Y$ as integration variables in the following sense. Push the changed complex weight on the original links forward by their **undeformed** product map and divide by the original partition. Its density $q_Z$ has first norm at most $\exp(C_0\beta\sum_i \tau_i^2/p_i)$ by (2), for $0\le\tau_i/p_i\le1$. Indeed under product Haar that map has product Haar image by link disjointness. Entire continuation of the matrix integral in §1 gives
$$
 \int\pi_\ell(Y) q_Z(Y)\,dY
       =\left(\bigotimes_i\operatorname{Sym}^{\ell_i}(e^{\tau_i Z_i})\right)
                            \int\pi_\ell(Y) q(Y)\,dY .
$$
The sign is positive here because the product shift at the imaginary parameter has been moved to the other side of the equality. Average over independent Haar conjugates $Z_i$ of the fixed axis matrix. By irreducibility and trace the resulting density $q_\tau$ has the same first-norm bound and its matrices are those of $q$ multiplied by $\prod_i M_{\ell_i+1}(\tau_i)$. The scalar follows by summing the weights $\ell_i,\ell_i-2,\ldots,-\ell_i$.

For path $i$ take initial scale $K_{i,0}$ the smallest dyadic integer at least $\max(1,\sqrt{\beta/p_i})$. Let $P_\sigma$ be any tensor product of one low or one high multiplier for each path, and define its cost only on the high factors,
$$
 E_\sigma=\sum_{i\ {\rm high}} p_i\min(K_i^2/\beta,K_i),
 \qquad K_i=2^{j_i}K_{i,0},\quad j_i\ge0 .
$$
Apply $P_\sigma$ to $q_\tau$ dividing each high multiplier by $M_n(\tau_i)$, with $\tau_i=\epsilon p_i\min(K_i/\beta,1)$ on high factors and zero otherwise. This equals $P_\sigma q$. Formula (6) and the first-norm bound above yield
$$
              \|P_\sigma q\|_1\le C^r e^{-c' E_\sigma}.              \tag{7}
$$
Indeed the inverse factors gain $c\epsilon E_\sigma$ in the exponent while the weight costs at most $C_0\epsilon^2 E_\sigma$. Fix a sufficiently small absolute $\epsilon>0$. Each high cost is at least $2^{j_i}$, so for every fixed $\eta>0$, $\sum_\sigma e^{-\eta E_\sigma}\le C_\eta^r$. The series of the blocks of $q$ converges absolutely in first norm to $q$ by Fourier uniqueness. For
$$
             P=\sum_{E_\sigma\le A}P_\sigma
$$
we have $\|q-Pq\|_1\le \exp(Cr-c''A)$. The operator is self-adjoint and preserves endpoint gauge invariance. Each block on bounded functions has sup operator norm at most $C^r$, and there are at most $\exp(Cr+\eta A)$ retained blocks for any fixed $\eta>0$, with $C$ depending on $\eta$. Thus $\|PF\|_\infty\le\exp(C_\eta' r+\eta A)$ for $|F|\le1$. Take $\eta<c''/2$ before using this bound in (4), so the product of this sup cost and the tail still tends to zero if $r=o(A)$.

**Polynomial cost without an entry count.** For a harmonic polynomial $f$ of degree at most $d\ge1$ on $\mathbb R^4$,
$$
            \max_{S^3}|\partial_j f|\le C d\max_{S^3}|f| .          \tag{8}
$$
For the tangential derivative restrict to a great circle. The trigonometric polynomial has frequencies at most $d$ and its derivative is convolution against the multiplier $ik\chi(k/d)$. The same finite-difference proof bounds this circle kernel by $C d^2(1+d|\theta|)^{-3}$ for $|\theta|\le\pi$, with first norm $O(d)$. For the radial derivative each homogeneous harmonic of degree $\ell$ has multiplier $\ell=n-1$ on its boundary value. These are precisely the spherical modes of the indicated degree. For example the degree-$\ell$ matrix entries are harmonic since the highest coefficient $z^\ell$ for the first complex quaternion coordinate $z$ is harmonic and left and right rotations span the entries by irreducibility. They span the degree-$\ell$ harmonics by their dimension $(\ell+1)^2$ (subtract dimensions of homogeneous polynomials of degrees $\ell$ and $\ell-2$ by the harmonic decomposition). Apply the low and high decomposition from scale one. The low term vanishes and on each nonempty high scale $K<d+1$ the multiplier $(n-1)\psi(n/K)$ has first-norm cost $O(K)$ by the compact frequency estimate, extending with the absolute value of the real argument away from zero. Summing the geometric progression proves (8).

Each $P_\sigma F$ is a polynomial with the quaternion extension of §2. At a link of path $i$ it is harmonic of degree at most $d_i=4K_i$ (using the initial scale for a low factor), since symmetric-power entries are harmonic there, also after quaternion conjugation. This holds with all other variables arbitrary by expanding the matrix product. For $p_i\ge\beta$ a low factor keeps only $n=1$ so take $d_i=0$ there. Differentiation preserves separate harmonicity. Iterating (8) bounds every multi-index derivative on unit links by $C^r\prod_i(C d_i)^{q_i}$ with $q_i$ its total order on path $i$. Derivatives on a constant path vanish. For $A=o(\beta)$ the high scales retained all satisfy $K_i<\beta$. Thus
$$
                   \sum_i p_i d_i^2/\beta\le C(r+A).
$$
For a nonconstant low path this uses $K_{i,0}\le2\sqrt{\beta/p_i}$. Summing the four-coordinate exponential series of GC202 as in §2 therefore costs $\exp(O(r+A))$ for the squared derivative norm of each block. The triangle inequality and the block count give this same order for the sum, without an extra $\log\beta$ per path. Every retained nonconstant path has length at most $C\beta(1+A)$, even after taking the union of all retained supports, so the overlap costs at most $\max(1,Cr\beta(1+A))$.

Choose $A\to\infty$ with $r=o(A)$ and $A=o(\beta)$, possible for $r=o(\log m)$ at logarithmic running. Use $M_A=(PF)(Y)$ instead of the sharp truncation in (4). Its conditional residual integrates to at most $\|q-Pq\|_1$. All the polynomial, normalization and overlap costs are now $m^{o(1)}$. This proves the asserted extension of (3) with the same period, matching and zero-sector qualifications.

[Finite probes](shell203.py) check the sign on a shifted weight, the averaged trace and the frequency partition. The discrete cutoff in the probe tests the multiplier identities only. Compare F. J. Narcowich, P. Petrushev and J. D. Ward, [Localized Tight Frames on Spheres, Corollary 3.6](https://www.di.ens.fr/~mallat/papiers/040614359.pdf), integrating a localized kernel against the angle density. No outside first-norm bound is imported here. Same-lineage working argument. Keep this upper for moving graphs. [SP203](sparse203.md) separately tests whether they can supply nonconstant matching. A heat estimate on the interacting laws is still needed.
