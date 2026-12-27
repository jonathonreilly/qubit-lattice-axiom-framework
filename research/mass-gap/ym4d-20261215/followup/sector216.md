# MS216. One moving momentum patch from two finite endpoint tables

27 December 2026 UTC. Working comparison for the isotropic four-dimensional pure Wilson SU(2) cylinder. Use [PM216](pair216.md)'s $T$, $K=T/\|T\|$, $V=s^3$, $B=2t\ge4$, $s\ge4$, $\beta>0$. The per-character bound below is finite and does not invoke a cone or a match. Its spectral application assumes [AX216 (2)](axis216.md), [DG216](diagonal216.md), and the selected limits and counting argument of [BE216 §3](hyperboloid216.md). The sector bound needed in that application remains open.

## 1. A relative comparison on low eigenvectors

Use identical link partitions of positive Haar mass and maximum chord diameter $d$. Let $Q$ be projection onto whole-row bin functions in row Haar space, using normalized bin indicators. Consider two finite nonnegative symmetric tables.

* $M$ integrates the **open** kernel $T^t$ on each pair of bins and divides by the square root of the product of their Haar masses. Both spatial half weights and all temporal links are retained.
* $A$ is the entrywise square root of the ordinary period-$B$ probability of the two opposite row bins as in PM216.

Write $x_p(D)=\|\Pi_p D\|_{\rm op}/\|D\|_{\rm op}$ for either table, with spatial character projection $\Pi_p$. Let $\lambda_p=\|\Pi_p K\|$, $E_p=-m\log\lambda_p$ at inverse spacing $m$, with $E_p=\infty$ for zero. Set
$$
                 v=3V(e^{6\beta d}-1)^2\le1/8 .
$$
Then
$$
 \begin{split}
 (1-v/\lambda_p^2)_+\,\lambda_p^t
       &\le x_p(M)\le\lambda_p^t/(1-v),\\
                |x_p(A)-x_p(M)|&\le 8v .                         \tag{1}
 \end{split}
$$
Interpret the left side as zero at $\lambda_p=0$. In particular the open table does not pay an additive error at the scale of $\lambda_p^t$ when testing bounded physical energy. No stationary boundary vector is used in either test.

**Proof.** For $K$ or $K^t$ the kernel ratio on changing just one end link within its bin lies between $e^{\pm6\beta d}$, by telescoping the incident plaquette products before integration. For each single-link conditional bin projection $Q_i$ we obtain $|(I-Q_i)Kf|\le(e^{6\beta d}-1)K|f|$ pointwise. The $3V$ projections commute, and $I-\prod Q_i\preceq\sum(I-Q_i)$. Thus $\|(I-Q)K\|^2\le v$. For a unit top sector eigenvector $f$ at $\lambda_p>0$, $\|Qf\|^2\ge1-v/\lambda_p^2$. Its projection stays in the sector by translation equivariance. Test $QK^t Q$ on the normalized projection. The component on $f$ alone gives at least $\lambda_p^t\|Qf\|^2$ by positivity. This compression is $M/\|T\|^t$. Its total norm is in $[1-v,1]$ by the Perron case. This proves the first line.

On a product of two row bins use independent restricted Haar on the $6V$ links. For $k=K^t(x,y)$ the same variance argument gives $\operatorname{Var} k\le 2v\,E k^2$, now with single-link averaging inside the rectangle. Therefore
$$
          E k\le\sqrt{E k^2}\le(1-2v)^{-1/2} E k .
$$
Multiply by the square root of the two bin masses. These two tables of means and root mean squares are $M/\|T\|^t$ and $\sqrt{H_B}A$. The difference has norm at most $((1-2v)^{-1/2}-1)\|M/\|T\|^t\|$ by entrywise domination. The same absolute bound applies after projecting. Normalizing the two norms costs at most twice this relative error since the larger table has at least the smaller norm. This proves (1) even when $\|A\|$ tends to zero.

## 2. The exceptional characters can vary arbitrarily

Take a bounded open ball $W$ away from all coordinate planes with $a=\inf_W|\mathbf p|_2$, and $b>a$. Physical momenta are $2\pi m k/s$ with centered integer representatives. Put $L=s/m$, $B\sim C_*m\log L$. Use either of the following resolutions with small absolute $c>0$, fixed $\eta>0$:
$$
  d_M=\frac{c}{(1+\beta)\sqrt V},\qquad
  d_A=d_M L^{-C_* b/4-\eta}.                                      \tag{2}
$$
These are upper bounds on diameters. For each sufficiently large fixed matched $m$ require, along a subsequence of the selected spatial sides, that **outside $o(s^3)$ characters in $W$**
$$
               x_p(D)\le L^{-C_* b/2+o(1)},\qquad D=M\ \text{or}\ A,     \tag{3}
