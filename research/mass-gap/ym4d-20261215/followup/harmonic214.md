# HA214. Four-edge components and the one-link frequencies

26 December 2026 UTC. Working refinement on the identical normalized Wilson experiments of [RC214 §§1–4](copies214.md) and [AV214](anova214.md). Keep $l=\lceil\sqrt{1+\beta}\rceil$. With $N\ge C_0 l^5\log(2l)$ histories the one-path replacement of RC214 (3) satisfies
$$
       \chi^2(Q_1\Vert Q_0)\le\exp\{C M(l^2/N)^4\}-1 .              \tag{1}
$$
Thus $\sigma$ in RC214 (1)–(2) may be taken as the square root of this bound. Bounded $\sigma$ costs $N\ge C_1(l^5\log(2l)+M^{1/4}l^2)$. Telescoping $N$ replacements gives total variation $\le C\sqrt M\, l^4/N$ by Cauchy, using one if the exponent is large. This improves the replication cost and leaves the absolute conditional heat open.

## 1. What the cap distinguishes

Use normalized Haar on $SU(2)$, with class angle $t\in[0,\pi]$ of density $2\sin^2(t)/\pi$. Write $d_j=j+1$,
$$
       \chi_j(t)=\frac{\sin(d_j t)}{\sin t},\qquad j\ge0 .
$$
These real functions form an orthonormal basis of the class functions by the sine series on $[0,\pi]$. Their absolute values are at most $d_j$ by the sum of exponentials of frequencies $j,j-2,\ldots,-j$. Write $W_j$ for the closed span of their left and right translates as functions of one link, also allowing inversion of that link.

Averaging a translate on the right by a uniformly random axis rotation of fixed class angle $t$ multiplies it by $\chi_j(t)/d_j$. Indeed right factors in a translate may be moved around the trace defining its class angle, and inversion leaves the angle unchanged. For angle $\phi$ before multiplication the formula is
$$
  \tfrac12\int_{-1}^1
    \chi_j(\arccos(\cos\phi\cos t-u\sin\phi\sin t))\,du
        =\chi_j(\phi)\chi_j(t)/d_j .
$$
Here $u$ is the dot product with a uniform unit axis. Substitute the new cosine and integrate the sine series, or use the primitive $\cos(d_j\arccos z)/d_j$ of $\chi_j(\arccos z)$. The identity extends to endpoints by continuity. These averages are self-adjoint by symmetry under inversion. The spaces $W_j$ are mutually orthogonal because distinct multipliers differ for some $t$.

Let $P_j$ be their orthogonal projections and $P_>$ the projection onto the closed sum for $j>l$. For a one-link function $a$, let $H(g)=\int |a(x)-a(xg)|^2 dx$ and $D$ the cap of radius $r=1/l$ at one. Then
$$
 \frac1{|D|}\int_D H(g)\,dg
       \ge c\left(\sum_{j=1}^l (j/l)^2\|P_j a\|^2+\|P_>a\|^2\right). \tag{2}
$$
Indeed the multiplier is twice the cap average of $1-\chi_j(t)/d_j$. For $d_jr\le8$ take $r/16\le t\le r/8$. The cosines in the finite frequency sum have arguments of modulus at most one. The average squared frequency is $j(j+2)/3$, hence the deficit is $\ge c j^2r^2$ there. For $d_jr>8$ take $r/2\le t\le r$, where $d_j\sin t>2$. Both intervals have fixed positive fractions of the cap mass. The remaining orthogonal complement contributes nonnegatively by contraction. No completeness of the translates on arbitrary link functions is required.

## 2. Conditional channel

Take the one-link experiment, good event (2), and quantities $\alpha,b,B,k,S_j,T_j$ of AV214 §§1–2 with $n$ reserved slots. For any centered symmetric statistic $F$ of variance one put $a=E[F\mid X_0]$, a function of the Haar insertion. Start AV214 (4) at index one. With $bk\le1/2$,
$$
 S_1\le\alpha\sum_{j=2}^k j!b^{j-2}T_j+k!b^{k-1}S_k\le C\alpha .