$$
uniformly in the remaining characters. The choice of table is made for the whole test. It suffices also that the sum over $W$ of $x_p(D)^\nu$ divided by $s^3$ be at most $L^{-\nu C_* b/2+o(1)}$ for any fixed $\nu>0$, by testing each strictly lower threshold.

For each fixed $a<b'<b$ any $E_p<b'$ contributes $x_p(M)\ge\tfrac12 L^{-C_* b'/2+o(1)}$ by (1), at sufficiently large $m$. For $A$ the possible subtraction is $O(L^{-C_* b/2-2\eta})$. Thus the number of such characters has spatial lower density zero at that cutoff. No count of the eigenstates in a character is needed. As in [BE216 (4)](hyperboloid216.md), each bounded local word at fixed cutoff costs at most $C_{m,F,W}/s^3$ squared weight per such character by [MP29 (2)](packing29.md). Pair first against continuous spectral tests compactly inside $W$ below $b'$, take the selected volume limit by polynomial approximation in translations and transfer, and then pass to the matched limit by AX216 §2. Density and $b'\uparrow b$ exclude the open patch below $b$. By [AF216 §2](angular216.md) or the stated [BE216 §1](hyperboloid216.md) analytic input, the positive-energy spectrum of that generated completion misses $(0,\sqrt{b^2-a^2})$. The vacuum needs a separate test.

**Sharp controls and decision.** For a relativistic one-particle shell $E=\sqrt{M_0^2+|\mathbf p|^2}$ the infimum on $W$ is exactly $\sqrt{M_0^2+a^2}$. Equality at the endpoint admits the shell, and a massless shell defeats every strict excess over $a$. At fixed $m$ any nonempty open subball below $b'$ contains a positive fraction of all characters in the spatial limit. Yet the entire ball costs only $O(m^{-3})$ in that fraction under refinement, so allowing a vanishing iterated fraction would give a vacuous test. A translation-invariant extra bit with energy $L^{-2}$ leaves exact top eigenvalues on every moving character unchanged under tensoring. This illustrates why (3) is restricted to the generated completion and cannot replace PM216 on hidden levels. Seek (3) on one fixed patch with a strict excess over the cone slope. [Finite checks](sector216.py) exercise compression, norm scaling and the two orders of limits. No Wilson decay estimate or independent verification is claimed.

## 3. Absolute test without fine precision in individual bins

At resolution $d_M$ one can also retain **every** low eigenvalue in the full test. Write $1=\lambda_1\ge\lambda_2\ge\cdots$ now for the ordered eigenvalues of $K$, and $1=r_1\ge r_2\ge\cdots$ for those of $M/\|M\|$, padding by zeros. For every $i$ with $\lambda_i\ge1/2$,
$$
            (1-4v)\lambda_i^t\le r_i\le\lambda_i^t/(1-v).            \tag{4}
$$
For its first $i$ eigenvectors let $E$ be the span in row Haar space. On $E$ we have $\|(I-Q)f\|^2\le 4v\|f\|^2$ by applying the leakage bound to $K^{-1}f$ in that space. Thus $QE$ has dimension $i$. On its unit vectors the weight in $E$ is at least $1-4v$ since $|\langle f,Qf\rangle|=\|Qf\|^2$. Use positivity and min–max, then divide by the compressed norm in $[1-v,1]$. The upper follows by compression.

Apply [PM216 (2)](pair216.md) with $A=M/\|M\|_{\rm HS}$, i.e. square the open bin integrals **after** averaging and normalize the squares globally. This is a different input probability from PM216's ordinary circle. Its projected ratio $W/F^4$ equals $\sum_p(\sum_{i\text{ in }p}r_i^2)^2$ exactly by equivariance. This is at least $1+\sum_{i\ge2}r_i^4$. Under PM216's signed rank and error hypothesis on the resulting projected probability to power $n=\lceil L^\gamma\rceil$ one obtains
$$
        (1-4v)^4 \sum_{i\ge2:\,\lambda_i\ge1/2}\lambda_i^{2B}
                    \le W/F^4-1\le L^{-\gamma+o(1)}.               \tag{5}
$$
The low-energy restriction on the sum leaves the physical lower edge intact. Every omitted state has energy greater than $m\log 2$, so (5) still yields $\gamma/(2C_*)$ on the full vacuum complement in the iterated limits. No high-energy heat estimate follows by this reasoning. This removes the exponent-dependent refinement for those open-table inputs. It requires a relative rank estimate on the actual projected probability, which is unproved.