$$
Indeed $j! b^{j-2}\le2(kb)^{j-2}$, and the last coefficient divided by $\alpha$ is at most $B k(k-1)2^{2-k}=O(1)$. In particular $BS_1=O(1)$. The exchange identity at empty common support gives
$$
             \sum_i\operatorname{Var}_{q_i} a
                       \le 2T_1+4BS_1\le C .
$$
The cap intersection step **before** the root comparison in AV214 §1 lower-bounds the left side by $cn$ times the left side of (2). Thus by adjoints, for the channel $T$ from the Haar insertion to its anonymous list,
$$
 E\|T P_j\|_{\rm op}^2\le C l^2/(n j^2)\quad(1\le j\le l),
       \qquad E\|T P_>\|_{\rm op}^2\le C/n .                        \tag{3}
$$
The expectation is over the independent uniform directions conditional on magnitudes. On failure charge one, since $C l^3 e^{-cn/l^3}=O(1/n)$ for $n\ge C_0 l^5\log(2l)$. The deterministic bounds used for products depend only on the local directions, which are independent across links as in AV214 §3.

## 3. Applying the frequency gains to the correct components

Use a nonzero support $S$ of the planted density expansion in PL214 (2). Every connected four-edge component is a simple cycle by the leaf exclusion and absence of triangles on the stated lattice. Other connected components have at least five vertices. Indeed a simple triangle-free graph on at most four vertices has at most four edges. Write $t_*=l^2/N$, $A=C l^3$.

First take the positive marginal density $w^S$ on $S$, before centering its links. With all other components fixed, vertex gauge invariance makes the dependence on each four-cycle a class function of its holonomy. Gauge three tree edges to one and retain the common conjugation at the base. This holds jointly since components share no vertices. The holonomies are independent Haar under **reference** product Haar. In the class expansion a degree $j$ term on one cycle belongs to $W_j$ in every one of its four links, by holding the other three fixed. Positive degrees are already separately centered, and the degree zero term is killed by centering. These statements pass in second norm by the orthogonal sine expansion.

For each four-cycle choose either one low degree $1\le j\le l$ or the entire high tail $j>l$. Fix all such choices. Integrating over the low cycles against their characters leaves a coefficient on the other links bounded in absolute value by $\prod_{\rm low} d_j$ times the positive marginal on those remaining links. Multiplication back by the characters costs one in second norm. High-tail projection and all remaining centering cost at most one. By RC214 §4 the forest bound on this remaining marginal costs $A^{1/2}$ per high cycle in second norm and at most $A^{(p-4)/2}$ per larger component of $p$ edges. This uses at least four tree edges on each larger component and the true one-link conditional bounds. It never factors a joint Wilson density over components.

Apply the product channel in the enlarged experiment of RC214 §3. In second norm including the reveal, a low cycle now costs $d_j(Ct_*/j^2)^2$ by (3), a high cycle costs $A^{1/2}(C/N)^2$, and a larger component costs $A^{(p-4)/2}(C t_*)^{p/2}$ by AV214 (1). Use tensor operator bounds first at the fixed reveal, then the independent directional majorants. Sum by the triangle inequality over the choices **before squaring**. Each four-cycle costs at most
$$
           \sum_{j=1}^l d_j(Ct_*/j^2)^2+A^{1/2}(C/N)^2
                        \le C' t_*^2
$$
in second norm. Different supports remain orthogonal conditionally as in RC214. The connected-set bound on the log of one plus chi-square is therefore
$$
         C M\left[t_*^4+\sum_{p\ge5} A^{p-4}(C't_*)^p\right]
                     \le C'' M t_*^4 ,
$$
since $C'A t_*<1/2$ at the stated threshold. This proves (1) without any assumption on the dynamics of the posterior permutations. [Finite controls](harmonic214.py) test the one-link average, cap deficit and component costs.
